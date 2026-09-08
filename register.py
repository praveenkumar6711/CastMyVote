import os
import pandas as pd
import streamlit as st
from face_auth import capture_face


def register_voter():
    st.subheader("🧾 Voter Registration")

    voter_id = st.text_input("Voter ID")
    name = st.text_input("Full Name")
    mobile = st.text_input("Mobile Number")
    pincode = st.text_input("Pincode")

    constituency_map = {
        "500001": "Hyderabad Central",
        "500002": "Hyderabad North",
        "500003": "Hyderabad South",
        "500004": "Hyderabad West"
    }

    constituency = constituency_map.get(pincode, "Unknown")

    if pincode:
        st.info(f"📍 Constituency: {constituency}")

    if st.button("Register Voter"):
        if not voter_id or not name or not mobile or not pincode:
            st.error("❌ Please fill all fields")
            return

        voter_data = {
            "voter_id": voter_id,
            "name": name,
            "mobile": mobile,
            "pincode": pincode,
            "constituency": constituency
        }

        if os.path.exists("voters.csv"):
            df = pd.read_csv("voters.csv")
            if voter_id in df["voter_id"].values:
                st.error("❌ Voter ID already registered")
                return
            df = pd.concat([df, pd.DataFrame([voter_data])])
        else:
            df = pd.DataFrame([voter_data])

        df.to_csv("voters.csv", index=False)
        st.success("✅ Voter Registered Successfully")

    if voter_id:
        st.markdown("---")
        st.subheader("📸 Face Registration")
        if st.button("Capture Face"):
            capture_face(voter_id)
            st.success("✅ Face Registered Successfully")
