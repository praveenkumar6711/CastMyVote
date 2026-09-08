import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

def show_results():
    st.subheader("📊 Area-wise Results")

    try:
        df = pd.read_csv("votes.csv")
    except:
        st.warning("No votes available")
        return

    area_votes = df.groupby("constituency").size()

    # Bar chart
    fig1 = plt.figure()
    plt.bar(area_votes.index, area_votes.values)
    plt.xlabel("Constituency")
    plt.ylabel("Votes")
    plt.title("Area-wise Vote Count")
    plt.xticks(rotation=30)
    st.pyplot(fig1)

    # Pie chart
    fig2 = plt.figure()
    plt.pie(area_votes.values, labels=area_votes.index, autopct="%1.1f%%")
    plt.title("Vote Share by Area")
    st.pyplot(fig2)

    # Candidate-wise
    area = st.selectbox("Select Area", df["constituency"].unique())
    cand_votes = df[df["constituency"] == area]["candidate"].value_counts()

    fig3 = plt.figure()
    cand_votes.plot(kind="bar")
    plt.title(f"Candidate-wise Results – {area}")
    plt.xlabel("Candidate")
    plt.ylabel("Votes")
    st.pyplot(fig3)
