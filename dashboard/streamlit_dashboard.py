import sqlite3

import pandas as pd

import streamlit as st

import folium

from streamlit_folium import st_folium


DATABASE = "data/vehicle_tracking.db"


# ==========================================
# Load Data
# ==========================================

def load_data():

    conn = sqlite3.connect(
        DATABASE
    )

    query = """
    SELECT *
    FROM tracking
    ORDER BY id DESC
    """

    df = pd.read_sql_query(
        query,
        conn
    )

    conn.close()

    return df


# ==========================================
# Dashboard
# ==========================================

st.set_page_config(
    page_title="Fleet Tracking Dashboard",
    layout="wide"
)

st.title(
    "🚗 IoT Fleet Tracking & Theft Prevention Platform"
)

df = load_data()

if df.empty:

    st.warning(
        "No vehicle data available."
    )

    st.stop()


# ==========================================
# KPIs
# ==========================================

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Records",
    len(df)
)

col2.metric(
    "Vehicles",
    df["vehicle_id"].nunique()
)

alert_count = len(
    df[df["alert"] != "NORMAL"]
)

col3.metric(
    "Alerts",
    alert_count
)


# ==========================================
# Latest Vehicle Positions
# ==========================================

st.subheader(
    "Latest Vehicle Locations"
)

latest = (
    df.sort_values("id")
      .groupby("vehicle_id")
      .tail(1)
)

st.dataframe(
    latest[
        [
            "vehicle_id",
            "latitude",
            "longitude",
            "speed",
            "alert"
        ]
    ]
)


# ==========================================
# Fleet Map
# ==========================================

st.subheader(
    "Fleet Map"
)

center_lat = latest[
    "latitude"
].mean()

center_lon = latest[
    "longitude"
].mean()

fleet_map = folium.Map(
    location=[
        center_lat,
        center_lon
    ],
    zoom_start=13
)

for _, row in latest.iterrows():

    popup = (
        f"{row['vehicle_id']}<br>"
        f"Speed: {row['speed']} km/h<br>"
        f"Alert: {row['alert']}"
    )

    folium.Marker(
        [
            row["latitude"],
            row["longitude"]
        ],
        popup=popup
    ).add_to(
        fleet_map
    )

st_folium(
    fleet_map,
    width=1200,
    height=500
)


# ==========================================
# Recent Telemetry
# ==========================================

st.subheader(
    "Recent Telemetry"
)

st.dataframe(
    df.head(20)
)