import streamlit as st
import pandas as pd

st.title("💻 Laptop Price Viewer")

# Load CSV (static)
df = pd.read_csv("laptop_price.csv", encoding="latin-1")

# ---------------------------
# 1️⃣ SELECT COMPANY
# ---------------------------
companies = df["Company"].unique()
selected_company = st.selectbox("Select Company", companies)

# Filter products based on selected company
filtered_products = df[df["Company"] == selected_company]["Product"].unique()

# ---------------------------
# 2️⃣ SELECT PRODUCT (Filtered)
# ---------------------------
selected_product = st.selectbox("Select Product", filtered_products)

# ---------------------------
# 3️⃣ SHOW PRICE ONLY
# ---------------------------
product_price = df[
    (df["Company"] == selected_company) &
    (df["Product"] == selected_product)
]["Price_euros"].values[0]

st.subheader("💰 Price")
st.write(f"### € {product_price}")
