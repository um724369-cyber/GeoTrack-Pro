
import streamlit as st
import pandas as pd
import plotly.express as px

from geopy.distance import geodesic
from database import get_locations


def show_analytics():

    st.title("📊 Location Analytics")

    st.caption(
        "Geographical insights and tracking statistics"
    )

    records = get_locations()

    if not records:
        st.warning("No location data available.")
        return

    df = pd.DataFrame(records)

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    df = df.sort_values(
        ["timestamp", "id"]
    ).reset_index(drop=True)

    distances = [0.0]

    for i in range(1, len(df)):

        previous = (
            df.iloc[i - 1]["latitude"],
            df.iloc[i - 1]["longitude"]
        )

        current = (
            df.iloc[i]["latitude"],
            df.iloc[i]["longitude"]
        )

        distance = geodesic(
            previous, current
        ).km

        distances.append(round(distance, 2))

    df["Distance (km)"] = distances

    total_distance = sum(distances)

    # KPI CARDS

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Locations",
        len(df)
    )

    c2.metric(
        "Unique Cities",
        df["city"].nunique()
    )

    c3.metric(
        "Countries",
        df["country"].nunique()
    )

    c4.metric(
        "Recorded Distance",
        f"{total_distance:.2f} km"
    )

    st.caption(
        "Recorded distance is the sum of direct "
        "distances between consecutive saved points."
    )

    st.divider()

    # CITY AND SOURCE ANALYSIS

    left, right = st.columns(2)

    with left:

        st.subheader("City-wise Locations")

        city_data = (
            df["city"]
            .value_counts()
            .rename_axis("City")
            .reset_index(name="Locations")
        )

        fig = px.bar(
            city_data,
            x="City",
            y="Locations",
            color="City",
            text_auto=True
        )

        fig.update_layout(
            showlegend=False,
            height=350
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    with right:

        st.subheader("Location Sources")

        source_data = (
            df["source"]
            .value_counts()
            .rename_axis("Source")
            .reset_index(name="Count")
        )

        fig = px.pie(
            source_data,
            names="Source",
            values="Count",
            hole=0.55
        )

        fig.update_layout(height=350)

        st.plotly_chart(
            fig,
            width="stretch"
        )

    st.divider()

    # DAILY ACTIVITY

    st.subheader("Daily Tracking Activity")

    daily = (
        df.dropna(subset=["timestamp"])
        .groupby(
            df["timestamp"].dt.date
        )
        .size()
        .reset_index(name="Locations")
    )

    daily.columns = ["Date", "Locations"]

    daily["Date"] = pd.to_datetime(
        daily["Date"]
    ).dt.strftime("%d %b %Y")

    if not daily.empty:

        fig = px.bar(
            daily,
            x="Date",
            y="Locations",
            text_auto=True,
            color_discrete_sequence=["#14b8a6"]
        )

        fig.update_layout(height=300)
        fig.update_xaxes(type="category")
        fig.update_yaxes(dtick=1)

        st.plotly_chart(
            fig,
            width="stretch"
        )

    else:
        st.info("No valid timestamps available.")

    # DISTANCE ANALYSIS

    st.subheader("Distance Between Locations")

    df["Tracking Point"] = range(
        1, len(df) + 1
    )

    fig = px.line(
        df,
        x="Tracking Point",
        y="Distance (km)",
        markers=True,
        hover_data=["city"],
        color_discrete_sequence=["#38bdf8"]
    )

    fig.update_layout(height=350)
    fig.update_xaxes(dtick=1)

    st.plotly_chart(
        fig,
        width="stretch"
    )

    st.divider()

    # DETAILED REPORT

    st.subheader("Detailed Analytics Report")

    report = df[
        [
            "city",
            "country",
            "source",
            "timestamp",
            "Distance (km)"
        ]
    ].copy()

    report = report.rename(
        columns={
            "city": "City",
            "country": "Country",
            "source": "Location Source",
            "timestamp": "Recorded At"
        }
    )

    st.dataframe(
        report,
        width="stretch",
        hide_index=True
    )

    st.download_button(
        "Download Analytics Report",
        data=report.to_csv(index=False),
        file_name="geotrack_analytics.csv",
        mime="text/csv"
    )

    st.success(
        "Analytics generated successfully."
    )
