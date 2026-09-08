import random
import streamlit as st

def send_otp():
    otp = random.randint(100000, 999999)
    st.session_state["otp"] = otp
    st.info(f"OTP sent (Demo): {otp}")  # SMS API can be added later

def verify_otp(user_otp):
    return user_otp == st.session_state.get("otp")
