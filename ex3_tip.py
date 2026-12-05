import streamlit as st

st.title("🍽️ ანგარიშის გამყოფი")

bill = st.number_input("ანგარიში (₾)", min_value=0.0, value=0.0, step=0.5, format="%.2f")
tip_percent = st.slider("მომსახურების საკომისიო (%)", min_value=0, max_value=30, value=10)
people = st.number_input("ადამიანების რაოდენობა", min_value=1, value=2, step=1)

if bill == 0:
    st.info("შეიყვანეთ ანგარიშის თანხა.")
else:
    tip = bill * tip_percent / 100
    total = bill + tip
    per_person = total / people

    col1, col2, col3 = st.columns(3)
    col1.metric("საკომისიო", f"{tip:.2f} ₾")
    col2.metric("სულ", f"{total:.2f} ₾")
    col3.metric("თითოეულზე", f"{per_person:.2f} ₾")