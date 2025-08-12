import streamlit as st

st.title("☕ Cafe Management System")

# Cafe Menu
menu = {
    "Espresso": 80,
    "Cappuccino": 120,
    "Latte": 100,
    "Cold Coffee": 90,
    "Sandwich": 150,
    "Muffin": 60
}

st.header("Menu")
for item, price in menu.items():
    st.write(f"{item} - ₹{price}")

st.header("Order Here")
order_items = {}
total = 0

for item, price in menu.items():
    qty = st.number_input(f"{item} (₹{price}) - Quantity", min_value=0, step=1)
    if qty > 0:
        order_items[item] = qty
        total += price * qty

if st.button("Generate Bill"):
    if order_items:
        st.subheader("Your Order")
        for item, qty in order_items.items():
            st.write(f"{item} x {qty} = ₹{menu[item] * qty}")
        st.write("**Total Amount:** ₹", total)
        st.success("Thank you for visiting! 😊")
    else:
        st.warning("Please select at least one item before generating the bill.")
