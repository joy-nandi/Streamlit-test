import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Industry Resource Analysis",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 Industry - Actuals VS Forecasted")
st.markdown("### Resource Hours Analysis Dashboard")

# Sample data based on the chart
data = {
    'Month': ['October', 'November', 'December', 'Jan', 'Feb', 'Mar', 'April', 'May', 'June', 'July', 'August', 'September', 'October'],
    'Actual Hours': [80, 48, 56, 116, 171, 118, 189, 124, 205, 214, 274, 178, 0],
    'Forecasted Hours': [90, 110, 68, 160, 200, 180, 180, 150, 220, 160, 150, 140, 180],
    'Utilization %': [89, 44, 82, 73, 86, 66, 105, 83, 93, 134, 183, 127, 0]
}

df = pd.DataFrame(data)

# Sidebar
st.sidebar.header("Filters & Options")
selected_months = st.sidebar.multiselect(
    "Select Months to Display",
    options=df['Month'].tolist(),
    default=df['Month'].tolist()
)

# Filter data
filtered_df = df[df['Month'].isin(selected_months)]

# Metrics Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    avg_actual = filtered_df['Actual Hours'].mean()
    st.metric("Avg Actual Hours", f"{avg_actual:.0f}")

with col2:
    avg_forecast = filtered_df['Forecasted Hours'].mean()
    st.metric("Avg Forecasted Hours", f"{avg_forecast:.0f}")

with col3:
    avg_utilization = filtered_df['Utilization %'].mean()
    st.metric("Avg Utilization", f"{avg_utilization:.0f}%")

with col4:
    max_actual = filtered_df['Actual Hours'].max()
    st.metric("Peak Actual Hours", f"{max_actual:.0f}")

# Main Chart
st.subheader("Resource Hours Comparison")

fig = go.Figure()

# Add Actual Hours bars
fig.add_trace(go.Bar(
    name='Actual Hours',
    x=filtered_df['Month'],
    y=filtered_df['Actual Hours'],
    marker_color='#FF8C42',
    text=filtered_df['Actual Hours'],
    textposition='outside'
))

# Add Forecasted Hours bars
fig.add_trace(go.Bar(
    name='Forecasted Hours',
    x=filtered_df['Month'],
    y=filtered_df['Forecasted Hours'],
    marker_color='#4A90E2',
    text=filtered_df['Forecasted Hours'],
    textposition='outside'
))

# Add Utilization % as text annotations
for i, row in filtered_df.iterrows():
    if row['Utilization %'] > 0:
        fig.add_annotation(
            x=row['Month'],
            y=5,
            text=f"{row['Utilization %']}%",
            showarrow=False,
            font=dict(size=10, color='black')
        )

fig.update_layout(
    barmode='group',
    height=500,
    xaxis_title="Month",
    yaxis_title="Resource Hours",
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1
    ),
    hovermode='x unified'
)

st.plotly_chart(fig, use_container_width=True)

# Data Table
st.subheader("Detailed Data")
st.dataframe(filtered_df, use_container_width=True)

# Analysis Section
st.subheader("📈 Key Insights")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Underutilization Periods:**")
    underutilized = filtered_df[filtered_df['Utilization %'] < 80]
    if not underutilized.empty:
        for _, row in underutilized.iterrows():
            st.write(f"- {row['Month']}: {row['Utilization %']}% ({row['Actual Hours']}/{row['Forecasted Hours']} hours)")
    else:
        st.write("No significant underutilization detected")

with col2:
    st.markdown("**Overutilization Periods:**")
    overutilized = filtered_df[filtered_df['Utilization %'] > 100]
    if not overutilized.empty:
        for _, row in overutilized.iterrows():
            st.write(f"- {row['Month']}: {row['Utilization %']}% ({row['Actual Hours']}/{row['Forecasted Hours']} hours)")
    else:
        st.write("No overutilization detected")

# Download Section
st.subheader("📥 Export Data")
csv = filtered_df.to_csv(index=False)
st.download_button(
    label="Download CSV",
    data=csv,
    file_name=f"resource_analysis_{datetime.now().strftime('%Y%m%d')}.csv",
    mime="text/csv"
)

# Footer
st.markdown("---")
st.markdown("*Dashboard created with Streamlit | Data visualization with Plotly*")

# Made with Bob
