import streamlit as st
import requests

URL = "http://localhost:8000"
print("started")

st.title("Get all Products")
if st.button("Get all products"):
    response = requests.get(url=URL + "/products")
    st.dataframe(response.json())
if st.button("Get all Categories"):
    response = requests.get(url=URL + "/categories")
    st.dataframe(response.json())
