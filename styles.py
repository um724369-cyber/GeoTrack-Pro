
import streamlit as st


def apply_styles():

    st.markdown("""
    <style>

    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 2rem;
        max-width: 1600px;
    }

    h1 {
        font-weight: 800 !important;
        letter-spacing: -0.8px;
    }

    h2, h3 {
        font-weight: 650 !important;
    }

    [data-testid="stMetric"] {
        background: #172033;
        border: 1px solid #293548;
        border-radius: 14px;
        padding: 20px;
        min-height: 110px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }

    [data-testid="stMetricValue"] {
        color: #2DD4BF;
        font-weight: 700;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
        border-right: 1px solid #293548;
    }

    .stButton > button {
        border-radius: 9px;
        font-weight: 600;
        min-height: 42px;
        transition: 0.2s;
    }

    .stButton > button:hover {
        border-color: #14B8A6;
        color: #14B8A6;
    }

    .stDownloadButton > button {
        border-radius: 9px;
        font-weight: 600;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #293548;
        border-radius: 10px;
        overflow: hidden;
    }

    [data-testid="stAlert"] {
        border-radius: 10px;
    }

    iframe {
        border-radius: 12px;
    }

    hr {
        border-color: #293548 !important;
    }

    </style>
    """, unsafe_allow_html=True)
