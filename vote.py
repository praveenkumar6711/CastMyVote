import os
import pandas as pd
import streamlit as st

from face_auth import verify_face
from otp_auth import send_otp, verify_otp


# ==========================
# Constituency-wise candidates
# ==========================
candidates_by_area = {
    "Hyderabad Central": ["Ram (Party A)", "Suresh (Party B)"],
    "Hyderabad North": ["Anil (Party A)", "Ravi (Party C)"],
    "Hyderabad South": ["Kiran (Party B)", "Mahesh (Party A)"],
    "Hyderabad West": ["Vijay (Party C)", "Arun (Party B)"]
}


def cast_vote():
    st.subheader("🗳️ Secure Voting (Face Recognition + OTP)")

    voter_id = st.text_input("Enter Voter ID")

    if not voter_id:
        return

    # ==========================
    # STEP 1: FACE VERIFICATION
    # ==========================
    if not verify_face(voter_id):
        st.error("❌ Face not registered / verified for this voter")
        st.info("Please complete face registration first.")
        return

    st.success("✅ Face Verified Successfully")

    # ==========================
    # STEP 2: OTP VERIFICATION
    # ==========================
    if "otp_verified" not in st.session_state:
        st.session_state["otp_verified"] = False

    if not st.session_state["otp_verified"]:
        if st.button("Send OTP"):
            send_otp()

        user_otp = st.text_input("Enter OTP", type="password")

        if st.button("Verify OTP"):
            try:
                if verify_otp(int(user_otp)):
                    st.session_state["otp_verified"] = True
                    st.success("✅ OTP Verified Successfully")
                else:
                    st.error("❌ Invalid OTP")
                    return
            except:
                st.error("❌ Please enter a valid OTP")
                return

    if not st.session_state["otp_verified"]:
        return

    # ==========================
    # STEP 3: LOAD VOTER DETAILS
    # ==========================
    try:
        voters = pd.read_csv("voters.csv")
    except:
        st.error("❌ Voter database not found")
        return

    if voter_id not in voters["voter_id"].values:
        st.error("❌ Invalid Voter ID")
        return

    constituency = voters[voters["voter_id"] == voter_id]["constituency"].values[0]
    st.info(f"📍 Constituency: **{constituency}**")

    # ==========================
    # STEP 4: CHECK IF ALREADY VOTED
    # ==========================
    if os.path.exists("votes.csv"):
        votes = pd.read_csv("votes.csv")
        if voter_id in votes["voter_id"].values:
            st.error("❌ You have already voted")
            return
    else:
        votes = pd.DataFrame(columns=["voter_id", "constituency", "candidate"])

    # ==========================
    # STEP 5: SHOW CANDIDATES
    # ==========================
    candidate_list = candidates_by_area.get(
        constituency,
        ["NOTA"]
    )

    candidate = st.radio("Choose Candidate", candidate_list)

    # ==========================
    # STEP 6: SUBMIT VOTE
    # ==========================
    if st.button("Submit Vote"):
        new_vote = {
            "voter_id": voter_id,
            "constituency": constituency,
            "candidate": candidate
        }

        votes = pd.concat([votes, pd.DataFrame([new_vote])])
        votes.to_csv("votes.csv", index=False)

        st.success("🎉 Vote Cast Successfully")
        st.balloons()

        # Reset OTP session
        st.session_state["otp_verified"] = False
        if "otp" in st.session_state:
            del st.session_state["otp"]
