import streamlit as st
import pandas as pd
import os
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Nassau Candy Shipping Analysis",
    layout="wide"
)

# Get project folder path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load datasets
processed_data = pd.read_csv(
    os.path.join(BASE_DIR, "data", "processed_nassau_candy.csv")
)

route_data = pd.read_csv(
    os.path.join(BASE_DIR, "data", "route_analysis.csv")
)

# Convert Order Date to datetime
processed_data["Order Date"] = pd.to_datetime(
    processed_data["Order Date"]
)

# Dashboard title
st.title("Factory-to-Customer Shipping Route Efficiency Analysis")
st.write("Nassau Candy Distributor")


# =========================================================
# SIDEBAR FILTERS
# =========================================================

st.sidebar.header("Dashboard Filters")

# Region filter
region_options = ["All"] + sorted(
    processed_data["Region"].dropna().unique().tolist()
)

selected_region = st.sidebar.selectbox(
    "Region",
    region_options
)

# State filter
state_options = ["All"] + sorted(
    processed_data["State/Province"].dropna().unique().tolist()
)

selected_state = st.sidebar.selectbox(
    "State / Province",
    state_options
)

# Ship Mode filter
ship_mode_options = ["All"] + sorted(
    processed_data["Ship Mode"].dropna().unique().tolist()
)

selected_ship_mode = st.sidebar.selectbox(
    "Ship Mode",
    ship_mode_options
)

# Date Range filter
min_order_date = processed_data["Order Date"].min().date()
max_order_date = processed_data["Order Date"].max().date()

selected_date_range = st.sidebar.date_input(
    "Order Date Range",
    value=(min_order_date, max_order_date),
    min_value=min_order_date,
    max_value=max_order_date
)

# Lead-Time Threshold filter
max_lead_time = int(
    processed_data["Shipping Lead Time"].max()
)

selected_lead_threshold = st.sidebar.slider(
    "Lead-Time Threshold (days)",
    min_value=0,
    max_value=max_lead_time,
    value=1598
)


# =========================================================
# APPLY FILTERS
# =========================================================

filtered_data = processed_data.copy()

# Apply Region filter
if selected_region != "All":
    filtered_data = filtered_data[
        filtered_data["Region"] == selected_region
    ]

# Apply State filter
if selected_state != "All":
    filtered_data = filtered_data[
        filtered_data["State/Province"] == selected_state
    ]

# Apply Ship Mode filter
if selected_ship_mode != "All":
    filtered_data = filtered_data[
        filtered_data["Ship Mode"] == selected_ship_mode
    ]

# Apply Date Range filter
if len(selected_date_range) == 2:
    start_date, end_date = selected_date_range

    filtered_data = filtered_data[
        (filtered_data["Order Date"].dt.date >= start_date)
        & (filtered_data["Order Date"].dt.date <= end_date)
    ]
    
# Apply Lead-Time filter
filtered_data = filtered_data[
    filtered_data["Shipping Lead Time"] <= selected_lead_threshold
]


# =========================================================
# FILTER ROUTE DATA
# =========================================================

filtered_routes = (
    filtered_data["Factory"]
    + " → "
    + filtered_data["State/Province"]
)

filtered_route_data = route_data[
    route_data["Route"].isin(filtered_routes.unique())
]


# =========================================================
# DATASET OVERVIEW
# =========================================================

st.subheader("Dataset Overview")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Shipments",
        filtered_data["Order ID"].nunique()
    )

with col2:
    st.metric(
        "Total Routes",
        filtered_route_data["Route"].nunique()
    )


# =========================================================
# ROUTE EFFICIENCY OVERVIEW
# =========================================================

st.subheader("Route Efficiency Overview")

# Create route-level analysis from filtered data
filtered_route_analysis = (
    filtered_data.groupby("Route")
    .agg(
        Total_Shipments=("Order ID", "nunique"),
        Average_Lead_Time=("Shipping Lead Time", "mean"),
        Lead_Time_Variability=("Shipping Lead Time", "std")
    )
    .reset_index()
)

filtered_route_analysis["Lead_Time_Variability"] = (
    filtered_route_analysis["Lead_Time_Variability"].fillna(0)
)

# Sort routes from fastest to slowest
filtered_route_analysis = filtered_route_analysis.sort_values(
    "Average_Lead_Time",
    ascending=True
)


# =========================================================
# TOP 10 MOST EFFICIENT ROUTES
# =========================================================

st.write("### Top 10 Most Efficient Routes")

top_10_routes = filtered_route_analysis.head(10).copy()

top_10_display = top_10_routes.rename(
    columns={
        "Total_Shipments": "Total Shipments",
        "Average_Lead_Time": "Average Lead Time",
        "Lead_Time_Variability": "Lead Time Variability"
    }
)

st.dataframe(
    top_10_display,
    width="stretch"
)


# =========================================================
# BOTTOM 10 LEAST EFFICIENT ROUTES
# =========================================================

st.write("### Bottom 10 Least Efficient Routes")

bottom_10_routes = filtered_route_analysis.sort_values(
    "Average_Lead_Time",
    ascending=False
).head(10).copy()

bottom_10_display = bottom_10_routes.rename(
    columns={
        "Total_Shipments": "Total Shipments",
        "Average_Lead_Time": "Average Lead Time",
        "Lead_Time_Variability": "Lead Time Variability"
    }
)

st.dataframe(
    bottom_10_display,
    width="stretch"
)


# =========================================================
# GEOGRAPHIC SHIPPING MAP
# =========================================================

st.subheader("Geographic Shipping Map")

# Calculate state-level shipping performance
state_map_data = (
    filtered_data.groupby("State/Province")
    .agg(
        Total_Shipments=("Order ID", "nunique"),
        Average_Lead_Time=("Shipping Lead Time", "mean")
    )
    .reset_index()
)


# US state abbreviations
state_abbreviations = {
    "Alabama": "AL",
    "Arizona": "AZ",
    "Arkansas": "AR",
    "California": "CA",
    "Colorado": "CO",
    "Connecticut": "CT",
    "Delaware": "DE",
    "Florida": "FL",
    "Georgia": "GA",
    "Idaho": "ID",
    "Illinois": "IL",
    "Indiana": "IN",
    "Iowa": "IA",
    "Kansas": "KS",
    "Kentucky": "KY",
    "Louisiana": "LA",
    "Maine": "ME",
    "Maryland": "MD",
    "Massachusetts": "MA",
    "Michigan": "MI",
    "Minnesota": "MN",
    "Mississippi": "MS",
    "Missouri": "MO",
    "Montana": "MT",
    "Nebraska": "NE",
    "Nevada": "NV",
    "New Hampshire": "NH",
    "New Jersey": "NJ",
    "New Mexico": "NM",
    "New York": "NY",
    "North Carolina": "NC",
    "North Dakota": "ND",
    "Ohio": "OH",
    "Oklahoma": "OK",
    "Oregon": "OR",
    "Pennsylvania": "PA",
    "Rhode Island": "RI",
    "South Carolina": "SC",
    "South Dakota": "SD",
    "Tennessee": "TN",
    "Texas": "TX",
    "Utah": "UT",
    "Vermont": "VT",
    "Virginia": "VA",
    "Washington": "WA",
    "West Virginia": "WV",
    "Wisconsin": "WI",
    "Wyoming": "WY"
}

state_map_data["State_Code"] = state_map_data[
    "State/Province"
].map(state_abbreviations)

# Keep only US states
state_map_data = state_map_data.dropna(
    subset=["State_Code"]
)


# Create the US geographic map
fig = px.choropleth(
    state_map_data,
    locations="State_Code",
    locationmode="USA-states",
    color="Average_Lead_Time",
    scope="usa",
    hover_name="State/Province",
    hover_data={
        "State_Code": False,
        "Total_Shipments": True,
        "Average_Lead_Time": True
    },
    labels={
        "Total_Shipments": "Total Shipments",
        "Average_Lead_Time": "Average Lead Time"
    },
    title="Average Shipping Lead Time by State"
)

st.plotly_chart(
    fig,
    width="stretch"
)


# =========================================================
# GEOGRAPHIC BOTTLENECK ANALYSIS
# =========================================================

st.write("### Geographic Bottleneck Analysis")

# Calculate median values for identifying bottlenecks
median_lead_time = state_map_data["Average_Lead_Time"].median()
median_shipments = state_map_data["Total_Shipments"].median()

# Identify states with both high shipment volume and high lead time
bottleneck_states = state_map_data[
    (state_map_data["Average_Lead_Time"] >= median_lead_time)
    & (state_map_data["Total_Shipments"] >= median_shipments)
].copy()

# Sort bottleneck states by lead time
bottleneck_states = bottleneck_states.sort_values(
    "Average_Lead_Time",
    ascending=False
)

st.write(
    "States with above-median shipment volume and above-median "
    "average shipping lead time:"
)

bottleneck_display = bottleneck_states[
    [
        "State/Province",
        "Total_Shipments",
        "Average_Lead_Time"
    ]
].rename(
    columns={
        "State/Province": "State / Province",
        "Total_Shipments": "Total Shipments",
        "Average_Lead_Time": "Average Lead Time"
    }
)

st.dataframe(
    bottleneck_display,
    width="stretch"
)


# =========================================================
# SHIP MODE COMPARISON
# =========================================================

st.subheader("Ship Mode Comparison")

# Calculate ship mode performance
ship_mode_analysis = (
    filtered_data.groupby("Ship Mode")
    .agg(
        Total_Shipments=("Order ID", "nunique"),
        Average_Lead_Time=("Shipping Lead Time", "mean"),
        Average_Cost=("Cost", "mean")
    )
    .reset_index()
)

# Sort by average lead time
ship_mode_analysis = ship_mode_analysis.sort_values(
    "Average_Lead_Time",
    ascending=True
)

# Display ship mode performance table
st.write("### Ship Mode Performance")

st.dataframe(
    ship_mode_analysis.rename(
        columns={
            "Ship Mode": "Ship Mode",
            "Total_Shipments": "Total Shipments",
            "Average_Lead_Time": "Average Lead Time",
            "Average_Cost": "Average Cost"
        }
    ),
    width="stretch"
)

# Average lead time by ship mode
fig_ship_mode = px.bar(
    ship_mode_analysis,
    x="Ship Mode",
    y="Average_Lead_Time",
    title="Average Shipping Lead Time by Ship Mode",
    labels={
        "Ship Mode": "Ship Mode",
        "Average_Lead_Time": "Average Lead Time"
    }
)

st.plotly_chart(
    fig_ship_mode,
    width="stretch"
)


# =========================================================
# ROUTE DRILL-DOWN
# =========================================================

st.subheader("Route Drill-Down")

# Create route options from filtered data
route_options = sorted(
    filtered_data["Route"].dropna().unique().tolist()
)

if len(route_options) > 0:

    selected_route = st.selectbox(
        "Select a Route",
        route_options
    )

else:
    selected_route = None
    st.info("No routes available for the selected filters.")


# Selected route performance
if selected_route is not None:

    selected_route_data = filtered_data[
        filtered_data["Route"] == selected_route
    ]

    st.write("### Selected Route Performance")

    route_summary = pd.DataFrame({
        "Metric": [
            "Total Shipments",
            "Average Lead Time",
            "Lead Time Variability"
        ],
        "Value": [
            selected_route_data["Order ID"].nunique(),
            selected_route_data["Shipping Lead Time"].mean(),
            selected_route_data["Shipping Lead Time"].std()
        ]
    })

    route_summary["Value"] = route_summary["Value"].fillna(0)

    st.dataframe(
        route_summary,
        width="stretch"
    )


    # =====================================================
    # ORDER-LEVEL SHIPMENT TIMELINE
    # =====================================================

    st.write("### Order-Level Shipment Timeline")

    order_timeline = selected_route_data[
        [
            "Order ID",
            "Order Date",
            "Ship Date",
            "Ship Mode",
            "Shipping Lead Time"
        ]
    ].copy()

    order_timeline = order_timeline.sort_values(
        "Order Date"
    )

    # Keep clean display names
    order_timeline_display = order_timeline.rename(
        columns={
            "Order ID": "Order ID",
            "Order Date": "Order Date",
            "Ship Date": "Ship Date",
            "Ship Mode": "Ship Mode",
            "Shipping Lead Time": "Shipping Lead Time"
        }
    )

    st.dataframe(
        order_timeline_display,
        width="stretch"
    )
