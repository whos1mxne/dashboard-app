# Financial Risk Monitoring Dashboard

A comprehensive Streamlit web application for real-time monitoring of institutional financial risk metrics.

## Features

### 📊 Interactive Dashboard
- **Real-time monitoring** of financial institutions' risk metrics
- **Multi-tab interface** for different analytical views
- **Interactive visualizations** using Plotly
- **Dynamic filtering** by date, institution type, and risk category

### 📈 Key Visualizations
1. **Risk Category Distribution** - Pie chart showing distribution across risk levels
2. **Leverage Ratio Trends** - Time series analysis of leverage ratios
3. **Liquidity vs Leverage** - Scatter plot with risk categorization
4. **CDS Spread Analysis** - Box plots by institution type
5. **ROE Performance** - Performance metrics by institution type
6. **Credit Rating Distribution** - Overview of credit ratings

### 🎯 Risk Analysis
- Top 10 high-risk institutions identification
- Risk trend analysis over time
- Custom risk categorization (Low, Medium, High, Critical)

### 💡 Key Performance Indicators
- Total number of institutions
- Average leverage ratio
- High-risk institution percentage
- Average liquidity ratio

## Installation

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Prepare data files:**
   Ensure the following CSV files are in the same directory as `app.py`:
   - `exposures_network.csv`
   - `institution_metrics.csv`
   - `market_data.csv`
   - `transactions.csv`

## Usage

1. **Run the application:**
   ```bash
   streamlit run app.py
   ```

2. **Access the dashboard:**
   The application will open in your default web browser (typically at `http://localhost:8501`)

3. **Use filters:**
   - Adjust date range in the sidebar
   - Filter by institution type
   - Select specific risk categories
   - Enable auto-refresh for real-time monitoring

## Dashboard Tabs

### Overview
- General risk distribution
- Leverage and liquidity trends
- CDS spread analysis

### Risk Analysis
- High-risk institutions list
- Risk category trends over time
- Detailed risk metrics

### Performance Metrics
- ROE analysis by institution type
- Stock price trends
- Credit rating distribution

### Detailed Data
- Complete filtered dataset view
- Sortable and searchable table
- CSV download functionality

## Data Requirements

The application expects the following data structure:

### institution_metrics.csv
- `date`: Date of the record
- `institution_id`: Unique institution identifier
- `institution_type`: Type of financial institution
- `total_assets`: Total assets value
- `leverage_ratio`: Leverage ratio metric
- `liquidity_ratio`: Liquidity ratio metric
- `roe`: Return on Equity
- `credit_rating`: Credit rating
- `stock_price`: Stock price
- `cds_spread`: Credit Default Swap spread

## Features

### Auto-Refresh
Enable auto-refresh in the sidebar to update the dashboard every 60 seconds for real-time monitoring.

### Data Export
Download filtered data as CSV from the "Detailed Data" tab.

### Responsive Design
The dashboard is fully responsive and works on different screen sizes.

## Technical Details

- **Framework**: Streamlit
- **Visualization**: Plotly, Matplotlib, Seaborn
- **Data Processing**: Pandas, NumPy
- **Caching**: Streamlit's caching mechanism for optimal performance

## Customization

You can customize the dashboard by:
1. Modifying color schemes in the plotting functions
2. Adding new tabs for additional analysis
3. Adjusting KPI calculations
4. Creating custom risk categorization logic

## Troubleshooting

### Data File Not Found
Ensure all CSV files are in the same directory as `app.py`

### Dependencies Error
Run `pip install -r requirements.txt` to install all required packages

### Display Issues
Clear Streamlit cache: `streamlit cache clear`

## License

This project is provided as-is for financial risk monitoring purposes.

## Support

For issues or questions, please refer to the Streamlit documentation: https://docs.streamlit.io
