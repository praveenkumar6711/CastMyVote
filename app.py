import streamlit as st
from register import register_voter
from vote import cast_vote
from results import show_results

st.set_page_config(page_title="CastMyVote")

st.title("🗳️ CastMyVote – Online Voting System")

menu = st.sidebar.radio(
    "Menu",
    ["Voter Registration", "Vote Casting", "Results"]
)

if menu == "Voter Registration":
    register_voter()

elif menu == "Vote Casting":
    cast_vote()

elif menu == "Results":
    show_results()
