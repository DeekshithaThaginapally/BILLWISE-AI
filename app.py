import streamlit as st

st.set_page_config(
    page_title="BILLWISE AI",
    page_icon="🧾",
    layout="wide"
)

st.title("🧾 BILLWISE AI")

st.subheader(
    "Understand your electricity and water bills"
)

st.success("BILLWISE AI is running successfully!")

st.markdown("---")

st.header("Upload Your Electricity Bills")

current_bill = st.file_uploader(
    "Upload Current Bill",
    type=["pdf", "png", "jpg", "jpeg"]
)

previous_bill = st.file_uploader(
    "Upload Previous Bill",
    type=["pdf", "png", "jpg", "jpeg"]
)

if current_bill:
    st.success("Current bill uploaded!")

if previous_bill:
    st.success("Previous bill uploaded!")

if current_bill and previous_bill:
    st.info("Both bills are ready for analysis.")