import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from datetime import datetime, date
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .filter-section {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and process the JSON data"""
    try:
        with open('XLPrompt_Output_2025-09-21_17-01-23.json', 'r') as f:
            data = json.load(f)
        
        df = pd.DataFrame(data['data'])
        
        # Convert OrderDate to datetime
        df['OrderDate'] = pd.to_datetime(df['OrderDate'])
        df['Year'] = df['OrderDate'].dt.year
        df['Month'] = df['OrderDate'].dt.month
        df['MonthName'] = df['OrderDate'].dt.month_name()
        df['Quarter'] = df['OrderDate'].dt.quarter
        
        # Calculate additional metrics
        df['TotalDiscount'] = df['UnitPrice'] * df['Quantity'] * df['DiscountPct']
        df['ProfitMargin'] = (df['Revenue'] - (df['UnitPrice'] * df['Quantity'] - df['TotalDiscount'])) / df['Revenue'] * 100
        
        return df
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return pd.DataFrame()

def create_filters(df):
    """Create sidebar filters"""
    st.sidebar.markdown("## 🔍 Filters")
    
    # Date range filter
    st.sidebar.markdown("### 📅 Date Range")
    min_date = df['OrderDate'].min().date()
    max_date = df['OrderDate'].max().date()
    
    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    # Country filter
    st.sidebar.markdown("### 🌍 Geography")
    countries = st.sidebar.multiselect(
        "Select Countries",
        options=sorted(df['Country'].unique()),
        default=sorted(df['Country'].unique())
    )
    
    cities = st.sidebar.multiselect(
        "Select Cities",
        options=sorted(df[df['Country'].isin(countries)]['City'].unique()),
        default=sorted(df[df['Country'].isin(countries)]['City'].unique())
    )
    
    # Business filters
    st.sidebar.markdown("### 🏢 Business Segments")
    segments = st.sidebar.multiselect(
        "Select Segments",
        options=sorted(df['Segment'].unique()),
        default=sorted(df['Segment'].unique())
    )
    
    channels = st.sidebar.multiselect(
        "Select Channels",
        options=sorted(df['Channel'].unique()),
        default=sorted(df['Channel'].unique())
    )
    
    # Product filters
    st.sidebar.markdown("### 📦 Products")
    categories = st.sidebar.multiselect(
        "Select Categories",
        options=sorted(df['Category'].unique()),
        default=sorted(df['Category'].unique())
    )
    
    subcategories = st.sidebar.multiselect(
        "Select Subcategories",
        options=sorted(df[df['Category'].isin(categories)]['Subcategory'].unique()),
        default=sorted(df[df['Category'].isin(categories)]['Subcategory'].unique())
    )
    
    # Payment and shipping filters
    st.sidebar.markdown("### 💳 Payment & Shipping")
    payment_methods = st.sidebar.multiselect(
        "Select Payment Methods",
        options=sorted(df['PaymentMethod'].unique()),
        default=sorted(df['PaymentMethod'].unique())
    )
    
    carriers = st.sidebar.multiselect(
        "Select Carriers",
        options=sorted(df['Carrier'].unique()),
        default=sorted(df['Carrier'].unique())
    )
    
    # Revenue range filter
    st.sidebar.markdown("### 💰 Revenue Range")
    min_revenue = float(df['Revenue'].min())
    max_revenue = float(df['Revenue'].max())
    
    revenue_range = st.sidebar.slider(
        "Select Revenue Range",
        min_value=min_revenue,
        max_value=max_revenue,
        value=(min_revenue, max_revenue),
        format="$%.2f"
    )
    
    return {
        'date_range': date_range,
        'countries': countries,
        'cities': cities,
        'segments': segments,
        'channels': channels,
        'categories': categories,
        'subcategories': subcategories,
        'payment_methods': payment_methods,
        'carriers': carriers,
        'revenue_range': revenue_range
    }

def apply_filters(df, filters):
    """Apply all filters to the dataframe"""
    filtered_df = df.copy()
    
    # Date filter
    if len(filters['date_range']) == 2:
        start_date, end_date = filters['date_range']
        filtered_df = filtered_df[
            (filtered_df['OrderDate'].dt.date >= start_date) & 
            (filtered_df['OrderDate'].dt.date <= end_date)
        ]
    
    # Apply all other filters
    if filters['countries']:
        filtered_df = filtered_df[filtered_df['Country'].isin(filters['countries'])]
    if filters['cities']:
        filtered_df = filtered_df[filtered_df['City'].isin(filters['cities'])]
    if filters['segments']:
        filtered_df = filtered_df[filtered_df['Segment'].isin(filters['segments'])]
    if filters['channels']:
        filtered_df = filtered_df[filtered_df['Channel'].isin(filters['channels'])]
    if filters['categories']:
        filtered_df = filtered_df[filtered_df['Category'].isin(filters['categories'])]
    if filters['subcategories']:
        filtered_df = filtered_df[filtered_df['Subcategory'].isin(filters['subcategories'])]
    if filters['payment_methods']:
        filtered_df = filtered_df[filtered_df['PaymentMethod'].isin(filters['payment_methods'])]
    if filters['carriers']:
        filtered_df = filtered_df[filtered_df['Carrier'].isin(filters['carriers'])]
    
    # Revenue range filter
    filtered_df = filtered_df[
        (filtered_df['Revenue'] >= filters['revenue_range'][0]) & 
        (filtered_df['Revenue'] <= filters['revenue_range'][1])
    ]
    
    return filtered_df

def display_kpis(df):
    """Display key performance indicators"""
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        total_revenue = df['Revenue'].sum()
        st.metric(
            label="💰 Total Revenue",
            value=f"${total_revenue:,.2f}",
            delta=f"{len(df)} orders"
        )
    
    with col2:
        avg_order_value = df['Revenue'].mean()
        st.metric(
            label="📊 Avg Order Value",
            value=f"${avg_order_value:.2f}",
            delta=f"±${df['Revenue'].std():.2f}"
        )
    
    with col3:
        total_quantity = df['Quantity'].sum()
        st.metric(
            label="📦 Total Quantity",
            value=f"{total_quantity:,}",
            delta=f"Avg: {df['Quantity'].mean():.1f}"
        )
    
    with col4:
        avg_discount = df['DiscountPct'].mean() * 100
        st.metric(
            label="🏷️ Avg Discount",
            value=f"{avg_discount:.1f}%",
            delta=f"Max: {df['DiscountPct'].max()*100:.0f}%"
        )
    
    with col5:
        unique_customers = df['Country'].nunique()
        st.metric(
            label="🌍 Countries",
            value=f"{unique_customers}",
            delta=f"{df['City'].nunique()} cities"
        )

def create_visualizations(df):
    """Create various visualizations"""
    
    # Revenue over time
    st.markdown("## 📈 Revenue Trends")
    col1, col2 = st.columns(2)
    
    with col1:
        # Monthly revenue trend
        monthly_revenue = df.groupby(['Year', 'Month', 'MonthName'])['Revenue'].sum().reset_index()
        monthly_revenue['Date'] = pd.to_datetime(monthly_revenue[['Year', 'Month']].assign(Day=1))
        monthly_revenue = monthly_revenue.sort_values('Date')
        
        fig_trend = px.line(
            monthly_revenue, 
            x='Date', 
            y='Revenue',
            title='Monthly Revenue Trend',
            markers=True
        )
        fig_trend.update_layout(height=400)
        st.plotly_chart(fig_trend, use_container_width=True)
    
    with col2:
        # Revenue by category
        category_revenue = df.groupby('Category')['Revenue'].sum().sort_values(ascending=True)
        
        fig_category = px.bar(
            x=category_revenue.values,
            y=category_revenue.index,
            orientation='h',
            title='Revenue by Category',
            labels={'x': 'Revenue', 'y': 'Category'}
        )
        fig_category.update_layout(height=400)
        st.plotly_chart(fig_category, use_container_width=True)
    
    # Geographic analysis
    st.markdown("## 🌍 Geographic Analysis")
    col1, col2 = st.columns(2)
    
    with col1:
        # Revenue by country
        country_revenue = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False)
        
        fig_country = px.pie(
            values=country_revenue.values,
            names=country_revenue.index,
            title='Revenue Distribution by Country'
        )
        fig_country.update_layout(height=400)
        st.plotly_chart(fig_country, use_container_width=True)
    
    with col2:
        # Top cities by revenue
        city_revenue = df.groupby(['Country', 'City'])['Revenue'].sum().sort_values(ascending=False).head(10)
        city_labels = [f"{city}, {country}" for country, city in city_revenue.index]
        
        fig_city = px.bar(
            x=city_revenue.values,
            y=city_labels,
            orientation='h',
            title='Top 10 Cities by Revenue',
            labels={'x': 'Revenue', 'y': 'City'}
        )
        fig_city.update_layout(height=400)
        st.plotly_chart(fig_city, use_container_width=True)
    
    # Business insights
    st.markdown("## 💼 Business Insights")
    col1, col2 = st.columns(2)
    
    with col1:
        # Segment performance
        segment_metrics = df.groupby('Segment').agg({
            'Revenue': 'sum',
            'Quantity': 'sum',
            'OrderID': 'count'
        }).round(2)
        
        fig_segment = px.bar(
            segment_metrics,
            x=segment_metrics.index,
            y='Revenue',
            title='Revenue by Business Segment',
            text='Revenue'
        )
        fig_segment.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
        fig_segment.update_layout(height=400)
        st.plotly_chart(fig_segment, use_container_width=True)
    
    with col2:
        # Channel performance
        channel_metrics = df.groupby('Channel').agg({
            'Revenue': 'sum',
            'OrderID': 'count'
        }).round(2)
        
        fig_channel = px.scatter(
            channel_metrics,
            x='OrderID',
            y='Revenue',
            size='Revenue',
            title='Channel Performance: Orders vs Revenue',
            labels={'OrderID': 'Number of Orders', 'Revenue': 'Total Revenue'}
        )
        
        # Add channel names as annotations
        for i, channel in enumerate(channel_metrics.index):
            fig_channel.add_annotation(
                x=channel_metrics.loc[channel, 'OrderID'],
                y=channel_metrics.loc[channel, 'Revenue'],
                text=channel,
                showarrow=True,
                arrowhead=2
            )
        
        fig_channel.update_layout(height=400)
        st.plotly_chart(fig_channel, use_container_width=True)
    
    # Product analysis
    st.markdown("## 📦 Product Analysis")
    col1, col2 = st.columns(2)
    
    with col1:
        # Subcategory performance
        subcat_revenue = df.groupby('Subcategory')['Revenue'].sum().sort_values(ascending=False).head(8)
        
        fig_subcat = px.bar(
            x=subcat_revenue.index,
            y=subcat_revenue.values,
            title='Top Subcategories by Revenue',
            labels={'x': 'Subcategory', 'y': 'Revenue'}
        )
        fig_subcat.update_layout(height=400, xaxis_tickangle=-45)
        st.plotly_chart(fig_subcat, use_container_width=True)
    
    with col2:
        # Price vs Quantity analysis
        fig_scatter = px.scatter(
            df,
            x='Quantity',
            y='UnitPrice',
            size='Revenue',
            color='Category',
            title='Price vs Quantity Analysis',
            hover_data=['Subcategory', 'Revenue']
        )
        fig_scatter.update_layout(height=400)
        st.plotly_chart(fig_scatter, use_container_width=True)

def display_data_table(df):
    """Display filtered data in a table"""
    st.markdown("## 📋 Detailed Data")
    
    # Add search functionality
    search_term = st.text_input("🔍 Search in data", placeholder="Enter search term...")
    
    if search_term:
        # Search across multiple columns
        search_columns = ['Country', 'City', 'Category', 'Subcategory', 'PaymentMethod', 'Carrier']
        mask = df[search_columns].astype(str).apply(
            lambda x: x.str.contains(search_term, case=False, na=False)
        ).any(axis=1)
        df = df[mask]
    
    # Column selection
    all_columns = df.columns.tolist()
    selected_columns = st.multiselect(
        "Select columns to display",
        options=all_columns,
        default=['OrderID', 'OrderDate', 'Country', 'City', 'Category', 'Subcategory', 'Revenue', 'Quantity']
    )
    
    if selected_columns:
        # Display data with formatting
        display_df = df[selected_columns].copy()
        
        # Format numeric columns
        if 'Revenue' in display_df.columns:
            display_df['Revenue'] = display_df['Revenue'].apply(lambda x: f"${x:,.2f}")
        if 'UnitPrice' in display_df.columns:
            display_df['UnitPrice'] = display_df['UnitPrice'].apply(lambda x: f"${x:,.2f}")
        if 'NetUnitPrice' in display_df.columns:
            display_df['NetUnitPrice'] = display_df['NetUnitPrice'].apply(lambda x: f"${x:,.2f}")
        if 'DiscountPct' in display_df.columns:
            display_df['DiscountPct'] = display_df['DiscountPct'].apply(lambda x: f"{x*100:.1f}%")
        
        st.dataframe(
            display_df,
            use_container_width=True,
            height=400
        )
        
        # Export functionality
        col1, col2, col3 = st.columns([1, 1, 4])
        
        with col1:
            csv = df[selected_columns].to_csv(index=False)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name=f"sales_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        
        with col2:
            # Convert to Excel
            from io import BytesIO
            buffer = BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                df[selected_columns].to_excel(writer, sheet_name='Sales Data', index=False)
            
            st.download_button(
                label="📊 Download Excel",
                data=buffer.getvalue(),
                file_name=f"sales_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

def main():
    """Main application function"""
    # Header
    st.markdown('<h1 class="main-header">📊 Sales Analytics Dashboard</h1>', unsafe_allow_html=True)
    
    # Load data
    df = load_data()
    
    if df.empty:
        st.error("No data available. Please check your data file.")
        return
    
    # Create filters
    filters = create_filters(df)
    
    # Apply filters
    filtered_df = apply_filters(df, filters)
    
    # Show filtered data info
    st.markdown(f"**Showing {len(filtered_df)} of {len(df)} records**")
    
    if filtered_df.empty:
        st.warning("No data matches the current filters. Please adjust your selection.")
        return
    
    # Display KPIs
    display_kpis(filtered_df)
    
    # Add separator
    st.markdown("---")
    
    # Create visualizations
    create_visualizations(filtered_df)
    
    # Add separator
    st.markdown("---")
    
    # Display data table
    display_data_table(filtered_df)
    
    # Footer
    st.markdown("---")
    st.markdown("*Dashboard built with Streamlit • Data refreshed automatically*")

if __name__ == "__main__":
    main()
