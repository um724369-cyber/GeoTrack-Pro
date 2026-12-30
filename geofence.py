
import streamlit as st
import pandas as pd
from geopy.distance import geodesic
from database import get_locations


def show_geofence_events(center_lat, center_lon, radius):

    st.divider()
    st.subheader("Geofence Entry / Exit History")

    records = list(reversed(get_locations()))

    if not records:
        st.info("No location history available.")
        return

    events = []
    previous_status = None

    for record in records:

        distance = geodesic(
            (center_lat, center_lon),
            (
                record["latitude"],
                record["longitude"]
            )
        ).km

        current_status = (
            "Inside" if distance <= radius
            else "Outside"
        )

        if previous_status is not None:

            if current_status != previous_status:

                event = (
                    "ENTRY"
                    if current_status == "Inside"
                    else "EXIT"
                )

                events.append({
                    "Event": event,
                    "City": record["city"],
                    "Latitude": record["latitude"],
                    "Longitude": record["longitude"],
                    "Distance (km)": round(distance, 2),
                    "Timestamp": record["timestamp"]
                })

        previous_status = current_status

    entry_count = sum(
        e["Event"] == "ENTRY" for e in events
    )

    exit_count = sum(
        e["Event"] == "EXIT" for e in events
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Events", len(events))
    c2.metric("Entry Events", entry_count)
    c3.metric("Exit Events", exit_count)

    if events:

        latest_event = events[-1]

        if latest_event["Event"] == "ENTRY":
            st.success(
                f"Latest event: ENTRY at "
                f"{latest_event['City']}"
            )
        else:
            st.error(
                f"Latest event: EXIT at "
                f"{latest_event['City']}"
            )

        df = pd.DataFrame(events[::-1])

        st.dataframe(
            df,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            "Download Geofence Event Report",
            data=df.to_csv(index=False),
            file_name="geofence_events.csv",
            mime="text/csv"
        )

    else:
        st.info("No boundary crossing events detected.")

    st.caption(
        "Events are calculated from saved location "
        "history using the selected geofence boundary. "
        "This is not continuous live GPS monitoring."
    )
