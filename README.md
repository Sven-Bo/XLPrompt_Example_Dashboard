# 📊 Sales Analytics Dashboard

An interactive Streamlit dashboard for analyzing sales data with comprehensive filtering options and visualizations.

## 🚀 Features

### 📈 Key Performance Indicators (KPIs)
- **Total Revenue**: Sum of all sales revenue
- **Average Order Value**: Mean revenue per order
- **Total Quantity**: Sum of all items sold
- **Average Discount**: Mean discount percentage applied
- **Geographic Coverage**: Number of countries and cities

### 🔍 Advanced Filtering Options
- **Date Range**: Filter by specific date periods
- **Geography**: Filter by countries and cities
- **Business Segments**: Consumer, SMB, Enterprise
- **Sales Channels**: Web, Mobile, SalesRep
- **Product Categories**: Electronics, Furniture, Office
- **Product Subcategories**: Monitor, Keyboard, Chair, Desk, etc.
- **Payment Methods**: Visa, Mastercard, PayPal, SEPA, Amex
- **Carriers**: FastExpress, EuroPost
- **Revenue Range**: Filter by minimum and maximum revenue

### 📊 Interactive Visualizations
1. **Revenue Trends**
   - Monthly revenue trend line chart
   - Revenue by category bar chart

2. **Geographic Analysis**
   - Revenue distribution by country (pie chart)
   - Top 10 cities by revenue (horizontal bar chart)

3. **Business Insights**
   - Revenue by business segment
   - Channel performance (orders vs revenue scatter plot)

4. **Product Analysis**
   - Top subcategories by revenue
   - Price vs quantity analysis with category coloring

### 📋 Data Management
- **Search Functionality**: Search across multiple columns
- **Column Selection**: Choose which columns to display
- **Export Options**: Download filtered data as CSV or Excel
- **Real-time Filtering**: All visualizations update automatically

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Dashboard
```bash
streamlit run dashboard.py
```

### Step 3: Access the Dashboard
The dashboard will automatically open in your default web browser at:
```
http://localhost:8501
```

## 📁 File Structure
```
XLPrompt_Example/
├── dashboard.py                              # Main Streamlit application
├── requirements.txt                          # Python dependencies
├── XLPrompt_Output_2025-09-21_17-01-23.json # Source data file
└── README.md                                 # This file
```

## 🎯 How to Use

### 1. **Apply Filters**
   - Use the sidebar on the left to apply various filters
   - Filters are applied in real-time and affect all visualizations
   - Multiple selections are supported for most filters

### 2. **Analyze KPIs**
   - View key metrics at the top of the dashboard
   - Metrics update automatically based on applied filters

### 3. **Explore Visualizations**
   - Hover over charts for detailed information
   - Charts are interactive and responsive
   - All visualizations update when filters change

### 4. **Search and Export Data**
   - Use the search box to find specific records
   - Select columns to display in the data table
   - Export filtered data as CSV or Excel files

## 📊 Data Schema

The dashboard works with sales data containing the following fields:

| Field | Type | Description |
|-------|------|-------------|
| OrderID | Integer | Unique order identifier |
| OrderDate | DateTime | Date when order was placed |
| Country | String | Country where order was placed |
| City | String | City where order was placed |
| Segment | String | Business segment (Consumer/SMB/Enterprise) |
| Channel | String | Sales channel (Web/Mobile/SalesRep) |
| Category | String | Product category |
| Subcategory | String | Product subcategory |
| Quantity | Integer | Number of items ordered |
| UnitPrice | Float | Price per unit |
| DiscountPct | Float | Discount percentage (0-1) |
| Carrier | String | Shipping carrier |
| PaymentMethod | String | Payment method used |
| NetUnitPrice | Float | Unit price after discount |
| Revenue | Float | Total revenue for the order |

## 🔧 Customization

### Adding New Visualizations
To add new charts, modify the `create_visualizations()` function in `dashboard.py`:

```python
def create_visualizations(df):
    # Add your custom visualization here
    fig = px.your_chart_type(df, ...)
    st.plotly_chart(fig, use_container_width=True)
```

### Adding New Filters
To add new filters, modify the `create_filters()` function:

```python
def create_filters(df):
    # Add your custom filter here
    new_filter = st.sidebar.selectbox("New Filter", options=df['column'].unique())
    return {'new_filter': new_filter, ...}
```

### Modifying KPIs
To change or add KPIs, modify the `display_kpis()` function:

```python
def display_kpis(df):
    # Add your custom KPI here
    custom_metric = df['column'].custom_calculation()
    st.metric(label="Custom Metric", value=custom_metric)
```

## 🚨 Troubleshooting

### Common Issues

1. **"No module named 'streamlit'"**
   - Solution: Install dependencies with `pip install -r requirements.txt`

2. **"Error loading data"**
   - Solution: Ensure the JSON file is in the same directory as dashboard.py
   - Check that the JSON file name matches exactly

3. **Charts not displaying**
   - Solution: Clear browser cache and refresh the page
   - Check that plotly is properly installed

4. **Performance issues with large datasets**
   - Solution: The dashboard uses caching for better performance
   - Consider filtering data before analysis for very large datasets

### Getting Help
If you encounter issues:
1. Check the Streamlit logs in the terminal
2. Verify all dependencies are installed correctly
3. Ensure the data file is accessible and properly formatted

## 🎨 Features Highlights

- **Responsive Design**: Works on desktop and mobile devices
- **Real-time Updates**: All components update automatically when filters change
- **Export Functionality**: Download filtered data in multiple formats
- **Interactive Charts**: Hover, zoom, and pan capabilities
- **Professional Styling**: Clean and modern interface
- **Performance Optimized**: Uses caching for faster load times

## 📈 Future Enhancements

Potential improvements for future versions:
- Database connectivity for real-time data
- User authentication and role-based access
- Advanced analytics and forecasting
- Custom dashboard themes
- Automated report generation
- API integration for external data sources

---

**Built with ❤️ using Streamlit and Plotly**
