import streamlit as st
import re

st.title("🔐 Password Strength Analyzer")

password = st.text_input(
    "Enter your password",
    type="password"
)

if password:

    score = 0

    if len(password) >= 8:
        score += 2

    if re.search(r"[A-Z]", password):
        score += 2

    if re.search(r"[a-z]", password):
        score += 2

    if re.search(r"\d", password):
        score += 2

    if re.search(r"[!@#$%^&*]", password):
        score += 2

    st.subheader(f"Score: {score}/10")

    st.progress(score / 10)

    if score <= 4:
        st.error("Weak Password")
    elif score <= 7:
        st.warning("Medium Password")
    else:
        st.success("Strong Password")
