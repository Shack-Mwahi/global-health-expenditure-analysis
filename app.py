# Import required libraries for the web app and data handling
import pandas as pd
import streamlit as st


# Cache the data loading step so the CSV isn't re-read on every interaction
@st.cache_data
def load_data():
    # Read the World Bank health expenditure dataset from Downloads
    df = pd.read_csv(
        r"C:\Users\ADMIN\Downloads\WB_HNP_SH_XPD_CHEX_GD_ZS.csv"
    )
    # Remove rows where the expenditure value is missing
    df_clean = df.dropna(subset=['OBS_VALUE'])
    return df_clean


# Load the cleaned dataset into a DataFrame
df = load_data()

# Display the main dashboard title
st.title("Global Health Expenditure Dashboard")

# Add a filter section in the sidebar with a year dropdown menu
st.sidebar.title("Filter")
selected = st.sidebar.selectbox(
    "Select Year", options=sorted(df["TIME_PERIOD"].unique())
)

# Filter the dataset to keep only rows for the selected year
df_filtered = df[df["TIME_PERIOD"] == selected]

# Calculate and display the global average spending as a KPI metric
year_mean = df_filtered["OBS_VALUE"].mean()
st.metric("Global Average Spending (% of GDP)", f"{year_mean:.2f}%")

# Add a dynamic subheader reflecting the chosen year
st.subheader(f"Highest Spending Areas in {selected}")

# Group by region/country, compute the average spending, and get the top 10
top_10_year = (
    df_filtered.groupby("REF_AREA_LABEL")["OBS_VALUE"]
    .mean()
    .nlargest(10)
)

# Plot the top 10 highest spending areas as a bar chart
st.bar_chart(top_10_year)

# Add a collapsible section to view the raw filtered data table
with st.expander("View Underlying Data"):
    st.dataframe(df_filtered)