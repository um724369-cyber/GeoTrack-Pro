
import streamlit as st
import requests
import folium

from streamlit_folium import st_folium
from geopy.distance import geodesic
from database import get_locations


@st.cache_data(ttl=600, show_spinner=False)
def get_road_route(points):

    coordinates = ";".join(
        f"{lon},{lat}" for lat, lon in points
    )

    url = (
        "https://router.project-osrm.org"
        f"/route/v1/driving/{coordinates}"
    )

    response = requests.get(
        url,
        params={
            "overview": "full",
            "geometries": "geojson",
            "steps": "false"
        },
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    if data.get("code") != "Ok" or not data.get("routes"):
        raise ValueError("Road route unavailable.")

    route = data["routes"][0]

    route_points = [
        [lat, lon]
        for lon, lat in route["geometry"]["coordinates"]
    ]

    return {
        "points": route_points,
        "distance": route["distance"] / 1000,
        "duration": route["duration"] / 60
    }


def show_road_routing():

    st.title("🛣️ Road Route Tracking")

    st.caption(
        "Road-network routing powered by OSRM "
        "and OpenStreetMap."
    )

    records = list(reversed(get_locations()))

    if len(records) < 2:
        st.warning("Save at least two locations first.")
        return

    cities = {}

    for record in records:

        cities[record["city"]] = (
            record["latitude"],
            record["longitude"]
        )

    names = list(cities.keys())

    if len(names) < 2:
        st.warning("Save at least two different cities.")
        return

    c1, c2 = st.columns(2)

    start_city = c1.selectbox(
        "Starting Location",
        names,
        index=0
    )

    end_city = c2.selectbox(
        "Destination",
        names,
        index=1
    )

    if start_city == end_city:
        st.warning("Select different locations.")
        return

    start = cities[start_city]
    end = cities[end_city]

    points = [start, end]

    direct_distance = geodesic(start, end).km

    st.caption(
        "Selected coordinates are sent to the "
        "public OSRM routing service."
    )

    if st.button("Calculate Road Route", type="primary"):

        with st.spinner("Calculating road route..."):

            try:

                route = get_road_route(points)

                result = {
                    "points": route["points"],
                    "distance": route["distance"],
                    "duration": route["duration"],
                    "mode": "Road Route"
                }

            except (requests.RequestException,
                    ValueError, KeyError, IndexError):

                result = {
                    "points": points,
                    "distance": direct_distance,
                    "duration": None,
                    "mode": "Straight-line Fallback"
                }

            st.session_state["road_result"] = result
            st.session_state["road_selection"] = (
                start_city, end_city, start, end
            )

    result = st.session_state.get("road_result")

    selection = (start_city, end_city, start, end)

    if (
        result is None
        or st.session_state.get("road_selection") != selection
    ):
        st.info("Click Calculate Road Route to continue.")
        return

    if result["mode"] == "Road Route":
        st.success("Road route calculated successfully.")
    else:
        st.warning(
            "Routing service unavailable. "
            "Displaying straight-line distance instead."
        )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Direct Distance",
        f"{direct_distance:.2f} km"
    )

    c2.metric(
        result["mode"],
        f"{result['distance']:.2f} km"
    )

    duration = result["duration"]

    if duration is not None:

        hours, minutes = divmod(
            round(duration), 60
        )

        duration_text = f"{hours}h {minutes}m"

    else:
        duration_text = "Unavailable"

    c3.metric(
        "Estimated Duration",
        duration_text
    )

    m = folium.Map(
        location=start,
        zoom_start=9
    )

    folium.Marker(
        start,
        tooltip=f"Start: {start_city}",
        icon=folium.Icon(
            color="green",
            icon="play"
        )
    ).add_to(m)

    folium.Marker(
        end,
        tooltip=f"Destination: {end_city}",
        icon=folium.Icon(
            color="red",
            icon="flag"
        )
    ).add_to(m)

    folium.PolyLine(
        result["points"],
        color="blue",
        weight=5,
        opacity=0.8,
        tooltip=result["mode"]
    ).add_to(m)

    m.fit_bounds(
        result["points"],
        padding=(30, 30)
    )

    st_folium(
        m,
        use_container_width=True,
        height=550,
        returned_objects=[]
    )

    st.subheader("Route Summary")

    st.write(f"Starting Location: {start_city}")
    st.write(f"Destination: {end_city}")
    st.write(f"Routing Mode: {result['mode']}")

    st.caption(
        "Travel duration is an estimate and "
        "does not include live traffic conditions."
    )
