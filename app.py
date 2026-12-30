
import streamlit as st
import folium
import pandas as pd
import requests

from styles import apply_styles
from analytics import show_analytics
from road_routing import show_road_routing
from geofence import show_geofence_events
from simulation import show_simulation
from streamlit_folium import st_folium
from geopy.distance import geodesic
from database import init_db, save_location, get_locations

# APPLICATION CONFIGURATION

st.set_page_config(
    page_title="GeoTrack Pro",
    page_icon="🌍",
    layout="wide"
)
apply_styles()
init_db()

# SIDEBAR

st.sidebar.title("🌍 GeoTrack Pro")
st.sidebar.caption("Intelligent Location Tracking System")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Location Tracker",
        "Location History",
        "Route Tracking",
        "Road Route Tracking",
        "Vehicle Simulation",
        "Geofencing",
        "Analytics",
        "About"
    ]
)

st.sidebar.divider()
st.sidebar.success("Database Connected")
st.sidebar.caption("Version 0.2 | Pynexia Training")


# LOCATION DETECTION

def detect_location():
    response = requests.get(
        "https://ipwho.is/",
        timeout=10
    )

    response.raise_for_status()
    data = response.json()

    if data.get("error"):
        raise ValueError("Location API unavailable")

    return {
        "latitude": float(data["latitude"]),
        "longitude": float(data["longitude"]),
        "city": data.get("city", "Unknown"),
        "country": data.get("country", "Unknown"),
        "source": "IP Geolocation"
    }


# MAP HELPER

def create_map(latitude, longitude, zoom=12):
    return folium.Map(
        location=[latitude, longitude],
        zoom_start=zoom,
        tiles="OpenStreetMap"
    )


# DASHBOARD

if page == "Dashboard":

    st.title("🌍 GeoTrack Pro Dashboard")
    st.caption("Location monitoring and geographical analytics")

    records = get_locations()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Locations", len(records))

    col2.metric(
        "Unique Cities",
        len(set(r["city"] for r in records))
    )

    col3.metric(
        "Latest City",
        records[0]["city"] if records else "N/A"
    )

    col4.metric("System Status", "Online")

    st.divider()
    st.subheader("Location Overview")

    if records:
        m = create_map(
            records[0]["latitude"],
            records[0]["longitude"],
            10
        )

        for record in records:
            folium.Marker(
                [
                    record["latitude"],
                    record["longitude"]
                ],
                tooltip=record["city"],
                popup=record["timestamp"]
            ).add_to(m)
        if len(records) > 1:
            m.fit_bounds([
                [r["latitude"], r["longitude"]]
                for r in records
            ], max_zoom=12)

    else:
        m = create_map(21.1702, 72.8311)

    st_folium(
        m,
        use_container_width=True,
        height=500,
        returned_objects=[]
    )

    st.subheader("Recent Activity")

    if records:
        st.dataframe(
            pd.DataFrame(records[:5]),
            width="stretch",
            hide_index=True
        )
    else:
        st.info("No location records available.")


# LOCATION TRACKER

elif page == "Location Tracker":

    st.title("📍 Location Tracker")

    st.info(
        "IP location is approximate. "
        "You can also enter coordinates manually."
    )

    if st.button("Detect My IP Location", type="primary"):

        try:
            with st.spinner("Detecting location..."):
                st.session_state.location = detect_location()

            st.success("Location detected successfully!")

        except Exception as error:
            st.error(f"Detection failed: {error}")

    st.divider()
    st.subheader("Manual Location Entry")

    col1, col2 = st.columns(2)

    latitude = col1.number_input(
        "Latitude",
        min_value=-90.0,
        max_value=90.0,
        value=21.1702,
        format="%.6f"
    )

    longitude = col2.number_input(
        "Longitude",
        min_value=-180.0,
        max_value=180.0,
        value=72.8311,
        format="%.6f"
    )

    city = col1.text_input("City", "Surat")
    country = col2.text_input("Country", "India")

    if st.button("Preview Manual Location"):

        st.session_state.location = {
            "latitude": latitude,
            "longitude": longitude,
            "city": city,
            "country": country,
            "source": "Manual Entry"
        }

    if "location" in st.session_state:

        location = st.session_state.location

        st.divider()
        st.subheader("Location Details")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Latitude", location["latitude"])
        c2.metric("Longitude", location["longitude"])
        c3.metric("City", location["city"])
        c4.metric("Country", location["country"])

        st.caption(f"Source: {location['source']}")

        if st.button("Save Location", type="primary"):
            save_location(**location)
            st.success("Location saved to database!")

        m = create_map(
            location["latitude"],
            location["longitude"],
            14
        )

        folium.Marker(
            [
                location["latitude"],
                location["longitude"]
            ],
            tooltip=location["city"],
            popup=location["source"],
            icon=folium.Icon(
                color="blue",
                icon="info-sign"
            )
        ).add_to(m)

        st_folium(
            m,
            use_container_width=True,
            height=500,
            returned_objects=[]
        )


# LOCATION HISTORY

elif page == "Location History":

    st.title("🕒 Location History")

    records = get_locations()

    if records:

        df = pd.DataFrame(records)

        st.metric("Total Records", len(df))

        search = st.text_input("Search by city or country")

        if search:

            mask = (
                df["city"].fillna("").str.contains(
                    search,
                    case=False,
                    regex=False
                )
                |
                df["country"].fillna("").str.contains(
                    search,
                    case=False,
                    regex=False
                )
            )

            df = df[mask]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            label="Download CSV Report",
            data=df.to_csv(index=False),
            file_name="location_history.csv",
            mime="text/csv"
        )

    else:
        st.info("No locations saved yet.")


# ROUTE TRACKING

elif page == "Route Tracking":

    st.title("🚚 Route Tracking")

    st.caption(
        "Visualize saved locations in chronological order."
    )

    records = list(reversed(get_locations()))

    if len(records) < 2:

        st.warning(
            "Save at least two locations "
            "to visualize a route."
        )

    else:

        coordinates = [
            (r["latitude"], r["longitude"])
            for r in records
        ]

        total_distance = sum(
            geodesic(
                coordinates[i - 1],
                coordinates[i]
            ).km
            for i in range(1, len(coordinates))
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Tracking Points", len(records))

        col2.metric(
            "Estimated Distance",
            f"{total_distance:.2f} km"
        )

        col3.metric(
            "Destination",
            records[-1]["city"]
        )

        m = create_map(
            coordinates[0][0],
            coordinates[0][1],
            8
        )

        folium.PolyLine(
            coordinates,
            color="blue",
            weight=5,
            opacity=0.8
        ).add_to(m)

        for index, record in enumerate(records):

            folium.Marker(
                [
                    record["latitude"],
                    record["longitude"]
                ],
                tooltip=f"{index + 1}. {record['city']}",
                popup=record["timestamp"]
            ).add_to(m)

        m.fit_bounds(coordinates)

        st_folium(
            m,
            use_container_width=True,
            height=550,
            returned_objects=[]
        )

        st.caption(
            "Distance is calculated between saved points. "
            "It is not actual road travel distance."
        )


# GEOFENCING

elif page == "Geofencing":

    st.title("🛡️ Geofencing")

    st.caption(
        "Create a virtual geographical boundary "
        "and check location status."
    )

    col1, col2 = st.columns(2)

    center_lat = col1.number_input(
        "Geofence Center Latitude",
        min_value=-90.0,
        max_value=90.0,
        value=21.1702,
        format="%.6f"
    )

    center_lon = col2.number_input(
        "Geofence Center Longitude",
        min_value=-180.0,
        max_value=180.0,
        value=72.8311,
        format="%.6f"
    )

    radius = st.slider(
        "Geofence Radius (km)",
        min_value=1,
        max_value=50,
        value=5
    )

    records = get_locations()

    if records:

        latest = records[0]

        distance = geodesic(
            (center_lat, center_lon),
            (
                latest["latitude"],
                latest["longitude"]
            )
        ).km

        inside = distance <= radius

        col1, col2 = st.columns(2)

        col1.metric(
            "Distance from Center",
            f"{distance:.2f} km"
        )

        col2.metric(
            "Geofence Status",
            "Inside" if inside else "Outside"
        )

        if inside:
            st.success(
                "Latest location is inside the geofence."
            )
        else:
            st.error(
                "ALERT: Latest location is outside "
                "the geofence!"
            )

    else:

        latest = None
        st.info("Save a location to check geofence status.")

    m = create_map(center_lat, center_lon, 11)

    folium.Circle(
        location=[center_lat, center_lon],
        radius=radius * 1000,
        color="blue",
        fill=True,
        fill_opacity=0.2,
        tooltip=f"Geofence: {radius} km"
    ).add_to(m)

    folium.Marker(
        [center_lat, center_lon],
        tooltip="Geofence Center"
    ).add_to(m)

    if latest:

        folium.Marker(
            [
                latest["latitude"],
                latest["longitude"]
            ],
            tooltip="Latest Saved Location",
            icon=folium.Icon(
                color="green" if inside else "red"
            )
        ).add_to(m)

        m.fit_bounds(
            [
                [center_lat, center_lon],
                [latest["latitude"], latest["longitude"]]
            ],
            max_zoom=10
        )
    st_folium(
        m,
        use_container_width=True,
        height=550,
        returned_objects=[]
    )

    show_geofence_events(center_lat, center_lon, radius)


elif page == "Vehicle Simulation":

    show_simulation()
elif page == "Road Route Tracking":

    show_road_routing()
elif page == "Analytics":

    show_analytics()
elif page == "About":

    st.title("About GeoTrack Pro")

    st.markdown("""
    ### Intelligent Location Tracking System

    **Developed by:** Umer Mansuri

    **Training Platform:** Pynexia

    **Project Version:** 0.2

    ### Technologies Used

    - Python
    - Streamlit
    - Folium
    - OpenStreetMap
    - SQLite
    - Pandas
    - Geopy
    - REST API

    ### Project Features

    - IP-based location detection
    - Manual coordinate entry
    - Interactive geographical maps
    - Persistent location history
    - Route visualization
    - Distance calculation
    - Geofencing status alerts
    - CSV report export
    """)

    st.info(
        "This application is an academic prototype "
        "for location monitoring."
    )
