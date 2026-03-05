import streamlit as st
import sys
import os

# Add the parent directory to sys.path so 'models' can be imported
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.predictor import predict_hero_product

st.title("AI Hero Product Prediction System")

hero = predict_hero_product()

st.subheader("Top Predicted Product")
st.write("Product:", hero["product"])
st.write("Color:", hero["color"])
st.write("Demand Score:", round(hero["demand_score"], 2))

st.success("Recommended for Manufacturing")
