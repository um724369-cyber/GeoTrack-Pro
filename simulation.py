
import streamlit as st
import folium

from folium.plugins import TimestampedGeoJson
from streamlit_folium import st_folium
from geopy.distance import geodesic
from datetime import datetime, timedelta


def show_simulation():

    st.title("🚚 Vehicle Tracking Simulation")

    st.info(
        "Demonstration mode: Simulated vehicle movement, "
        "not live GPS tracking."
    )

    stops = [
        ("Surat", 21.1702, 72.8311),
        ("Ankleshwar", 21.6264, 73.0152),
        ("Bharuch", 21.7051, 72.9959),
        ("Vadodara", 22.3072, 73.1812),
        ("Ahmedabad", 23.0225, 72.5714)
    ]

    vehicle = st.text_input(
        "Vehicle Number",
        "GJ-05-AB-1234"
    )

    speed = st.slider(
        "Simulated Speed (km/h)",
        20, 100, 60
    )

    points = []
    total_distance = 0

    for i in range(len(stops) - 1):

        start = stops[i]
        end = stops[i + 1]

        distance = geodesic(
            (start[1], start[2]),
            (end[1], end[2])
        ).km

        total_distance += distance

        for step in range(20):

            ratio = step / 20

            lat = start[1] + (
                end[1] - start[1]
            ) * ratio

            lon = start[2] + (
                end[2] - start[2]
            ) * ratio

            points.append([lat, lon])

    points.append([
        stops[-1][1],
        stops[-1][2]
    ])

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Vehicle", vehicle)
    c2.metric("Simulated Speed", f"{speed} km/h")
    c3.metric("Estimated Distance",
              f"{total_distance:.2f} km")
    c4.metric("Estimated Duration",
              f"{total_distance / speed:.2f} hrs")

    m = folium.Map(
        location=[22.0, 73.0],
        zoom_start=8
    )

    folium.PolyLine(
        points,
        color="blue",
        weight=4,
        opacity=0.7
    ).add_to(m)

    for city, lat, lon in stops:

        folium.CircleMarker(
            location=[lat, lon],
            radius=6,
            tooltip=city,
            color="blue",
            fill=True
        ).add_to(m)

    features = []
    start_time = datetime(2027, 1, 1, 9, 0)

    elapsed = 0

    for i, point in enumerate(points):

        if i > 0:
            elapsed += (
                geodesic(points[i - 1], point).km
                / speed * 3600
            )

        timestamp = start_time + timedelta(
            seconds=elapsed
        )

        features.append({
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [
                    point[1], point[0]
                ]
            },
            "properties": {
                "time": timestamp.isoformat(),
                "icon": "circle",
                "iconstyle": {
                    "fillColor": "#16a34a",
                    "fillOpacity": 1,
                    "stroke": True,
                    "color": "#ffffff",
                    "radius": 9
                }
            }
        })

    TimestampedGeoJson(
        {
            "type": "FeatureCollection",
            "features": features
        },
        period="PT1M",
        duration="PT5M",
        auto_play=False,
        loop=False,
        max_speed=20,
        loop_button=True,
        time_slider_drag_update=True
    ).add_to(m)

    m.fit_bounds(points)

    st_folium(
        m,
        use_container_width=True,
        height=550,
        returned_objects=[]
    )

    st.subheader("Trip Information")

    st.write("Starting Point: Surat")
    st.write("Destination: Ahmedabad")
    st.write("Total Stops: 5")

    st.caption(
        "The simulation uses interpolated coordinates "
        "and estimated distances, not actual road navigation."
    )
