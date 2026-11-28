import os

import pandas as pd
import requests
import streamlit as st

API = os.getenv("INVENTORY_API_URL", "http://localhost:8000").rstrip("/")

ENDPOINTS = {
    "Products": "/products",
    "Categories": "/categories",
}

st.set_page_config(page_title="Inventory", page_icon="📦", layout="wide")
st.title("Inventory")


@st.cache_data(ttl=10)
def fetch(path: str) -> list[dict]:
    response = requests.get(API + path, timeout=5)
    response.raise_for_status()
    return response.json()


choice = st.radio("What do you want to see?", list(ENDPOINTS), horizontal=True)

if st.button("Refresh"):
    fetch.clear()
    st.rerun()

try:
    data = fetch(ENDPOINTS[choice])
except requests.HTTPError as exc:
    st.error(f"API error {exc.response.status_code}: {exc.response.text}")
    st.stop()
except requests.RequestException:
    st.error(f"Can't reach the API at {API}. Is uvicorn running?")
    st.stop()

if not data:
    st.info(f"No {choice.lower()} found.")
else:
    st.caption(f"{len(data)} {choice.lower()}")
    st.dataframe(pd.DataFrame(data), hide_index=True, width="stretch")
