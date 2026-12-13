import sys
import polars as pl
import streamlit as st

# Force UTF-8 encoding to prevent Windows crashes
sys.stdout.reconfigure(encoding='utf-8')

# 1. Give the web page a title
st.title("TfL Lift Reliability Dashboard")

# 2. Load the data into the variable 'df'
df = pl.read_csv('tfl_stations.csv')

# 3. DATA CLEANING
# We use strict=False so that if the computer sees a hyphen (" - "), 
# it turns it into a blank value (null) instead of crashing.
df_clean = df.with_columns([
    pl.col("Minutes OOS").str.replace_all(",", "").cast(pl.Int64, strict=False),
    pl.col("Outages").str.replace_all(",", "").cast(pl.Int64, strict=False)
])

# 4. Draw the Top 10 Bar Chart
top_10 = df_clean.sort("Minutes OOS", descending=True).head(10)
st.write("Top 10 Stations with the Most Minutes Out of Service:")
st.bar_chart(top_10, x="LCS1_DESCRIPTION", y="Minutes OOS")

# 5. ADDING INTERACTIVITY
st.subheader("Explore Specific Stations")

# Create a sorted list of unique station names
stations = df_clean["LCS1_DESCRIPTION"].unique().sort().to_list()

# Add a dropdown menu (Widget)
selected_station = st.selectbox("Choose a station to investigate:", stations)

# Filter the data based on the user's selection
filtered_data = df_clean.filter(pl.col("LCS1_DESCRIPTION") == selected_station)

# Display the filtered data
st.write(f"Details for {selected_station}:")
st.dataframe(filtered_data)