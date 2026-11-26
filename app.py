import streamlit as st
from src.core.planner import TravelPlanner
from dotenv import load_dotenv

st.set_page_config(page_title="AI Travel PLanner")
st.title("AI Travel Itenary Planner")
st.write("Plan your day trip itenary by entering the city and the interests")

load_dotenv()

with st.form("Planner_form"):
    city = st.text_input("Enter the city name for your trip")
    interest = st.text_input("Enter the interest (comma - seprated )")
    submitted = st.form_submit_button("Generate Itenary")

    if submitted:
        if city and interest:
            planner = TravelPlanner()
            planner.set_city(city)
            planner.set_interest(interest)
            itenary = planner.create_itenery()

            st.subheader("Your itenary")
            st.markdown(itenary)
        else:
            st.warning("Please fill the city and interest")