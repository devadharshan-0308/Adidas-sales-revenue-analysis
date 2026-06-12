import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="Adidas US Sales & Revenue Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium styling via CSS
st.markdown("""
<style>
    /* Premium font and layout styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Custom style for KPI metrics cards */
    div[data-testid="stMetric"] {
        background-color: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 1.5rem 1rem;
        border-radius: 12px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
        text-align: center;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    
    div[data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        border-color: #6366f1;
    }
    
    /* Dark mode vs light mode adaptive styles */
    .stApp {
        background-attachment: fixed;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# DATA LOADING (CACHED)
# ==========================================
@st.cache_data
def load_data():
    # Read Excel dataset skipping empty header titles
    df = pd.read_excel('Adidas US Sales Datasets.xlsx', skiprows=4, usecols='B:N')
    
    # Parse invoice date
    df['Invoice Date'] = pd.to_datetime(df['Invoice Date'])
    
    # Clean numeric fields if formatted as string
    numeric_fields = ['Price per Unit', 'Units Sold', 'Total Sales', 'Operating Profit', 'Operating Margin']
    for field in numeric_fields:
        if df[field].dtype == 'object':
            df[field] = df[field].astype(str).str.replace('$', '').str.replace(',', '').str.replace('%', '')
            df[field] = pd.to_numeric(df[field])
            
    # Normalize margin from percent representation if it's decimal
    # e.g., if max is 1.0, it's a decimal, otherwise it's percentage format
    if df['Operating Margin'].max() <= 1.0:
        df['Operating Margin'] = df['Operating Margin'] * 100
        
    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Error loading Excel dataset: {e}")
    st.info("Make sure the file 'Adidas US Sales Datasets.xlsx' is in the same directory.")
    st.stop()

# ==========================================
# SIDEBAR FILTERS
# ==========================================
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/2/20/Adidas_Logo.svg", width=80)
st.sidebar.title("Interactive Filters")
st.sidebar.markdown("Filter dashboard widgets reactively in real time:")

# Retailer Filter
all_retailers = sorted(df['Retailer'].unique())
selected_retailer = st.sidebar.selectbox("Retailer", ["All Retailers"] + list(all_retailers))

# Product Filter
all_products = sorted(df['Product'].unique())
selected_product = st.sidebar.selectbox("Product Line", ["All Products"] + list(all_products))

# Region Filter
all_regions = sorted(df['Region'].unique())
selected_region = st.sidebar.selectbox("Region", ["All Regions"] + list(all_regions))

# Sales Method Filter
all_methods = sorted(df['Sales Method'].unique())
selected_method = st.sidebar.selectbox("Sales Method", ["All Methods"] + list(all_methods))

# Apply Filter logic
filtered_df = df.copy()

if selected_retailer != "All Retailers":
    filtered_df = filtered_df[filtered_df['Retailer'] == selected_retailer]
    
if selected_product != "All Products":
    filtered_df = filtered_df[filtered_df['Product'] == selected_product]
    
if selected_region != "All Regions":
    filtered_df = filtered_df[filtered_df['Region'] == selected_region]
    
if selected_method != "All Methods":
    filtered_df = filtered_df[filtered_df['Sales Method'] == selected_method]

# Reset filters helper
if st.sidebar.button("Clear All Filters"):
    st.rerun()

# ==========================================
# MAIN CONTENT
# ==========================================
st.title("📈 Adidas US Sales & Revenue Dashboard")
st.markdown("A premium visual tracking dashboard designed for Business Intelligence and Sales Performance analysis.")

st.markdown("---")

# ==========================================
# KPI CARD METRICS
# ==========================================
kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

total_sales = filtered_df['Total Sales'].sum()
total_profit = filtered_df['Operating Profit'].sum()
total_units = filtered_df['Units Sold'].sum()
avg_margin = filtered_df['Operating Margin'].mean()
avg_price = total_sales / total_units if total_units > 0 else 0

# Format display helpers
def format_millions(val):
    if val >= 1_000_000:
        return f"${val / 1_000_000:.2f}M"
    return f"${val:,.2f}"

kpi1.metric(
    label="Total Sales Revenue",
    value=format_millions(total_sales),
    help="Sum of total revenue generated by sales transactions."
)

kpi2.metric(
    label="Operating Profit",
    value=format_millions(total_profit),
    help="Operating profit earned from sales."
)

kpi3.metric(
    label="Avg. Operating Margin",
    value=f"{avg_margin:.1f}%" if not pd.isna(avg_margin) else "0.0%",
    help="Average percentage profit margin per sale row."
)

kpi4.metric(
    label="Total Units Sold",
    value=f"{total_units:,}",
    help="Total volume of products sold."
)

kpi5.metric(
    label="Weighted Avg Price",
    value=f"${avg_price:.2f}",
    help="Weighted average pricing calculated as total sales divided by units sold."
)

st.markdown("---")

# ==========================================
# GRAPH VISUALIZATIONS
# ==========================================
col1, col2 = st.columns(2)

with col1:
    st.subheader("📅 Monthly Sales & Revenue Trend")
    # Resample sales by month
    monthly_trend = filtered_df.set_index('Invoice Date').resample('ME')[['Total Sales', 'Operating Profit']].sum().reset_index()
    
    fig_trend = go.Figure()
    fig_trend.add_trace(go.Scatter(
        x=monthly_trend['Invoice Date'], 
        y=monthly_trend['Total Sales'], 
        mode='lines+markers',
        name='Total Sales',
        line=dict(color='#6366f1', width=3),
        fill='tozeroy',
        fillcolor='rgba(99, 102, 241, 0.1)'
    ))
    fig_trend.add_trace(go.Scatter(
        x=monthly_trend['Invoice Date'], 
        y=monthly_trend['Operating Profit'], 
        mode='lines+markers',
        name='Operating Profit',
        line=dict(color='#14b8a6', width=2, dash='dash')
    ))
    fig_trend.update_layout(
        xaxis_title="Timeline",
        yaxis_title="Revenue ($)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=20, r=20, t=30, b=20),
        height=380,
        hovermode="x unified"
    )
    st.plotly_chart(fig_trend, use_container_width=True)

with col2:
    st.subheader("👟 Sales Revenue by Product Line")
    product_sales = filtered_df.groupby('Product')['Total Sales'].sum().sort_values(ascending=True).reset_index()
    
    fig_product = px.bar(
        product_sales,
        x='Total Sales',
        y='Product',
        orientation='h',
        color='Total Sales',
        color_continuous_scale=px.colors.sequential.Viridis,
        labels={'Total Sales': 'Revenue ($)', 'Product': 'Product Line'}
    )
    fig_product.update_layout(
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=30, b=20),
        height=380
    )
    st.plotly_chart(fig_product, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    st.subheader("🛒 Sales Method Distribution")
    method_sales = filtered_df.groupby('Sales Method')['Total Sales'].sum().reset_index()
    
    fig_method = px.pie(
        method_sales,
        values='Total Sales',
        names='Sales Method',
        hole=0.4,
        color_discrete_sequence=['#6366f1', '#14b8a6', '#f59e0b']
    )
    fig_method.update_traces(textposition='inside', textinfo='percent+label')
    fig_method.update_layout(
        margin=dict(l=20, r=20, t=30, b=20),
        height=380,
        legend=dict(orientation="h", yanchor="bottom", y=-0.1, xanchor="center", x=0.5)
    )
    st.plotly_chart(fig_method, use_container_width=True)

with col4:
    st.subheader("🗺️ Regional Sales & Profit Comparison")
    regional_data = filtered_df.groupby('Region')[['Total Sales', 'Operating Profit']].sum().reset_index()
    
    fig_region = go.Figure(data=[
        go.Bar(name='Total Sales', x=regional_data['Region'], y=regional_data['Total Sales'], marker_color='#3b82f6'),
        go.Bar(name='Operating Profit', x=regional_data['Region'], y=regional_data['Operating Profit'], marker_color='#10b981')
    ])
    fig_region.update_layout(
        barmode='group',
        xaxis_title="Region",
        yaxis_title="Amount ($)",
        margin=dict(l=20, r=20, t=30, b=20),
        height=380,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_region, use_container_width=True)

st.markdown("---")

# ==========================================
# RAW DATA EXPLORER
# ==========================================
st.subheader("🔍 Interactive Data Explorer")
search_term = st.text_input("Search raw dataset by Product, Retailer, City, State, or Method:", "")

if search_term:
    search_term = search_term.lower()
    search_mask = (
        filtered_df['Product'].astype(str).str.lower().str.contains(search_term) |
        filtered_df['Retailer'].astype(str).str.lower().str.contains(search_term) |
        filtered_df['City'].astype(str).str.lower().str.contains(search_term) |
        filtered_df['State'].astype(str).str.lower().str.contains(search_term) |
        filtered_df['Region'].astype(str).str.lower().str.contains(search_term) |
        filtered_df['Sales Method'].astype(str).str.lower().str.contains(search_term)
    )
    display_df = filtered_df[search_mask]
else:
    display_df = filtered_df

st.write(f"Showing **{len(display_df):,}** of **{len(filtered_df):,}** filtered rows:")

# Format table values nicely
formatted_display_df = display_df.copy()
formatted_display_df['Invoice Date'] = formatted_display_df['Invoice Date'].dt.strftime('%m/%d/%Y')
formatted_display_df['Price per Unit'] = formatted_display_df['Price per Unit'].map('${:,.2f}'.format)
formatted_display_df['Units Sold'] = formatted_display_df['Units Sold'].map('{:,}'.format)
formatted_display_df['Total Sales'] = formatted_display_df['Total Sales'].map('${:,.2f}'.format)
formatted_display_df['Operating Profit'] = formatted_display_df['Operating Profit'].map('${:,.2f}'.format)
formatted_display_df['Operating Margin'] = formatted_display_df['Operating Margin'].map('{:.1f}%'.format)

st.dataframe(formatted_display_df, use_container_width=True)
