import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json

# Configure the Streamlit page
st.set_page_config(
    page_title="API Data Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f2937;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    .stAlert {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Mock API function - Replace this with your actual API call
def fetch_api_data(api_url, api_key=None):
    """
    Fetch data from external API
    Replace this function with your actual API call
    """
    try:
        # Mock data structure - replace with actual API call
        # Example: response = requests.get(api_url, headers={'Authorization': f'Bearer {api_key}'})
        
        # Generate mock data for demonstration
        import random
        dates = []
        mock_data = []
        
        # Generate data for the last 30 days
        for i in range(30):
            date = (datetime.now() - timedelta(days=29-i)).strftime('%Y-%m-%d')
            dates.append(date)
            
            # Generate random data for data1 to data5
            data_point = {
                'date': date,
                'data1': random.randint(10, 100),
                'data2': random.randint(5, 80),
                'data3': random.randint(15, 120),
                'data4': random.randint(8, 90),
                'data5': random.randint(12, 110)
            }
            mock_data.append(data_point)
        
        return mock_data
        
        # Uncomment and modify this section for your actual API:
        """
        headers = {}
        if api_key:
            headers['Authorization'] = f'Bearer {api_key}'
        
        response = requests.get(api_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        # Process your API response here based on its structure
        # Expected format: list of dictionaries with 'date', 'data1', 'data2', etc.
        
        return data
        """
        
    except requests.RequestException as e:
        st.error(f"Error fetching data from API: {str(e)}")
        return None
    except Exception as e:
        st.error(f"Error processing API data: {str(e)}")
        return None

def create_stacked_bar_chart(df):
    """Create a stacked bar chart using Plotly"""
    
    # Define colors for each data series
    colors = {
        'data1': '#FF6B6B',  # Red
        'data2': '#4ECDC4',  # Teal
        'data3': '#45B7D1',  # Blue
        'data4': '#96CEB4',  # Green
        'data5': '#FECA57'   # Yellow
    }
    
    fig = go.Figure()
    
    # Add each data series as a bar
    for column in ['data1', 'data2', 'data3', 'data4', 'data5']:
        fig.add_trace(go.Bar(
            name=column.upper(),
            x=df['date'],
            y=df[column],
            marker_color=colors[column],
            hovertemplate=f'<b>{column.upper()}</b><br>' +
                         'Date: %{x}<br>' +
                         'Count: %{y}<br>' +
                         '<extra></extra>'
        ))
    
    # Update layout
    fig.update_layout(
        barmode='stack',
        title={
            'text': 'Stacked Bar Chart - API Data Over Time',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 24, 'color': '#1f2937'}
        },
        xaxis_title='Date',
        yaxis_title='Count',
        xaxis={
            'tickangle': -45,
            'title_font': {'size': 14},
            'tickfont': {'size': 12}
        },
        yaxis={
            'title_font': {'size': 14},
            'tickfont': {'size': 12}
        },
        legend={
            'orientation': 'h',
            'yanchor': 'bottom',
            'y': 1.02,
            'xanchor': 'right',
            'x': 1
        },
        height=600,
        margin=dict(l=50, r=50, t=100, b=100)
    )
    
    return fig

def main():
    # App header
    st.markdown('<h1 class="main-header">📊 API Data Dashboard</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar for API configuration
    st.sidebar.header("🔧 API Configuration")
    
    # API URL input
    api_url = st.sidebar.text_input(
        "API URL:",
        value="https://api.example.com/data",
        help="Enter the URL of your API endpoint"
    )
    
    # API Key input (optional)
    api_key = st.sidebar.text_input(
        "API Key (optional):",
        value="",
        type="password",
        help="Enter your API key if required"
    )
    
    # Auto-refresh option
    auto_refresh = st.sidebar.checkbox("Auto-refresh every 5 minutes", value=False)
    
    if auto_refresh:
        # Auto refresh every 5 minutes (300 seconds)
        st.sidebar.info("⏰ Auto-refresh enabled")
        st.rerun()
    
    # Manual refresh button
    if st.sidebar.button("🔄 Refresh Data", type="primary"):
        st.cache_data.clear()
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📝 Instructions")
    st.sidebar.markdown("""
    1. Enter your API URL above
    2. Add API key if required
    3. Click 'Refresh Data' to fetch latest data
    4. Your API should return data in this format:
    ```json
    [
        {
            "date": "2024-01-01",
            "data1": 50,
            "data2": 30,
            "data3": 70,
            "data4": 40,
            "data5": 60
        }
    ]
    ```
    """)
    
    # Main content area
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.subheader("📈 Data Visualization")
    
    with col2:
        st.subheader("📊 Summary Stats")
    
    # Fetch data with caching
    @st.cache_data(ttl=300)  # Cache for 5 minutes
    def get_data(url, key):
        return fetch_api_data(url, key)
    
    # Load data
    with st.spinner("Fetching data from API..."):
        raw_data = get_data(api_url, api_key)
    
    if raw_data:
        try:
            # Convert to DataFrame
            df = pd.DataFrame(raw_data)
            
            # Ensure date column is properly formatted
            df['date'] = pd.to_datetime(df['date']).dt.strftime('%Y-%m-%d')
            
            # Sort by date
            df = df.sort_values('date')
            
            # Display success message
            st.success(f"✅ Successfully loaded {len(df)} data points")
            
            # Create two columns for layout
            col1, col2 = st.columns([3, 1])
            
            with col1:
                # Create and display the stacked bar chart
                fig = create_stacked_bar_chart(df)
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Display summary statistics
                st.markdown("### Summary Statistics")
                
                # Calculate totals for each data series
                for column in ['data1', 'data2', 'data3', 'data4', 'data5']:
                    total = df[column].sum()
                    avg = df[column].mean()
                    
                    st.markdown(f"""
                    <div class="metric-container">
                        <h4>{column.upper()}</h4>
                        <p>Total: <strong>{total:,.0f}</strong></p>
                        <p>Average: <strong>{avg:.1f}</strong></p>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Overall statistics
                grand_total = df[['data1', 'data2', 'data3', 'data4', 'data5']].sum().sum()
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); 
                           padding: 1rem; border-radius: 10px; color: white; text-align: center; margin: 1rem 0;">
                    <h3>Grand Total</h3>
                    <h2>{grand_total:,.0f}</h2>
                </div>
                """, unsafe_allow_html=True)
            
            # Display raw data table
            st.markdown("---")
            st.subheader("📋 Raw Data")
            
            # Add filters
            col1, col2, col3 = st.columns(3)
            with col1:
                start_date = st.date_input("Start Date", value=pd.to_datetime(df['date'].min()))
            with col2:
                end_date = st.date_input("End Date", value=pd.to_datetime(df['date'].max()))
            with col3:
                show_totals = st.checkbox("Show row totals", value=True)
            
            # Filter data based on date range
            filtered_df = df[
                (pd.to_datetime(df['date']) >= pd.to_datetime(start_date)) & 
                (pd.to_datetime(df['date']) <= pd.to_datetime(end_date))
            ].copy()
            
            # Add totals column if requested
            if show_totals:
                filtered_df['Total'] = filtered_df[['data1', 'data2', 'data3', 'data4', 'data5']].sum(axis=1)
            
            # Display filtered data
            st.dataframe(
                filtered_df,
                use_container_width=True,
                hide_index=True
            )
            
            # Download button
            csv = filtered_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Data as CSV",
                data=csv,
                file_name=f"api_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
            
        except Exception as e:
            st.error(f"Error processing data: {str(e)}")
            st.info("Please check that your API returns data in the expected format.")
    
    else:
        st.warning("⚠️ No data available. Please check your API URL and try again.")
        st.info("""
        **Expected API Response Format:**
        ```json
        [
            {
                "date": "2024-01-01",
                "data1": 50,
                "data2": 30,
                "data3": 70,
                "data4": 40,
                "data5": 60
            },
            {
                "date": "2024-01-02",
                "data1": 45,
                "data2": 35,
                "data3": 65,
                "data4": 38,
                "data5": 55
            }
        ]
        ```
        """)

if __name__ == "__main__":
    main()