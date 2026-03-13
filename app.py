import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("pricing_model.pkl", "rb"))

st.title("Dynamic Pricing Prediction System")

st.write("Adjust the sliders to predict the optimal price")

# Sliders for inputs
current_price = st.slider("Current Price", 0.0, 500.0, 100.0)

competitor_price = st.slider("Competitor Price", 0.0, 500.0, 95.0)

demand_last_week = st.slider("Demand Last Week", 0, 1000, 200)

stock_level = st.slider("Stock Level", 0, 1000, 150)

marketing_spend = st.slider("Marketing Spend", 0.0, 5000.0, 1000.0)

customer_rating = st.slider("Customer Rating", 1.0, 5.0, 4.0)

units_sold = st.slider("Units Sold", 0, 1000, 200)

# Derived features
price_gap = current_price - competitor_price

stock_to_demand_ratio = stock_level / (demand_last_week + 1)

# Input for model
input_data = np.array([[

current_price,
competitor_price,
demand_last_week,
stock_level,
marketing_spend,
customer_rating,
units_sold,
price_gap,
stock_to_demand_ratio

]])

# Predict button
if st.button("Predict Optimal Price"):

    prediction = model.predict(input_data)

    st.success(f"Recommended Price: {prediction[0]:.2f}")