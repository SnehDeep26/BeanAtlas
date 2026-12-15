import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import boto3

#Page Configuration

st.set_page_config(
    page_title="BeanAtlas | Coffee Quality Analytics",
    page_icon="☕",
    layout="wide"
)

#Color pallete for App

ESPRESSO = "#30221C"
CARAMEL = "#C58E50"
SAGE = "#829477"
CREAM = "#F5EFE6"

#Custom Styling for BEANATLAs

st.markdown("""
<style>

/* Main application */

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 2rem;
    max-width: 1600px;
}

/* Typography */

h1 {
    color: #344E41;
    font-weight: 750;
    letter-spacing: -1px;
}

h2, h3, h4 {
    color: #344E41;
    letter-spacing: -0.5px;
}

/* KPI cards */

[data-testid="stMetric"] {
    background-color: #E4EBE0;
    border: 1px solid #C9D5C5;
    border-top: 4px solid #527653;
    border-radius: 12px;
    padding: 16px;
    min-height: 105px;
}

[data-testid="stMetricLabel"] {
    color: #344E41;
    font-weight: 500;
}

[data-testid="stMetricValue"] {
    color: #30221C;
    font-weight: 650;
    font-size: 1.8rem;
}

/* Alternate KPI card colours */

[data-testid="stColumn"]:nth-child(even)
[data-testid="stMetric"] {
    background-color: #F2E4D2;
    border-color: #DDC8AE;
    border-top-color: #C58E50;
}

/* Forest green sidebar */

[data-testid="stSidebar"] {
    background-color: #344E41;
    border-right: 1px solid #293D33;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {
    color: #F5EFE6;
}

/* Sidebar dropdowns */

[data-testid="stSidebar"] [data-baseweb="select"] {
    background-color: #F5EFE6;
    border-radius: 8px;
}

[data-testid="stSidebar"] [data-baseweb="select"] p,
[data-testid="stSidebar"] [data-baseweb="select"] input {
    color: #30221C;
}

/* Navigation tabs */

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
    border-bottom: 1px solid #CDD8C9;
}

.stTabs [data-baseweb="tab"] {
    padding: 12px 20px;
    border-radius: 8px 8px 0 0;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #FFFFFF !important;
    background-color: #344E41;
}

.stTabs [aria-selected="true"] p {
    color: #FFFFFF !important;
}

/* Buttons */

.stButton > button {
    background-color: #E4EBE0;
    border: 1px solid #829477;
    border-radius: 8px;
    color: #344E41;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #344E41;
    color: #FFFFFF;
    border-color: #344E41;
}

.stButton > button:hover p {
    color: #FFFFFF;
}

/* Dividers */

hr {
    border-color: #CDD8C9;
}

/* Data tables */

[data-testid="stDataFrame"] {
    border-radius: 10px;
    overflow: hidden;
}


/* Improved navigation tabs */

.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    padding: 6px 0;
}

.stTabs button[data-baseweb="tab"] {
    padding: 10px 22px !important;
    height: 46px;
    border-radius: 8px !important;
    font-size: 15px;
}

/* Reduce excessive vertical spacing */

hr {
    margin-top: 0.8rem !important;
    margin-bottom: 0.8rem !important;
}


/* =========================================
   FULL-WIDTH NAVIGATION TABS
   ========================================= */

.stTabs [data-baseweb="tab-list"] {
    display: flex !important;
    width: 100% !important;
    gap: 14px !important;
    padding: 8px 0 18px 0 !important;
    border-bottom: none !important;
}

/* Individual navigation tabs */

.stTabs [data-baseweb="tab"] {
    flex: 1 1 0 !important;
    min-width: 0 !important;
    height: 65px !important;
    padding: 16px 12px !important;

    background-color: #E4EBE0 !important;
    color: #344E41 !important;

    border: 1px solid #C9D5C5 !important;
    border-radius: 10px !important;

    justify-content: center !important;
    align-items: center !important;

    font-size: 17px !important;
    font-weight: 700 !important;

    transition: background-color 0.2s ease;
}

/* Tab typography */

.stTabs [data-baseweb="tab"] p {
    font-size: 17px !important;
    font-weight: 700 !important;
    text-align: center !important;
    color: #344E41 !important;
}

/* Active tab */

.stTabs [data-baseweb="tab"][aria-selected="true"] {
    background-color: #344E41 !important;
    border-color: #344E41 !important;
    border-bottom: 4px solid #C58E50 !important;
    color: #FFFFFF !important;
}

.stTabs [data-baseweb="tab"][aria-selected="true"] p {
    color: #FFFFFF !important;
}

/* FULL-WIDTH BEANATLAS NAVIGATION */

[data-testid="stTabs"] [role="tablist"] {
    display: flex !important;
    width: 100% !important;
    gap: 12px !important;
    padding-bottom: 12px !important;
}

/* Expand each tab equally */

[data-testid="stTabs"] [role="tab"] {
    flex: 1 1 0% !important;
    width: 33.33% !important;
    min-width: 0 !important;
    min-height: 60px !important;
    padding: 14px 20px !important;

    display: flex !important;
    align-items: center !important;
    justify-content: center !important;

    background: #E4EBE0 !important;
    color: #344E41 !important;

    border: 1px solid #C9D5C5 !important;
    border-radius: 10px !important;

    font-size: 18px !important;
    font-weight: 700 !important;
}

/* Enlarge all text inside tabs */

[data-testid="stTabs"] [role="tab"] * {
    font-size: 18px !important;
    font-weight: 700 !important;
    color: inherit !important;
}

/* Selected tab */

[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    background: #344E41 !important;
    color: #FFFFFF !important;
    border: 1px solid #344E41 !important;
    border-bottom: 4px solid #C58E50 !important;
}

/* Hover */

[data-testid="stTabs"] [role="tab"]:hover {
    background: #CBD9C6 !important;
}

[data-testid="stTabs"] [role="tab"][aria-selected="true"]:hover {
    background: #486354 !important;
}

/* Hide default underline */

[data-testid="stTabs"] [data-baseweb="tab-highlight"],
[data-testid="stTabs"] [data-baseweb="tab-border"] {
    display: none !important;
}
/* Improve caption readability */

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: #6B6257 !important;
    opacity: 1 !important;
}

/* Sidebar caption contrast */

[data-testid="stSidebar"]
[data-testid="stCaptionContainer"] p {
    color: #E4EBE0 !important;
    opacity: 1 !important;
}

/* Sidebar slider handles */

[data-testid="stSidebar"] [role="slider"] {
    background-color: #DFC29E !important;
    border: 2px solid #FFFFFF !important;
    box-shadow: 0 0 0 2px #344E41 !important;
}

/* Origin Spotlight nested KPI cards */

[data-testid="stColumn"]
[data-testid="stColumn"]:nth-child(odd)
[data-testid="stMetric"] {
    background-color: #E4EBE0;
    border-color: #C9D5C5;
    border-top-color: #527653;
}

[data-testid="stColumn"]
[data-testid="stColumn"]:nth-child(even)
[data-testid="stMetric"] {
    background-color: #F2E4D2;
    border-color: #DDC8AE;
    border-top-color: #C58E50;
}

</style>
""", unsafe_allow_html=True)

#Loading the data

@st.cache_data(ttl=3600)
def load_data():
    s3 = boto3.client("s3", region_name="ca-central-1")

    response = s3.get_object(
        Bucket="ie-6600-kaur",
        Key="beanatlas/beanatlas_coffee_cleaned.csv"
    )

    return pd.read_csv(response["Body"])

df = load_data()

#Dashboard Introduction

st.markdown("""
<div style="
    background: linear-gradient(110deg, #293D33, #486354);
    padding: 28px 36px;
    border-radius: 14px;
    border-bottom: 4px solid #C58E50;
    margin-bottom: 20px;
">
<div style="color:#DCE7D8; font-size:12px; letter-spacing:3px;">
    COFFEE QUALITY INTELLIGENCE
</div>
<div style="color:#FFFFFF; font-size:46px; font-weight:750;">
    ☕ BeanAtlas
</div>
<div style="color:#DFC29E; font-size:23px; margin-bottom:16px;">
    From Farm to Cup
</div>
<div style="color:#FFFFFF; font-size:17px; font-weight:600;">
    What makes an exceptional cup of coffee?
</div>
<div style="color:#E4EBE0; font-size:15px; line-height:1.7; margin-top:8px;">
    Discover the geography, growing conditions, processing
    techniques and sensory characteristics behind coffee
    quality through historical Coffee Quality Institute data.
</div>
</div>
""", unsafe_allow_html=True)

#Sidebar Filters

st.sidebar.title("Explore the Data")

st.sidebar.caption(
    "Leave a category filter empty to include all options."
)

countries = sorted(
    df["country_of_origin"].dropna().unique()
)

selected_countries = st.sidebar.multiselect(
    "Country of origin",
    options=countries,
    default=[]
)

methods = sorted(
    df["processing_method"].dropna().unique()
)

selected_methods = st.sidebar.multiselect(
    "Processing method",
    options=methods,
    default=[]
)

species = sorted(
    df["species"].dropna().unique()
)

selected_species = st.sidebar.multiselect(
    "Coffee species",
    options=species,
    default=[]
)

score_range = st.sidebar.slider(
    "Cup score range",
    min_value=float(df["total_cup_points"].min()),
    max_value=float(df["total_cup_points"].max()),
    value=(
        float(df["total_cup_points"].min()),
        float(df["total_cup_points"].max())
    ),
    step=0.5
)

#Apply filters to the dataset

filtered = df.copy()

if selected_countries:
    filtered = filtered[
        filtered["country_of_origin"].isin(
            selected_countries
        )
    ]

if selected_methods:
    filtered = filtered[
        filtered["processing_method"].isin(
            selected_methods
        )
    ]

if selected_species:
    filtered = filtered[
        filtered["species"].isin(
            selected_species
        )
    ]

filtered = filtered[
    filtered["total_cup_points"].between(
        score_range[0],
        score_range[1]
    )
]

if filtered.empty:

    st.warning(
        "No coffee samples match the selected filters. "
        "Clear a filter or widen the score range."
    )

    st.stop()

# Key Performance Indicators (KPIs)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Coffee Samples",
    f"{len(filtered):,}"
)

col2.metric(
    "Known Origins",
    filtered.loc[
        filtered["country_of_origin"] != "Unknown",
        "country_of_origin"
    ].nunique()
)

col3.metric(
    "Average Cup Score",
    f"{filtered['total_cup_points'].mean():.2f}"
)

altitude = filtered["altitude_analysis_meters"].median()

col4.metric(
    "Median Altitude",
    f"{altitude:,.0f} m"
    if pd.notna(altitude)
    else "N/A"
)

st.divider()

#Dashboard Tabs

tab1, tab2, tab3 = st.tabs([
    "🌍  Global Origins",
    "🔬  Science of Quality",
    "☕  Sensory Explorer"
])

# TAB 1: GLOBAL COFFEE ORIGINS

with tab1:

    st.header("Global Coffee Origins")

    st.markdown("""
    Coffee is grown across diverse geographical regions.
    Explore how the quality of assessed coffee samples
    varies across different origins.
    """)

    # Aggregate coffee quality by original origin

    origin_data = (
        filtered[
            filtered["country_of_origin"] != "Unknown"
        ]
        .groupby("country_of_origin")
        .agg(
            average_score=("total_cup_points", "mean"),
            median_score=("total_cup_points", "median"),
            samples=("total_cup_points", "count")
        )
        .reset_index()
    )

    # Interactive World Map and Origin Spotlight

    st.subheader("Coffee Around the World")

    st.write(
        "Explore the geographical distribution, quality "
        "and growing characteristics of assessed coffees."
    )

    metric_options = {
        "Sample Count": "samples",
        "Average Cup Score": "average_score",
        "Median Cup Score": "median_score"
    }

    map_metric = st.radio(
        "Display map by",
        options=list(metric_options.keys()),
        horizontal=True,
        key="map_metric"
    )

    selected_metric = metric_options[map_metric]

    #Helpful functions for data aggregation and formatting

    def most_common_method(values):

        known = values.dropna()

        known = known[known != "Unknown"]

        modes = known.mode()

        return (
            " / ".join(modes.astype(str))
            if not modes.empty
            else "Not recorded"
        )

    def format_altitude(value):

        return (
            f"{value:,.0f} m"
            if pd.notna(value)
            else "Not recorded"
        )

    #Prepare Geographical Data for Mapping

    map_source = filtered[
        filtered["country_of_origin"] != "Unknown"
    ].copy()

    map_source["map_country"] = (
        map_source["country_of_origin"].replace({
            "United States (Hawaii)": "United States",
            "United States (Puerto Rico)": "Puerto Rico",
            "Tanzania, United Republic Of": "Tanzania",
            "Cote d?Ivoire": "Ivory Coast"
        })
    )

    map_data = (
        map_source.groupby("map_country")
        .agg(
            samples=("total_cup_points", "count"),
            average_score=("total_cup_points", "mean"),
            median_score=("total_cup_points", "median"),
            highest_score=("total_cup_points", "max"),
            lowest_score=("total_cup_points", "min"),
            median_altitude=(
                "altitude_analysis_meters",
                "median"
            ),
            leading_method=(
                "processing_method",
                most_common_method
            )
        )
        .reset_index()
    )

    map_data["altitude_label"] = (
        map_data["median_altitude"].apply(
            format_altitude
        )
    )

    # Map and Spotlight Layout

    if map_data.empty:

        st.info(
            "No known origins match your filters."
        )

    else:

        map_col, profile_col = st.columns([2.5, 1])

        spotlight_options = ["Show All"] + sorted(
            map_data["map_country"].unique()
        )

        # Shared selection state
        if (
            "origin_spotlight" not in st.session_state
            or st.session_state["origin_spotlight"]
            not in spotlight_options
        ):
            st.session_state["origin_spotlight"] = "Show All"

        # Map selection callback
        def select_origin_from_map():

            event = st.session_state.get("coffee_world_map")

            if event and event.selection.points:

                point = event.selection.points[-1]

                country = point.get("location")

                if not country and point.get("customdata"):
                    country = point["customdata"][0]

                if country in spotlight_options:
                    st.session_state["origin_spotlight"] = country

        def reset_world_map():
            st.session_state["origin_spotlight"] = "Show All"
            st.session_state["map_reset_count"] = (
                st.session_state.get("map_reset_count", 0) + 1
            )

        with profile_col:

            st.markdown("#### Origin Spotlight")

            spotlight = st.selectbox(
                "Explore an origin",
                options=spotlight_options,
                key="origin_spotlight"
            )

            st.button(
                "↺ Reset Map",
                on_click=reset_world_map,
                use_container_width=True
            )

        # Overall or individual origin statistics
        if spotlight == "Show All":

            profile = {
                "samples": len(filtered),
                "median_score": filtered["total_cup_points"].median(),
                "average_score": filtered["total_cup_points"].mean(),
                "lowest_score": filtered["total_cup_points"].min(),
                "highest_score": filtered["total_cup_points"].max(),
                "altitude_label": format_altitude(
                    filtered["altitude_analysis_meters"].median()
                ),
                "leading_method": most_common_method(
                    filtered["processing_method"]
                )
            }

        else:

            profile = map_data[
                map_data["map_country"] == spotlight
            ].iloc[0]

        #Left Column: Interactive World Map
        with map_col:

            fig_map = px.choropleth(
                map_data,
                locations="map_country",
                locationmode="country names",
                color=selected_metric,
                custom_data=[
                    "map_country",
                    "samples",
                    "average_score",
                    "median_score",
                    "highest_score",
                    "lowest_score",
                    "altitude_label",
                    "leading_method"
                ],
                color_continuous_scale=[
                    "#DFC29E",
                    "#C58E50",
                    "#96643E",
                    "#65432E",
                    "#30221C"
                ],
                projection="natural earth"
            )

            #Custom Tooltip for Map Hover

            fig_map.update_traces(
                hovertemplate=(
                    "<b>%{customdata[0]}</b><br>"
                    "%{customdata[1]:,} assessed samples<br>"
                    "────────────────────<br><br>"
                    "<b>QUALITY ASSESSMENT</b><br>"
                    "Median score: "
                    "%{customdata[3]:.2f} / 100<br>"
                    "Average score: "
                    "%{customdata[2]:.2f} / 100<br>"
                    "Score range: "
                    "%{customdata[5]:.2f} – "
                    "%{customdata[4]:.2f}<br><br>"
                    "<b>GROWING & PROCESSING</b><br>"
                    "Median altitude: "
                    "%{customdata[6]}<br>"
                    "Common method: "
                    "%{customdata[7]}"
                    "<extra></extra>"
                )
            )

            # Highlighting selected country on the map with a green outline

            fig_map.update_traces(
                marker_line_color=[
                    "#527653"
                    if country == spotlight
                    else "#FFFFFF"
                    for country
                    in map_data["map_country"]
                ],
                marker_line_width=[
                    1.8
                    if country == spotlight
                    else 0.3
                    for country
                    in map_data["map_country"]
                ]
            )

            # Single world map.

            fig_map.update_geos(
                scope="world",
                fitbounds=False,
                projection_type="equirectangular",
                projection_scale=1,
                domain=dict(
                    x=[0, 1],
                    y=[0, 1]
                ),
                center=dict(
                    lat=10,
                    lon=0
                ),
                lonaxis_range=[-180, 180],
                lataxis_range=[-55, 75],
                showframe=False,
                showcoastlines=False,
                showcountries=True,
                countrycolor="#B9B0A4",
                countrywidth=0.4,
                showland=True,
                landcolor="#D8D3CB",
                showocean=True,
                oceancolor=CREAM,
                showlakes=True,
                lakecolor=CREAM,
                bgcolor=CREAM
            )

            # Keep zoom bounds on Plotly versions that support them.
            if hasattr(fig_map.layout.geo.projection, "minscale"):
                fig_map.update_geos(projection_minscale=1, projection_maxscale=5)

            # Representative origin coordinates
            origin_locations = {
                "Brazil": (-14, -52, 3),
                "Colombia": (4, -74, 5),
                "Mexico": (23, -102, 4),
                "Guatemala": (16, -90, 5),
                "Honduras": (15, -86, 5),
                "Costa Rica": (10, -84, 5),
                "El Salvador": (14, -89, 5),
                "Nicaragua": (13, -85, 5),
                "Panama": (9, -80, 5),
                "Peru": (-10, -75, 4),
                "Ecuador": (-2, -78, 5),
                "Haiti": (19, -72, 5),
                "United States": (39, -98, 3),
                "Puerto Rico": (18, -66, 5),
                "Ethiopia": (9, 40, 5),
                "Kenya": (0, 38, 5),
                "Uganda": (1, 32, 5),
                "Tanzania": (-6, 35, 5),
                "Rwanda": (-2, 30, 5),
                "Burundi": (-3, 30, 5),
                "Malawi": (-13, 34, 5),
                "Zambia": (-13, 28, 4),
                "Mauritius": (-20, 57, 5),
                "Ivory Coast": (7, -5, 5),
                "India": (22, 79, 3),
                "China": (35, 104, 3),
                "Taiwan": (24, 121, 5),
                "Thailand": (16, 101, 5),
                "Vietnam": (16, 108, 5),
                "Indonesia": (-3, 118, 3),
                "Philippines": (13, 122, 4),
                "Laos": (19, 103, 5),
                "Myanmar": (21, 96, 4),
                "Japan": (36, 138, 4),
                "Papua New Guinea": (-6, 144, 4),
                "Australia": (-25, 134, 3)
            }

            if spotlight == "Show All":

                fig_map.update_geos(
                    center=dict(lat=10, lon=0),
                    projection_scale=1,
                    projection_rotation=dict(lon=0, lat=0, roll=0)
                )

            elif spotlight in origin_locations:

                lat, lon, zoom = origin_locations[spotlight]

                fig_map.update_geos(
                    center=dict(lat=lat, lon=lon),
                    projection_scale=zoom
                )

                # Display the selected metric on the map
                selected_value = profile[selected_metric]

                value_label = (
                    f"{int(selected_value):,}"
                    if selected_metric == "samples"
                    else f"{selected_value:.2f}"
                )

                fig_map.add_trace(
                    go.Scattergeo(
                        lat=[lat],
                        lon=[lon],
                        mode="markers+text",
                        text=[value_label],
                        textposition="top center",
                        textfont=dict(
                            size=20,
                            color=ESPRESSO,
                            family="Arial"
                        ),
                        marker=dict(
                            size=8,
                            color="#527653",
                            line=dict(
                                color="white",
                                width=1
                            )
                        ),
                        hoverinfo="skip",
                        showlegend=False
                    )
                )

            #Map Apperance and Layout

            fig_map.update_layout(
                uirevision=(
                    f"{spotlight}-"
                    f"{st.session_state.get('map_reset_count', 9)}"
                ),
                height=560,
                margin=dict(
                    l=0,
                    r=0,
                    t=5,
                    b=65
                ),
                paper_bgcolor=CREAM,
                plot_bgcolor=CREAM,
                dragmode="pan",
                font=dict(
                    family="Arial",
                    color=ESPRESSO,
                    size=13
                ),
                coloraxis_colorbar=dict(
                    orientation="h",
                    title=dict(
                        text=map_metric,
                        side="top"
                    ),
                    x=0.5,
                    xanchor="center",
                    y=-0.03,
                    yanchor="top",
                    len=0.8,
                    thickness=12,
                    outlinewidth=0,
                    tickformat=(
                        ".0f"
                        if selected_metric == "samples"
                        else ".1f"
                    )
                ),
                hoverlabel=dict(
                    bgcolor=ESPRESSO,
                    bordercolor=CARAMEL,
                    font_color="white",
                    font_size=14,
                    font_family="Arial",
                    align="left",
                )
            )

            # Display interactive map

            st.plotly_chart(
                fig_map,
                use_container_width=True,
                theme=None,
                key="coffee_world_map",
                on_select=select_origin_from_map,
                selection_mode="points",
                config={
                    "displayModeBar": True,
                    "scrollZoom": True,
                    "displaylogo": False,
                    "responsive": True,
                    "modeBarButtonsToRemove": [
                        "toImage",
                        "select2d",
                        "lasso2d"
                    ]
                }
            )

            if map_metric == "Sample Count":

                st.caption(
                    "Darker countries contain more assessed "
                    "samples, not greater coffee production."
                )

            else:

                st.caption(
                    "Darker countries represent higher scores "
                    "among the assessed coffee samples."
                )

            st.caption(
                "Green outline: selected origin. "
                "Grey regions: no mapped observations "
                "under the current filters."
            )

        # Right Column: Compact Origin Spotlight

        with profile_col:

            st.markdown(f"### {spotlight}")

            score_difference = (
                profile["median_score"]
                - filtered["total_cup_points"].median()
            )

            # First row of metrics

            p1, p2 = st.columns(2)

            p1.metric(
                "Samples",
                f"{int(profile['samples']):,}"
            )

            p2.metric(
                "Median Score",
                f"{profile['median_score']:.2f}"
            )

            st.caption(
                f"{score_difference:+.2f} points "
                "vs. filtered dataset median."
            )

            # Second row of metrics

            p3, p4 = st.columns(2)

            p3.metric(
                "Median Altitude",
                profile["altitude_label"]
            )

            p4.metric(
                "Avg. Score",
                f"{profile['average_score']:.2f}"
            )

            st.markdown(
                f"**Common processing method**  \n"
                f"{profile['leading_method']}"
            )

            # Mini score range visualization

            st.markdown("**Recorded score range**")

            lowest = profile["lowest_score"]

            highest = profile["highest_score"]

            median = profile["median_score"]

            fig_range = go.Figure()

            # Horizontal line from minimum to maximum

            fig_range.add_trace(
                go.Scatter(
                    x=[lowest, highest],
                    y=[0, 0],
                    mode="lines+markers",
                    line=dict(
                        color=CARAMEL,
                        width=6
                    ),
                    marker=dict(
                        color=CARAMEL,
                        size=8
                    ),
                    hoverinfo="skip",
                    showlegend=False
                )
            )

            # Median score marker

            fig_range.add_trace(
                go.Scatter(
                    x=[median],
                    y=[0],
                    mode="markers",
                    marker=dict(
                        color=SAGE,
                        size=13,
                        line=dict(
                            color="#FFFFFF",
                            width=1.5
                        )
                    ),
                    hovertemplate=(
                        "Median score: %{x:.2f}"
                        "<extra></extra>"
                    ),
                    showlegend=False
                )
            )

            fig_range.update_layout(
                height=75,
                margin=dict(
                    l=5,
                    r=5,
                    t=5,
                    b=20
                ),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                xaxis=dict(
                    range=[
                        float(df["total_cup_points"].min()) - 1,
                        float(df["total_cup_points"].max()) + 1
                    ],
                    showgrid=False,
                    zeroline=False,
                    tickfont=dict(size=10),
                    fixedrange=True
                ),
                yaxis=dict(
                    visible=False,
                    range=[-1, 1],
                    fixedrange=True
                ),
                showlegend=False
            )

            st.plotly_chart(
                fig_range,
                use_container_width=True,
                key="spotlight_score_range",
                config={
                    "displayModeBar": False,
                    "scrollZoom": False
                }
            )

            st.caption(
                f"Min: {lowest:.2f} | "
                f"Median: {median:.2f} | "
                f"Max: {highest:.2f}"
            )

            if profile["samples"] < 10:

                st.caption(
                    "Small sample size — interpret "
                    "comparisons with caution."
                )

        # Dynamic Geographical Insight

        most_sampled = map_data.loc[
            map_data["samples"].idxmax()
        ]

        sample_share = (
            most_sampled["samples"]
            / len(filtered)
            * 100
        )

        st.markdown("#### What does the map tell us?")

        st.markdown(
            f"**{most_sampled['map_country']}** is the "
            f"most represented origin in the current "
            f"selection, with "
            f"**{int(most_sampled['samples']):,} samples** "
            f"({sample_share:.1f}% of the filtered dataset). "
            "Greater sample coverage does not necessarily "
            "indicate higher coffee quality."
        )

        st.caption(
            "For geographical mapping, Hawaii is grouped "
            "with the United States. The origin ranking "
            "below retains the original dataset categories."
        )

    st.divider()

    # Origin Ranking

    st.subheader("Which Origins Score Highest?")

    st.write(
        "Compare the median cup scores of coffee origins "
        "while accounting for differences in sample size."
    )

    min_samples = st.selectbox(
        "Minimum samples per origin",
        options=[1, 5, 10, 20, 30, 50],
        index=2,
        key="minimum_origin_samples"
    )

    ranking = (
        origin_data[
            origin_data["samples"] >= min_samples
        ]
        .sort_values(
            "median_score",
            ascending=False
        )
        .head(15)
        .sort_values("median_score")
    )

    if ranking.empty:

        st.info(
            "No origins meet this sample threshold. "
            "Try reducing the minimum sample count."
        )

    else:

        fig_rank = px.bar(
            ranking,
            x="median_score",
            y="country_of_origin",
            orientation="h",
            color="median_score",
            color_continuous_scale=[
                "#C58E50",
                "#795548",
                "#30221C"
            ],
            text="median_score",
            custom_data=[
                "country_of_origin",
                "samples",
                "average_score",
                "median_score"
            ],
            labels={
                "median_score": "Median Cup Score",
                "country_of_origin": "Coffee Origin"
            }
        )

        highest_displayed_score = ranking["median_score"].round(2).max()

        ranking_colors = [
            "#344E41"
            if score == highest_displayed_score
            else CARAMEL
            for score in ranking["median_score"].round(2)
        ]

        fig_rank.update_traces(
            marker=dict(
                color=ranking_colors,
                coloraxis=None,
                line=dict(width=0)
            ),
            textfont=dict(
                size=13,
                color=ESPRESSO
            )
        )

        # Ranking chart tooltip

        fig_rank.update_traces(
            texttemplate="%{text:.2f}",
            textposition="outside",
            hovertemplate=(
                "<b>%{customdata[0]}</b><br><br>"
                "Median score: %{customdata[3]:.2f}<br>"
                "Average score: %{customdata[2]:.2f}<br>"
                "Assessed samples: %{customdata[1]:,}"
                "<extra></extra>"
            )
        )

        fig_rank.update_layout(
            height=max(
                350,
                len(ranking) * 35
            ),
            coloraxis_showscale=False,
            xaxis_range=[0, 100],
            yaxis_title=None,
            margin=dict(
                l=10,
                r=40,
                t=10,
                b=10
            ),
            hoverlabel=dict(
                bgcolor=ESPRESSO,
                bordercolor=CARAMEL,
                font_color="white",
                font_size=13
            )
        )

        st.plotly_chart(
            fig_rank,
            use_container_width=True,
            key="origin_ranking_chart",
            config={
                "displayModeBar": False
            }
        )

        # Dynamic analytical insight

        highest_score = highest_displayed_score

        leaders = ranking[
            ranking["median_score"].round(2) == highest_score
        ]

        if len(leaders) == 1:

            best = leaders.iloc[0]

            st.markdown(
                f"**Key insight:** "
                f"{best['country_of_origin']} leads the "
                f"displayed origins with a median cup "
                f"score of **{best['median_score']:.2f}**, "
                f"based on {int(best['samples']):,} samples."
            )

        else:

            leader_names = " and ".join(
                leaders["country_of_origin"].tolist()
            )

            st.markdown(
                f"**Key insight:** "
                f"{leader_names} share the highest "
                f"displayed median cup score of "
                f"**{highest_score:.2f}**."
            )

    st.caption(
        "These comparisons describe the sampled coffees "
        "and should not be interpreted as definitive "
        "rankings of national coffee quality."
    )

# TAB 2: SCIENCE OF QUALITY

with tab2:

    st.header("The Science of Quality")

    st.markdown("""
    What separates an exceptional cup of coffee from
    an average one?

    Explore how growing altitude, processing techniques
    and coffee species are associated with differences
    in assessed coffee quality.
    """)

    # Prepare analytical data for altitude analysis

    quality_data = filtered.copy()

    quality_data["altitude_analysis_meters"] = pd.to_numeric(
        quality_data["altitude_analysis_meters"],
        errors="coerce"
    )

    altitude_data = quality_data[
        quality_data["altitude_analysis_meters"].between(
            1, 4000
        )
    ].dropna(
        subset=["total_cup_points"]
    ).copy()

    species_colors = {
        "Arabica": "#C58E50",
        "Robusta": "#344E41"
    }

    # Altitude analysis section

    st.subheader("Does Growing Altitude Matter?")

    st.write(
        "Explore whether coffees grown at higher elevations "
        "tend to receive higher quality scores."
    )

    if altitude_data.empty:

        st.info(
            "No valid altitude records match "
            "the current filters."
        )

    else:

        # Spearman rank correlation
        # Calculated without additional libraries

        if (
            len(altitude_data) >= 3
            and altitude_data[
                "altitude_analysis_meters"
            ].nunique() > 1
            and altitude_data[
                "total_cup_points"
            ].nunique() > 1
        ):

            correlation = (
                altitude_data["altitude_analysis_meters"]
                .rank()
                .corr(
                    altitude_data["total_cup_points"].rank()
                )
            )

        else:

            correlation = np.nan

        # Altitude metrics display

        a1, a2, a3 = st.columns(3)

        a1.metric(
            "Valid Altitude Records",
            f"{len(altitude_data):,}"
        )

        a2.metric(
            "Spearman Correlation",
            f"{correlation:+.3f}"
            if pd.notna(correlation)
            else "N/A"
        )

        a3.metric(
            "Median Growing Altitude",
            f"{altitude_data['altitude_analysis_meters'].median():,.0f} m"
        )

        # Scatter plot controls

        show_trend = st.checkbox(
            "Show linear trend",
            value=True,
            key="altitude_trend"
        )

        #PLOT Altitude Scatter Plot

        fig_altitude = px.scatter(
            altitude_data,
            x="altitude_analysis_meters",
            y="total_cup_points",
            color="species",
            color_discrete_map=species_colors,
            custom_data=[
                "country_of_origin",
                "species",
                "processing_method",
                "altitude_analysis_meters",
                "total_cup_points"
            ],
            labels={
                "altitude_analysis_meters":
                    "Growing Altitude (m)",
                "total_cup_points":
                    "Total Cup Score",
                "species":
                    "Coffee Species"
            },
            opacity=0.65
        )

        fig_altitude.update_traces(
            marker=dict(
                size=8,
                line=dict(
                    width=0.5,
                    color=ESPRESSO
                )
            ),
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "%{customdata[1]} coffee<br><br>"
                "<b>QUALITY & GROWING CONDITIONS</b><br>"
                "Cup score: "
                "%{customdata[4]:.2f} / 100<br>"
                "Altitude: "
                "%{customdata[3]:,.0f} m<br>"
                "Processing: "
                "%{customdata[2]}"
                "<extra></extra>"
            )
        )

        # Optional Linear Trend Line

        if (
            show_trend
            and len(altitude_data) >= 3
            and altitude_data[
                "altitude_analysis_meters"
            ].nunique() > 1
        ):

            x = altitude_data[
                "altitude_analysis_meters"
            ].to_numpy()

            y = altitude_data[
                "total_cup_points"
            ].to_numpy()

            slope, intercept = np.polyfit(
                x, y, 1
            )

            x_line = np.linspace(
                x.min(),
                x.max(),
                100
            )

            y_line = slope * x_line + intercept

            fig_altitude.add_trace(
                go.Scatter(
                    x=x_line,
                    y=y_line,
                    mode="lines",
                    name="Linear Trend",
                    line=dict(
                        color="#A65D57",
                        width=2.5,
                        dash="dash"
                    ),
                    hoverinfo="skip"
                )
            )

        fig_altitude.update_layout(
            height=480,
            margin=dict(
                l=10,
                r=10,
                t=20,
                b=10
            ),
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="left",
                x=0
            ),
            legend_title_text="",
            hoverlabel=dict(
                bgcolor=CREAM,
                bordercolor=CARAMEL,
                font_color=ESPRESSO,
                font_size=14,
                align="left"
            )
        )

        st.plotly_chart(
            fig_altitude,
            use_container_width=True,
            key="altitude_scatter",
            config={
                "displaylogo": False,
                "scrollZoom": False
            }
        )

        # Dynamic correlation insight

        if pd.notna(correlation):

            absolute_corr = abs(correlation)

            if absolute_corr < 0.1:
                strength = "negligible"

            elif absolute_corr < 0.3:
                strength = "weak"

            elif absolute_corr < 0.5:
                strength = "moderate"

            else:
                strength = "strong"

            direction = (
                "positive"
                if correlation > 0
                else "negative"
            )

            relationship = (
                "negligible"
                if strength == "negligible"
                else f"{strength} {direction}"
            )

            st.markdown(
                f"**Key insight:** The current selection "
                f"shows a {relationship} association "
                f"between growing altitude and cup score "
                f"(Spearman correlation = "
                f"{correlation:+.3f})."
            )

        else:

            st.caption(
                "There are insufficient varied observations "
                "to calculate a meaningful correlation."
            )

        excluded_records = (
            len(quality_data) - len(altitude_data)
        )

        st.caption(
            f"{excluded_records:,} records were excluded "
            "from this altitude analysis because their "
            "altitude or score was missing or their "
            "altitude was outside 1–4,000 metres."
        )

        st.caption(
            "Correlation does not establish causation. "
            "Country, species, climate and processing "
            "methods may influence this relationship. "
            "Filtering by cup score may also change "
            "the observed association."
        )

    st.divider()

    # Processing and species comparison section

    method_col, species_col = st.columns(2)

    # Processing method box plot

    with method_col:

        st.subheader("Processing & Quality")

        st.write(
            "Compare the median, spread and variability "
            "of scores across processing methods."
        )

        method_data = quality_data[
            quality_data["processing_method"].notna()
            & (
                quality_data["processing_method"]
                != "Unknown"
            )
        ].copy()

        minimum_method_samples = st.selectbox(
            "Minimum samples per method",
            options=[1, 5, 10, 20, 30, 50],
            index=2,
            key="minimum_method_samples"
        )

        method_counts = (
            method_data["processing_method"]
            .value_counts()
        )

        valid_methods = method_counts[
            method_counts >= minimum_method_samples
        ].index

        method_data = method_data[
            method_data["processing_method"].isin(
                valid_methods
            )
        ].copy()

        if method_data.empty:

            st.info(
                "No processing methods meet this threshold. "
                "Try reducing the minimum sample count."
            )

        else:

            method_summary = (
                method_data.groupby("processing_method")
                .agg(
                    samples=("total_cup_points", "count"),
                    median_score=("total_cup_points", "median"),
                    average_score=("total_cup_points", "mean")
                )
                .reset_index()
                .sort_values(
                    "median_score",
                    ascending=False
                )
            )

            method_order = (
                method_summary["processing_method"].tolist()
            )

            fig_method = go.Figure()

            for method in method_order:

                subset = method_data[
                    method_data["processing_method"] == method
                ]

                label = (
                    f"{method} "
                    f"(n={len(subset):,})"
                )

                fig_method.add_trace(
                    go.Box(
                        hoveron="points",
                        hovertemplate=(
                        f"<b>{method}</b><br>"
                        f"Assessed samples: {len(subset):,}<br>"
                        "Cup score: %{x:.2f}"
                        "<extra></extra>"
                        ),
                        x=subset["total_cup_points"],
                        name=label,
                        orientation="h",
                        marker_color=CARAMEL,
                        line_color="#96643E",
                        fillcolor="rgba(197,142,80,0.35)",
                        boxpoints="outliers",
                        jitter=0.25,
                        pointpos=0,
                        marker=dict(
                            size=5,
                            opacity=0.7
                        ),
                        showlegend=False
                    )
                )

            fig_method.update_layout(
                hovermode = "closest",
                height=440,
                margin=dict(
                    l=10,
                    r=10,
                    t=15,
                    b=10
                ),
                xaxis_title="Total Cup Score",
                yaxis_title=None,
                yaxis=dict(
                    autorange="reversed",
                    automargin=True
                ),
                hoverlabel=dict(
                    bgcolor=CREAM,
                    bordercolor=CARAMEL,
                    font_color=ESPRESSO,
                    font_size=13
                )
            )

            st.plotly_chart(
                fig_method,
                use_container_width=True,
                key="processing_boxplot",
                config={
                    "displayModeBar": False
                }
            )

            with st.expander("View processing method statistics"):

                method_statistics = (
                    method_data.groupby("processing_method")
                    ["total_cup_points"]
                    .agg(
                        Samples="count",
                        Minimum="min",
                        Q1=lambda x: x.quantile(0.25),
                        Median="median",
                        Q3=lambda x: x.quantile(0.75),
                        Maximum="max"
                    )
                    .reset_index()
                )

                st.dataframe(
                    method_statistics.round(2),
                    hide_index=True,
                    use_container_width=True
                )

            best_method = method_summary.iloc[0]

            st.markdown(
                f"**Key insight:** "
                f"{best_method['processing_method']} "
                f"has the highest observed median score "
                f"of {best_method['median_score']:.2f} "
                f"among the displayed methods, based on "
                f"{int(best_method['samples']):,} samples."
            )

            st.caption(
                "The box represents the middle 50% of "
                "scores. The line inside represents the "
                "median. Points beyond the whiskers "
                "represent potential outliers."
            )

            st.caption(
                "These observational comparisons do not "
                "establish that a processing method "
                "causes higher quality."
            )

    # Species distribution histogram

    with species_col:

        st.subheader("Arabica vs. Robusta")

        st.write(
            "Explore differences in the distribution "
            "of coffee quality between species."
        )

        species_data = quality_data[
            quality_data["species"].isin(
                ["Arabica", "Robusta"]
            )
        ].copy()

        histogram_mode = st.radio(
            "Distribution display",
            options=[
                "Percentage",
                "Sample Count"
            ],
            horizontal=True,
            key="species_histogram_mode"
        )

        if species_data.empty:

            st.info(
                "No coffee species match the current filters."
            )

        else:

            fig_species = go.Figure()

            for coffee_species in ["Arabica", "Robusta"]:

                subset = species_data[
                    species_data["species"] == coffee_species
                ]

                if subset.empty:

                    continue

                fig_species.add_trace(
                    go.Histogram(
                        hovertemplate=(
                            f"<b>{coffee_species}</b><br>"
                            "Cup score interval: %{x}<br>"
                            + (
                                "Share of species: %{y:.2f}%"
                                if histogram_mode == "Percentage"
                                else "Sample count: %{y:,.0f}"
                            )
                            + "<extra></extra>"
                        ),
                        x=subset["total_cup_points"],
                        name=(
                            f"{coffee_species} "
                            f"(n={len(subset):,})"
                        ),
                        histnorm=(
                            "percent"
                            if histogram_mode == "Percentage"
                            else ""
                        ),
                        xbins=dict(
                            start=float(
                                np.floor(
                                    df["total_cup_points"].min()
                                )
                            ),
                            end=float(
                                np.ceil(
                                    df["total_cup_points"].max()
                                )
                            ) + 1,
                            size=1
                        ),
                        marker=dict(
                            color=species_colors[coffee_species],
                            line=dict(
                                color="#FFFFFF",
                                width=0.3
                            )
                        ),
                        opacity=0.65
                    )
                )

            fig_species.update_layout(
                height=440,
                barmode="overlay",
                bargap=0.04,
                margin=dict(
                    l=10,
                    r=10,
                    t=15,
                    b=10
                ),
                xaxis_title="Total Cup Score",
                yaxis_title=(
                    "Percentage Within Species (%)"
                    if histogram_mode == "Percentage"
                    else "Number of Samples"
                ),
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="left",
                    x=0
                ),
                hoverlabel=dict(
                    bgcolor=CREAM,
                    bordercolor=CARAMEL,
                    font_color=ESPRESSO,
                    font_size=13
                )
            )

            st.plotly_chart(
                fig_species,
                use_container_width=True,
                key="species_histogram",
                config={
                    "displayModeBar": False
                }
            )

            species_summary = (
                species_data.groupby("species")
                .agg(
                    samples=("total_cup_points", "count"),
                    median_score=("total_cup_points", "median")
                )
            )

            if (
                "Arabica" in species_summary.index
                and "Robusta" in species_summary.index
            ):

                arabica = species_summary.loc["Arabica"]

                robusta = species_summary.loc["Robusta"]

                difference = (
                    arabica["median_score"]
                    - robusta["median_score"]
                )

                st.markdown(
                    f"**Key insight:** Arabica's median "
                    f"score is {arabica['median_score']:.2f}, "
                    f"compared with "
                    f"{robusta['median_score']:.2f} "
                    f"for Robusta. The Arabica-minus-Robusta "
                    f"difference is {difference:+.2f} points."
                )

                st.caption(
                    f"Sample coverage: "
                    f"{int(arabica['samples']):,} Arabica "
                    f"and {int(robusta['samples']):,} "
                    "Robusta samples."
                )

            else:

                st.caption(
                    "Select both coffee species to enable "
                    "a direct comparison."
                )

            st.caption(
                "Percentage mode normalizes the frequency "
                "within each species, making distributions "
                "easier to compare despite unequal sample sizes."
            )

            st.caption(
                "Arabica and Robusta may be assessed using "
                "different grading criteria. Interpret "
                "direct score comparisons cautiously."
            )

    st.divider()

    # Science of Quality Takeaway

    st.subheader("Understanding Coffee Quality")

    st.markdown("""
    Coffee quality cannot be explained by a single
    growing condition or production technique.

    Altitude, species, origin and processing methods
    may all be associated with the characteristics
    of the final cup.

    These historical assessments reveal patterns within
    the sampled coffees, rather than universal rules
    for producing higher-quality coffee.
    """)

# TAB 3: SENSORY EXPLORER

with tab3:

    st.header("Sensory Explorer")

    st.markdown("""
    Every coffee has a sensory identity.

    Explore the characteristics that shape the tasting
    experience, compare sensory profiles across origins,
    and discover how higher-scoring coffees differ
    from other assessed samples.
    """)

    # Prepare sensory data for analysis

    sensory_labels = {
        "aroma": "Aroma",
        "flavor": "Flavor",
        "aftertaste": "Aftertaste",
        "acidity": "Acidity",
        "body": "Body",
        "balance": "Balance"
    }

    sensory_columns = [
        column
        for column in sensory_labels
        if column in filtered.columns
    ]

    sensory_data = filtered.copy()

    for column in sensory_columns:

        sensory_data[column] = pd.to_numeric(
            sensory_data[column],
            errors="coerce"
        )

        sensory_data[column] = sensory_data[column].where(
            sensory_data[column].between(0, 10)
        )

    sensory_data = sensory_data.dropna(
        subset=sensory_columns,
        how="any"
    )

    sensory_names = [
        sensory_labels[column]
        for column in sensory_columns
    ]

    if len(sensory_columns) < 3:

        st.warning(
            "Insufficient sensory attributes are "
            "available in the dataset."
        )

    elif sensory_data.empty:

        st.info(
            "No complete sensory records match "
            "the current filters."
        )

    else:

        # Sensory overview metrics

        sensory_means = sensory_data[
            sensory_columns
        ].mean()

        strongest_attribute = sensory_means.idxmax()

        s1, s2, s3 = st.columns(3)

        s1.metric(
            "Complete Sensory Records",
            f"{len(sensory_data):,}"
        )

        s2.metric(
            "Highest-Rated Attribute",
            sensory_labels[strongest_attribute],
            help=(
                "The sensory attribute with the highest "
                "average score in the current selection."
            )
        )

        s3.metric(
            "Average Sensory Rating",
            f"{sensory_means.mean():.2f} / 10"
        )

        st.divider()

        # Sensory Fingerprint

        st.subheader("The Sensory Fingerprint")

        st.write(
            "Compare the average tasting characteristics "
            "of two coffee origins."
        )

        known_sensory = sensory_data[
            sensory_data["country_of_origin"].notna()
            & (
                sensory_data["country_of_origin"]
                != "Unknown"
            )
        ].copy()

        sensory_counts = (
            known_sensory["country_of_origin"]
            .value_counts()
        )

        radar_minimum = st.selectbox(
            "Minimum samples per origin",
            options=[1, 5, 10, 20, 30, 50],
            index=2,
            key="sensory_minimum_samples"
        )

        available_origins = sorted(
            sensory_counts[
                sensory_counts >= radar_minimum
            ].index.tolist()
        )

        if len(available_origins) < 2:

            st.info(
                "At least two eligible origins are needed "
                "for a sensory comparison. Reduce the "
                "minimum sample count or clear a filter."
            )

        else:

            # Origin Selection

            compare_col1, compare_col2 = st.columns(2)

            with compare_col1:

                origin_a = st.selectbox(
                    "First coffee origin",
                    options=available_origins,
                    index=(
                        available_origins.index("Ethiopia")
                        if "Ethiopia" in available_origins
                        else 0
                    ),
                    key="sensory_origin_a"
                )

            comparison_options = [
                origin
                for origin in available_origins
                if origin != origin_a
            ]

            with compare_col2:

                origin_b = st.selectbox(
                    "Second coffee origin",
                    options=comparison_options,
                    index=(
                        comparison_options.index("Brazil")
                        if "Brazil" in comparison_options
                        else 0
                    ),
                    key="sensory_origin_b"
                )

            data_a = known_sensory[
                known_sensory["country_of_origin"] == origin_a
            ]

            data_b = known_sensory[
                known_sensory["country_of_origin"] == origin_b
            ]

            profile_a = data_a[sensory_columns].mean()

            profile_b = data_b[sensory_columns].mean()

            # Radar chart and comparison panel

            radar_col, comparison_col = st.columns([1.5, 1])

            with radar_col:

                radar_fig = go.Figure()

                closed_labels = (
                    sensory_names + [sensory_names[0]]
                )

                radar_fig.add_trace(
                    go.Scatterpolar(
                        r=(
                            profile_a.tolist()
                            + [profile_a.iloc[0]]
                        ),
                        theta=closed_labels,
                        name=(
                            f"{origin_a} "
                            f"(n={len(data_a):,})"
                        ),
                        fill="toself",
                        fillcolor="rgba(197,142,80,0.20)",
                        line=dict(
                            color=CARAMEL,
                            width=3
                        ),
                        marker=dict(
                            size=7,
                            color=CARAMEL
                        ),
                        hovertemplate=(
                            f"<b>{origin_a}</b><br><br>"
                            "%{theta}: %{r:.2f} / 10"
                            "<extra></extra>"
                        )
                    )
                )

                radar_fig.add_trace(
                    go.Scatterpolar(
                        r=(
                            profile_b.tolist()
                            + [profile_b.iloc[0]]
                        ),
                        theta=closed_labels,
                        name=(
                            f"{origin_b} "
                            f"(n={len(data_b):,})"
                        ),

                        mode = "lines+markers",
                        fill = "toself",
                        fillcolor = "rgba(52,78,65,0.08)",
                        line=dict(
                            color="#344E41",
                            width=3,
                            dash="dash"
                        ),
                        marker=dict(
                            size=8,
                            color="#344E41",
                            symbol="diamond",
                        ),
                        hovertemplate=(
                            f"<b>{origin_b}</b><br><br>"
                            "%{theta}: %{r:.2f} / 10"
                            "<extra></extra>"
                        )
                    )
                )

                radar_fig.update_layout(
                    height=460,
                    polar=dict(
                        bgcolor="rgba(0,0,0,0)",
                        radialaxis=dict(
                            visible=True,
                            range=[0, 10],
                            tickvals=[2, 4, 6, 8, 10],
                            gridcolor="rgba(150,130,110,0.25)",
                            tickfont=dict(size=12),
                        ),
                        angularaxis=dict(
                            rotation=90,
                            direction="clockwise",
                            gridcolor="rgba(150,130,110,0.25)",
                            tickfont=dict(size=13)
                        )
                    ),
                    legend=dict(
                        orientation="h",
                        x=0.5,
                        xanchor="center",
                        y=-0.12
                    ),
                    margin=dict(
                        l=65,
                        r=65,
                        t=35,
                        b=65
                    ),
                    hoverlabel=dict(
                        bgcolor=CREAM,
                        bordercolor=CARAMEL,
                        font_color=ESPRESSO,
                        font_size=14
                    )
                )

                st.plotly_chart(
                    radar_fig,
                    use_container_width=True,
                    key="sensory_radar",
                    config={
                        "displayModeBar": False
                    }
                )

            # Detailed comparison panel

            with comparison_col:

                st.markdown("#### Profile Comparison")

                ca, cb = st.columns(2)

                ca.metric(
                    origin_a,
                    f"{data_a['total_cup_points'].median():.2f}"
                )

                cb.metric(
                    origin_b,
                    f"{data_b['total_cup_points'].median():.2f}"
                )

                st.caption("Median total cup scores")

                comparison = pd.DataFrame({
                    "Attribute": sensory_names,
                    origin_a: profile_a.values,
                    origin_b: profile_b.values,
                    "Difference": (
                        profile_a.values
                        - profile_b.values
                    )
                })

                st.dataframe(
                    comparison.style.format({
                        origin_a: "{:.2f}",
                        origin_b: "{:.2f}",
                        "Difference": "{:+.2f}"
                    }),
                    hide_index=True,
                    use_container_width=True
                )

                differences = profile_a - profile_b

                greatest_difference = (
                    differences.abs().idxmax()
                )

                gap = differences[greatest_difference]

                if abs(gap) < 0.005:

                    st.markdown(
                        "**Key insight:** The displayed "
                        "average sensory profiles are "
                        "nearly identical."
                    )

                else:

                    leading_origin = (
                        origin_a if gap > 0 else origin_b
                    )

                    st.markdown(
                        f"**Key insight:** The largest "
                        f"sensory difference is in "
                        f"**{sensory_labels[greatest_difference]}**, "
                        f"where {leading_origin} scores "
                        f"{abs(gap):.2f} points higher "
                        "on average."
                    )

                st.caption(
                    "Differences are calculated as the "
                    "first origin minus the second origin."
                )

            st.caption(
                "Sensory ratings describe assessed quality "
                "rather than specific tasting notes such "
                "as chocolate, citrus or berries."
            )

        st.divider()

        # Sensory Correlation Heatmap

        st.subheader("How Do Sensory Attributes Relate?")

        st.write(
            "Explore which tasting characteristics "
            "tend to receive similar scores."
        )

        correlation_method = st.radio(
            "Correlation method",
            options=["Spearman", "Pearson"],
            horizontal=True,
            key="sensory_correlation_method"
        )

        varying_columns = [
            column
            for column in sensory_columns
            if sensory_data[column].nunique() > 1
        ]

        if (
            len(sensory_data) < 3
            or len(varying_columns) < 2
        ):

            st.info(
                "Insufficient varied sensory observations "
                "to calculate correlations."
            )

        else:

            # Calculate the selected correlation method without requiring additional libraries.

            correlation_input = sensory_data[
                varying_columns
            ]

            if correlation_method == "Spearman":

                correlation_matrix = (
                    correlation_input.rank().corr()
                )

            else:

                correlation_matrix = (
                    correlation_input.corr()
                )

            correlation_matrix = (
                correlation_matrix.rename(
                    index=sensory_labels,
                    columns=sensory_labels
                )
            )

            heat_col, insight_col = st.columns([1.5, 1])

            with heat_col:

                fig_heat = go.Figure(
                    data=go.Heatmap(
                        z=correlation_matrix.values,
                        x=correlation_matrix.columns,
                        y=correlation_matrix.index,
                        zmin=-1,
                        zmax=1,
                        zmid=0,
                        colorscale=[
                            [0.00, "#809DB0"],
                            [0.25, "#C5D5DF"],
                            [0.50, "#FAF7F2"],
                            [0.75, "#B8C7AE"],
                            [1.00, "#829477"]
                        ],
                        text=correlation_matrix.round(2).values,
                        texttemplate="%{text:.2f}",
                        textfont=dict(
                            size=15,
                            color=ESPRESSO
                        ),
                        xgap=3,
                        ygap=3,
                        colorbar=dict(
                            title=dict(
                                text="Correlation"
                            ),
                            tickvals=[
                                -1, -0.5, 0, 0.5, 1
                            ],
                            thickness=14
                        ),
                        hovertemplate=(
                            "<b>%{x} & %{y}</b><br><br>"
                            f"{correlation_method} correlation: "
                            "%{z:.3f}"
                            "<extra></extra>"
                        )
                    )
                )

                fig_heat.update_layout(
                    height=440,
                    margin=dict(
                        l=15,
                        r=15,
                        t=20,
                        b=20
                    ),
                    xaxis=dict(
                        side="bottom",
                        tickangle=0
                    ),
                    yaxis=dict(
                        autorange="reversed"
                    ),
                    hoverlabel=dict(
                        bgcolor=CREAM,
                        bordercolor=CARAMEL,
                        font_color=ESPRESSO,
                        font_size=14
                    )
                )

                st.plotly_chart(
                    fig_heat,
                    use_container_width=True,
                    key="sensory_heatmap",
                    config={
                        "displayModeBar": False
                    }
                )

            # Correlation insights and strongest pair identification

            with insight_col:

                st.markdown("#### Reading the Relationships")

                upper_mask = np.triu(
                    np.ones(
                        correlation_matrix.shape,
                        dtype=bool
                    ),
                    k=1
                )

                correlation_pairs = (
                    correlation_matrix
                    .where(upper_mask)
                    .stack()
                )

                if not correlation_pairs.empty:

                    strongest_pair = (
                        correlation_pairs.abs().idxmax()
                    )

                    strongest_value = (
                        correlation_pairs.loc[
                            strongest_pair
                        ]
                    )

                    st.metric(
                        "Strongest Association",
                        f"{strongest_value:+.3f}"
                    )

                    st.markdown(
                        f"### {strongest_pair[0]} "
                        f"& {strongest_pair[1]}"
                    )

                    st.write(
                        "These attributes have the strongest "
                        "absolute correlation among the "
                        "displayed sensory characteristics."
                    )

                st.markdown("**Understanding the scale**")

                st.markdown("""
                - **+1:** Perfect positive association
                - **0:** No association of the measured type
                - **−1:** Perfect negative association
                """)

                st.caption(
                    "Pearson measures linear association. "
                    "Spearman measures rank-based "
                    "monotonic association."
                )

                st.caption(
                    "The diagonal represents each attribute's "
                    "correlation with itself. It is excluded "
                    "from the strongest-pair calculation."
                )

            st.caption(
                "Correlated sensory scores may reflect "
                "related tasting characteristics or shared "
                "assessment practices. Correlation alone "
                "does not establish causation."
            )

        st.divider()

        # Higher Scoring Coffee Comparison

        st.subheader("What Defines an Exceptional Cup?")

        st.write(
            "Compare the sensory characteristics of "
            "higher-scoring coffees with other samples."
        )

        quality_threshold = st.slider(
            "Higher-scoring coffee threshold",
            min_value=75.0,
            max_value=90.0,
            value=85.0,
            step=0.5,
            key="sensory_quality_threshold"
        )

        higher_quality = sensory_data[
            sensory_data["total_cup_points"]
            >= quality_threshold
        ]

        other_quality = sensory_data[
            sensory_data["total_cup_points"]
            < quality_threshold
        ]

        q1, q2, q3 = st.columns(3)

        q1.metric(
            "Higher-Scoring Samples",
            f"{len(higher_quality):,}"
        )

        q2.metric(
            "Other Samples",
            f"{len(other_quality):,}"
        )

        q3.metric(
            "Higher-Scoring Share",
            f"{len(higher_quality) / len(sensory_data) * 100:.1f}%"
        )

        if higher_quality.empty or other_quality.empty:

            st.info(
                "Both score groups need observations. "
                "Adjust the threshold or sidebar filters."
            )

        else:

            higher_profile = higher_quality[
                sensory_columns
            ].mean()

            other_profile = other_quality[
                sensory_columns
            ].mean()

            quality_comparison = pd.DataFrame({
                "Attribute": sensory_names,
                "Higher-scoring": higher_profile.values,
                "Other samples": other_profile.values,
                "Difference": (
                    higher_profile.values
                    - other_profile.values
                )
            })

            quality_comparison = (
                quality_comparison.sort_values(
                    "Difference",
                    ascending=True
                )
            )

            fig_exceptional = go.Figure()

            fig_exceptional.add_trace(
                go.Bar(
                    x=quality_comparison[
                        "Higher-scoring"
                    ],
                    y=quality_comparison[
                        "Attribute"
                    ],
                    orientation="h",
                    name=(
                        f"Score ≥ {quality_threshold:.1f}"
                    ),
                    marker_color=SAGE,
                    text=quality_comparison[
                        "Higher-scoring"
                    ],
                    texttemplate="%{text:.2f}",
                    textposition="outside",
                    hovertemplate=(
                        "<b>%{y}</b><br><br>"
                        "Higher-scoring coffees<br>"
                        "Mean rating: %{x:.2f} / 10"
                        "<extra></extra>"
                    )
                )
            )

            fig_exceptional.add_trace(
                go.Bar(
                    x=quality_comparison[
                        "Other samples"
                    ],
                    y=quality_comparison[
                        "Attribute"
                    ],
                    orientation="h",
                    name=(
                        f"Score < {quality_threshold:.1f}"
                    ),
                    marker_color=CARAMEL,
                    text=quality_comparison[
                        "Other samples"
                    ],
                    texttemplate="%{text:.2f}",
                    textposition="outside",
                    hovertemplate=(
                        "<b>%{y}</b><br><br>"
                        "Other assessed coffees<br>"
                        "Mean rating: %{x:.2f} / 10"
                        "<extra></extra>"
                    )
                )
            )

            fig_exceptional.update_layout(
                height=450,
                barmode="group",
                bargap=0.25,
                bargroupgap=0.08,
                xaxis=dict(
                    range=[0, 10.7],
                    title="Average Sensory Rating (out of 10)"
                ),
                yaxis_title=None,
                legend=dict(
                    orientation="h",
                    x=0,
                    y=1.08
                ),
                margin=dict(
                    l=10,
                    r=40,
                    t=35,
                    b=15
                ),
                hoverlabel=dict(
                    bgcolor=CREAM,
                    bordercolor=CARAMEL,
                    font_color=ESPRESSO,
                    font_size=14
                )
            )

            st.plotly_chart(
                fig_exceptional,
                use_container_width=True,
                key="exceptional_cup_chart",
                config={
                    "displayModeBar": False
                }
            )

            biggest_gap = quality_comparison.iloc[-1]

            st.markdown(
                f"**Key insight:** "
                f"{biggest_gap['Attribute']} shows the "
                "largest higher-scoring-minus-other "
                "difference in average sensory rating: "
                f"**{biggest_gap['Difference']:+.2f} points**."
            )

            if (
                len(higher_quality) < 10
                or len(other_quality) < 10
            ):

                st.warning(
                    "One score group contains fewer than "
                    "10 samples. Interpret this comparison "
                    "with caution."
                )

            st.caption(
                "Sensory attributes contribute to total cup "
                "scores. These differences describe the "
                "composition of higher scores, rather than "
                "independent predictors of coffee quality."
            )

        st.divider()

        # SENSORY TAKEAWAY

        st.subheader("Beyond the Cup Score")

        st.markdown("""

        A single quality score cannot fully describe
        the sensory characteristics of a coffee.

        Coffees with similar overall ratings can have
        different sensory profiles, while coffees from
        different origins may share similar characteristics.

        Exploring individual attributes provides a more
        nuanced understanding of coffee quality than
        relying on a single numerical rating alone.

        """)

# ==========================================================
# FINAL ANALYTICAL TAKEAWAY
# ==========================================================

st.divider()

st.header("The Story Behind an Exceptional Cup")

st.caption(
    "Key findings from the full historical dataset, "
    "independent of the current sidebar filters."
)

st.write(
    "Coffee quality is multidimensional. Across the "
    "historical Coffee Quality Institute assessments, "
    "three important patterns emerge."
)

story1, story2, story3 = st.columns(3)

with story1:

    st.markdown("#### 🌍 Geography")

    st.write(
        "Coffee quality varies across geographical "
        "origins, but sample coverage differs considerably. "
        "Country rankings should be interpreted alongside "
        "the number of assessed samples."
    )

with story2:

    st.markdown("#### 🔬 Growing Conditions")

    st.write(
        "Growing altitude shows a weak positive association "
        "with coffee quality. Processing methods and coffee "
        "species also exhibit overlapping quality "
        "distributions."
    )

with story3:

    st.markdown("#### ☕ Sensory Characteristics")

    st.write(
        "Flavor and aftertaste demonstrate a strong positive "
        "association. Individual sensory ratings provide "
        "additional context beyond the overall cup score."
    )

st.markdown("""
<div style="
    background-color: #E4EBE0;
    border-left: 5px solid #344E41;
    border-radius: 10px;
    padding: 22px 26px;
    margin-top: 15px;
    margin-bottom: 20px;
    color: #30221C;
">
    <div style="
        color: #344E41;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-bottom: 10px;
    ">
        THE CENTRAL TAKEAWAY
    </div>
    <div style="
        font-size: 17px;
        font-weight: 600;
        line-height: 1.7;
    ">
        Exceptional coffee cannot be explained by a single
        characteristic. Geography, growing conditions,
        processing techniques and sensory attributes
        provide complementary perspectives on assessed
        coffee quality.
    </div>
</div>
""", unsafe_allow_html=True)

with st.expander("Data Limitations and Methodology"):

    st.markdown("""
    **Dataset representation**

    - The dataset contains historical coffee quality
      assessments, not current global coffee production
      statistics.
    - Sample sizes vary considerably across origins,
      processing methods and species.

    **Data preparation**

    - Missing or implausible altitude observations are
      excluded from altitude-specific analysis.
    - Geographical names are standardized for mapping,
      while original origin categories are retained
      for ranking comparisons.

    **Analytical limitations**

    - Arabica and Robusta may be assessed using different
      grading criteria.
    - Sensory attributes contribute to total cup scores
      and are not independent predictors of those scores.
    - Observed associations do not establish causation.
    - Interactive filters may change the displayed results.
      The closing findings summarize the full dataset.
    """)


# DATASET ATTRIBUTION

st.divider()

st.caption(
    "Data source: Coffee Quality Institute (CQI), "
    "distributed through TidyTuesday, July 2020. "
    "Historical coffee quality assessments."
)

st.sidebar.markdown("""
<style>
.beanatlas-credit {
    margin-top: max(25px, calc(100vh - 680px));
    padding-top: 16px;
    border-top: 1px solid rgba(255,255,255,0.18);
    font-size: 11px;
    line-height: 1.8;
    color: #B9CBBF;
}
</style>
<div class="beanatlas-credit">
<div style="font-size: 9px; letter-spacing: 2px;">CREATED BY</div>
<div style="font-size: 13px; font-weight: 600; color: #E4EBE0;">Snehdeep Kaur</div>
<div>MS Data Analytics Engineering</div>
<div>Northeastern University · Vancouver</div>
<div>IE 6600 · Fall 2026</div>
</div>
""", unsafe_allow_html=True)
