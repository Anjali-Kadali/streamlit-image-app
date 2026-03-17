import streamlit as st
from PIL import Image

image = Image.open("k.jpeg")

st.image(image, caption="My Image")