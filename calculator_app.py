import streamlit as st

st.title("🧮 Simple Calculator")

num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

operation = st.selectbox(
    "Choose an operation",
    ["+", "-", "*", "/"]
)

if st.button("Calculate"):
    if operation == "+":
        st.success(f"Result: {num1 + num2}")
    elif operation == "-":
        st.success(f"Result: {num1 - num2}")
    elif operation == "*":
        st.success(f"Result: {num1 * num2}")
    elif operation == "/":
        if num2 == 0:
            st.error("Cannot divide by zero!")
        else:
            st.success(f"Result: {num1 / num2}")
