import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

# Page configuration
st.set_page_config(
    page_title="Financial Risk Monitoring Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    /* Colored metric containers */
    div[data-testid="stMetricValue"] {
        font-size: 28px;
        font-weight: bold;
    }
    .metric-card-blue {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        color: white;
    }
    .metric-card-green {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        color: white;
    }
    .metric-card-orange {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        color: white;
    }
    .metric-card-red {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        color: white;
    }
    h1 {
        color: #1f77b4;
        padding-bottom: 20px;
        font-weight: 700;
    }
    h2 {
        color: #2c3e50;
        padding-top: 10px;
    }
    .alert-box {
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        font-weight: 500;
    }
    .alert-critical {
        background-color: #fee;
        border-left: 5px solid #e74c3c;
        color: #c0392b;
    }
    .alert-warning {
        background-color: #fff3cd;
        border-left: 5px solid #f39c12;
        color: #856404;
    }
    .alert-info {
        background-color: #d1ecf1;
        border-left: 5px solid #17a2b8;
        color: #0c5460;
    }
    </style>
    """, unsafe_allow_html=True)

# Data loading function with caching
@st.cache_data
def load_data():
    """Load all CSV files and merge them"""
    # Define data directory path
    data_dir = r'C:\Users\DELL\Desktop\Nexus\data'
    
    try:
        # Load data files
        exposures = pd.read_csv(os.path.join(data_dir, 'exposures_network.csv'))
        institutions = pd.read_csv(os.path.join(data_dir, 'institution_metrics.csv'))
        market_data = pd.read_csv(os.path.join(data_dir, 'market_data.csv'))
        transactions = pd.read_csv(os.path.join(data_dir, 'transactions.csv'))
        
        # Convert date columns to datetime
        institutions['date'] = pd.to_datetime(institutions['date'])
        
        # Add risk categorization if not present
        if 'Risk_Category' not in institutions.columns:
            # Create risk categories based on leverage ratio and CDS spread
            institutions['Risk_Category'] = pd.cut(
                institutions['leverage_ratio'], 
                bins=[0, 5, 10, 15, float('inf')], 
                labels=['Low', 'Medium', 'High', 'Critical']
            )
        
        # Add year column for analysis
        if 'Year' not in institutions.columns:
            institutions['Year'] = institutions['date'].dt.year
        
        return exposures, institutions, market_data, transactions
        
    except FileNotFoundError as e:
        st.error(f"Data file not found: {e}")
        st.info("Please ensure the CSV files are in: C:\\Users\\DELL\\Desktop\\Nexus\\data")
        return None, None, None, None

def create_kpi_cards(data):
    """Create KPI metric cards with colored backgrounds"""
    
    # Handle empty data
    if len(data) == 0:
        st.warning("⚠️ No data available for the selected filters. Please adjust your filter criteria.")
        return
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_institutions = data['institution_id'].nunique()
        st.markdown(f"""
        <div class="metric-card-blue">
            <h4 style="color: white; margin: 0;">📊 Total Institutions</h4>
            <h1 style="color: white; margin: 10px 0;">{total_institutions:,}</h1>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        avg_leverage = data['leverage_ratio'].mean()
        # Color based on leverage ratio threshold
        color_class = "metric-card-green" if avg_leverage < 10 else "metric-card-orange"
        st.markdown(f"""
        <div class="{color_class}">
            <h4 style="color: white; margin: 0;">📈 Avg Leverage Ratio</h4>
            <h1 style="color: white; margin: 10px 0;">{avg_leverage:.2f}</h1>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        high_risk_count = len(data[data['Risk_Category'].isin(['High', 'Critical'])])
        risk_pct = (high_risk_count / len(data)) * 100
        # Color based on risk percentage
        if risk_pct > 60:
            color_class = "metric-card-red"
        elif risk_pct > 40:
            color_class = "metric-card-orange"
        else:
            color_class = "metric-card-green"
        st.markdown(f"""
        <div class="{color_class}">
            <h4 style="color: white; margin: 0;">⚠️ High Risk Institutions</h4>
            <h1 style="color: white; margin: 10px 0;">{risk_pct:.1f}%</h1>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        avg_liquidity = data['liquidity_ratio'].mean()
        # Color based on liquidity ratio
        color_class = "metric-card-green" if avg_liquidity > 0.3 else "metric-card-orange"
        st.markdown(f"""
        <div class="{color_class}">
            <h4 style="color: white; margin: 0;">💧 Avg Liquidity Ratio</h4>
            <h1 style="color: white; margin: 10px 0;">{avg_liquidity:.2f}</h1>
        </div>
        """, unsafe_allow_html=True)

def show_risk_alerts(data):
    """Display critical risk alerts"""
    
    # Handle empty data
    if len(data) == 0:
        return
    
    st.markdown("### 🚨 Risk Alerts")
    
    alerts_shown = False
    
    # Critical institutions
    critical = data[data['Risk_Category'] == 'Critical']
    if len(critical) > 0:
        st.markdown(f"""
        <div class="alert-box alert-critical">
            <strong>CRITICAL:</strong> {len(critical)} institutions in critical risk category!
        </div>
        """, unsafe_allow_html=True)
        alerts_shown = True
    
    # High leverage alert
    high_leverage = data[data['leverage_ratio'] > 15]
    if len(high_leverage) > 0:
        st.markdown(f"""
        <div class="alert-box alert-warning">
            <strong>WARNING:</strong> {len(high_leverage)} institutions with leverage ratio > 15
        </div>
        """, unsafe_allow_html=True)
        alerts_shown = True
    
    # Low liquidity alert
    low_liquidity = data[data['liquidity_ratio'] < 0.1]
    if len(low_liquidity) > 0:
        st.markdown(f"""
        <div class="alert-box alert-warning">
            <strong>WARNING:</strong> {len(low_liquidity)} institutions with low liquidity (< 0.1)
        </div>
        """, unsafe_allow_html=True)
        alerts_shown = True
    
    # High CDS spread
    high_cds = data[data['cds_spread'] > data['cds_spread'].quantile(0.9)]
    if len(high_cds) > 0:
        st.markdown(f"""
        <div class="alert-box alert-info">
            <strong>INFO:</strong> {len(high_cds)} institutions with CDS spread in top 10%
        </div>
        """, unsafe_allow_html=True)
        alerts_shown = True
    
    if not alerts_shown:
        st.success("✅ No critical alerts at this time")

def create_trend_indicators(data):
    """Create trend indicators for key metrics"""
    
    # Handle empty data
    if len(data) == 0:
        return
    
    st.markdown("### 📊 Trend Indicators")
    
    # Calculate year-over-year changes
    if 'Year' in data.columns and len(data['Year'].unique()) > 1:
        years = sorted(data['Year'].unique())
        if len(years) >= 2:
            latest_year = years[-1]
            previous_year = years[-2]
            
            latest_data = data[data['Year'] == latest_year]
            previous_data = data[data['Year'] == previous_year]
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                current_avg = latest_data['leverage_ratio'].mean()
                previous_avg = previous_data['leverage_ratio'].mean()
                delta = current_avg - previous_avg
                st.metric("Leverage Trend", f"{current_avg:.2f}", f"{delta:.2f}")
            
            with col2:
                current_avg = latest_data['liquidity_ratio'].mean()
                previous_avg = previous_data['liquidity_ratio'].mean()
                delta = current_avg - previous_avg
                st.metric("Liquidity Trend", f"{current_avg:.2f}", f"{delta:.2f}")
            
            with col3:
                current_avg = latest_data['roe'].mean()
                previous_avg = previous_data['roe'].mean()
                delta = current_avg - previous_avg
                st.metric("ROE Trend", f"{current_avg:.1f}%", f"{delta:.1f}%")
            
            with col4:
                current_avg = latest_data['cds_spread'].mean()
                previous_avg = previous_data['cds_spread'].mean()
                delta = current_avg - previous_avg
                st.metric("CDS Spread Trend", f"{current_avg:.0f}", f"{delta:.0f}", delta_color="inverse")
    else:
        st.info("Trend indicators require data from multiple years")

def plot_risk_distribution(data):
    """Create risk category distribution chart"""
    risk_counts = data['Risk_Category'].value_counts()
    
    fig = px.pie(
        values=risk_counts.values,
        names=risk_counts.index,
        title='Risk Category Distribution',
        color_discrete_sequence=px.colors.sequential.RdBu_r
    )
    fig.update_traces(textposition='inside', textinfo='percent+label')
    return fig

def plot_leverage_trend(data):
    """Create leverage ratio trend over time"""
    # Group by year and calculate average
    yearly_leverage = data.groupby('Year')['leverage_ratio'].mean().reset_index()
    
    fig = px.line(
        yearly_leverage,
        x='Year',
        y='leverage_ratio',
        title='Average Leverage Ratio Over Time',
        markers=True
    )
    fig.update_layout(
        xaxis_title='Year',
        yaxis_title='Leverage Ratio',
        hovermode='x unified'
    )
    return fig

def plot_liquidity_vs_leverage(data):
    """Create scatter plot of liquidity vs leverage"""
    fig = px.scatter(
        data,
        x='leverage_ratio',
        y='liquidity_ratio',
        color='Risk_Category',
        size='total_assets',
        hover_data=['institution_type', 'credit_rating'],
        title='Liquidity vs Leverage Ratio',
        color_discrete_map={
            'Low': 'green',
            'Medium': 'yellow',
            'High': 'orange',
            'Critical': 'red'
        }
    )
    fig.update_layout(
        xaxis_title='Leverage Ratio',
        yaxis_title='Liquidity Ratio'
    )
    return fig

def plot_cds_spread_distribution(data):
    """Create CDS spread distribution"""
    fig = px.box(
        data,
        x='institution_type',
        y='cds_spread',
        color='Risk_Category',
        title='CDS Spread Distribution by Institution Type',
        color_discrete_map={
            'Low': 'green',
            'Medium': 'yellow',
            'High': 'orange',
            'Critical': 'red'
        }
    )
    fig.update_layout(
        xaxis_title='Institution Type',
        yaxis_title='CDS Spread'
    )
    return fig

def plot_roe_analysis(data):
    """Create ROE analysis chart"""
    # Group by institution type and risk category
    roe_data = data.groupby(['institution_type', 'Risk_Category'])['roe'].mean().reset_index()
    
    fig = px.bar(
        roe_data,
        x='institution_type',
        y='roe',
        color='Risk_Category',
        title='Average ROE by Institution Type and Risk Category',
        barmode='group',
        color_discrete_map={
            'Low': 'green',
            'Medium': 'yellow',
            'High': 'orange',
            'Critical': 'red'
        }
    )
    fig.update_layout(
        xaxis_title='Institution Type',
        yaxis_title='Average ROE (%)'
    )
    return fig

def main():
    # Header
    st.title("📊 Financial Risk Monitoring Dashboard")
    st.markdown("### Real-time monitoring of institutional financial risk metrics")
    
    # Load data
    with st.spinner("Loading data..."):
        exposures, institutions, market_data, transactions = load_data()
    
    if institutions is None:
        st.stop()
    
    # Sidebar filters
    st.sidebar.header("🔍 Filters")
    
    # Date range filter
    min_date = institutions['date'].min()
    max_date = institutions['date'].max()
    date_range = st.sidebar.date_input(
        "Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    # Institution type filter
    institution_types = ['All'] + sorted(institutions['institution_type'].unique().tolist())
    selected_type = st.sidebar.selectbox("Institution Type", institution_types)
    
    # Risk category filter
    risk_categories = ['All'] + sorted(institutions['Risk_Category'].unique().tolist())
    selected_risk = st.sidebar.multiselect(
        "Risk Category",
        risk_categories,
        default='All'
    )
    
    # Apply filters
    filtered_data = institutions.copy()
    
    if len(date_range) == 2:
        filtered_data = filtered_data[
            (filtered_data['date'] >= pd.Timestamp(date_range[0])) &
            (filtered_data['date'] <= pd.Timestamp(date_range[1]))
        ]
    
    if selected_type != 'All':
        filtered_data = filtered_data[filtered_data['institution_type'] == selected_type]
    
    if 'All' not in selected_risk and len(selected_risk) > 0:
        filtered_data = filtered_data[filtered_data['Risk_Category'].isin(selected_risk)]
    
    # Display data info
    st.sidebar.markdown("---")
    st.sidebar.info(f"**Showing:** {len(filtered_data):,} records")
    
    # Auto-refresh option
    auto_refresh = st.sidebar.checkbox("Auto-refresh (every 60s)", value=False)
    if auto_refresh:
        st.sidebar.info("Dashboard will refresh every 60 seconds")
        import time
        time.sleep(60)
        st.rerun()
    
    # Main dashboard
    st.markdown("---")
    
    # KPI Cards
    create_kpi_cards(filtered_data)
    
    st.markdown("---")
    
    # Risk Alerts
    show_risk_alerts(filtered_data)
    
    st.markdown("---")
    
    # Trend Indicators
    create_trend_indicators(filtered_data)
    
    st.markdown("---")
    
    # Create tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Overview",
        "🎯 Risk Analysis",
        "💹 Performance Metrics",
        "📊 Detailed Data"
    ])
    
    with tab1:
        st.subheader("Overview Dashboard")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.plotly_chart(plot_risk_distribution(filtered_data), use_container_width=True)
            st.plotly_chart(plot_leverage_trend(filtered_data), use_container_width=True)
        
        with col2:
            st.plotly_chart(plot_liquidity_vs_leverage(filtered_data), use_container_width=True)
            st.plotly_chart(plot_cds_spread_distribution(filtered_data), use_container_width=True)
    
    with tab2:
        st.subheader("Risk Analysis")
        
        # Risk matrix
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Top 10 High-Risk Institutions")
            high_risk = filtered_data[filtered_data['Risk_Category'].isin(['High', 'Critical'])]
            top_risk = high_risk.nlargest(10, 'leverage_ratio')[
                ['institution_id', 'institution_type', 'leverage_ratio', 'cds_spread', 'Risk_Category']
            ]
            st.dataframe(top_risk, use_container_width=True)
        
        with col2:
            st.markdown("#### Risk Trends")
            risk_trend = filtered_data.groupby(['Year', 'Risk_Category']).size().reset_index(name='Count')
            fig = px.line(
                risk_trend,
                x='Year',
                y='Count',
                color='Risk_Category',
                title='Risk Category Trends Over Time',
                color_discrete_map={
                    'Low': 'green',
                    'Medium': 'yellow',
                    'High': 'orange',
                    'Critical': 'red'
                }
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("Performance Metrics")
        
        st.plotly_chart(plot_roe_analysis(filtered_data), use_container_width=True)
        
        # Additional performance metrics
        col1, col2 = st.columns(2)
        
        with col1:
            # Stock price trends
            stock_trend = filtered_data.groupby('Year')['stock_price'].mean().reset_index()
            fig = px.line(
                stock_trend,
                x='Year',
                y='stock_price',
                title='Average Stock Price Trend',
                markers=True
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Credit rating distribution
            credit_dist = filtered_data['credit_rating'].value_counts().reset_index()
            credit_dist.columns = ['Credit Rating', 'Count']
            fig = px.bar(
                credit_dist,
                x='Credit Rating',
                y='Count',
                title='Credit Rating Distribution'
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with tab4:
        st.subheader("Detailed Data View")
        
        # Display filtered data
        st.dataframe(
            filtered_data.sort_values('date', ascending=False),
            use_container_width=True,
            height=400
        )
        
        # Download button
        csv = filtered_data.to_csv(index=False)
        st.download_button(
            label="📥 Download Data as CSV",
            data=csv,
            file_name=f"risk_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )

if __name__ == "__main__":
    main()
