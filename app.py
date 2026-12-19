import streamlit as st
import pandas as pd

from ai_engine.meter_ocr import read_meter
from ai_engine.bill_comparison import compare_bills

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="BILLWISE AI",
    page_icon="🧾",
    layout="wide"
)

st.title("🧾 BILLWISE AI")
st.subheader("Smart Electricity and Water Bill Analyzer")

st.success("BILLWISE AI is running successfully!")

st.markdown("---")

# ---------------- UTILITY SELECTION ----------------

st.header("1. Select Your Utility")

utility = st.selectbox(
    "Choose your utility",
    ["Electricity", "Water"]
)

unit_name = "kWh" if utility == "Electricity" else "kL"

# ---------------- BILL UPLOAD ----------------

st.markdown("---")
st.header("2. Upload Previous and Current Bills")

col1, col2 = st.columns(2)

with col1:
    previous_bill = st.file_uploader(
        "Upload Previous Bill",
        type=["pdf", "png", "jpg", "jpeg"],
        key="previous_bill"
    )

with col2:
    current_bill = st.file_uploader(
        "Upload Current Bill",
        type=["pdf", "png", "jpg", "jpeg"],
        key="current_bill"
    )

if previous_bill:
    st.success("Previous bill uploaded!")

if current_bill:
    st.success("Current bill uploaded!")

if previous_bill and current_bill:
    st.info("Both bills uploaded successfully.")

# ---------------- METER OCR ----------------

st.markdown("---")
st.header("3. Meter Reading Detection 📷")

meter_photo = st.file_uploader(
    "Upload Electricity or Water Meter Photo",
    type=["jpg", "jpeg", "png"],
    key="meter_photo"
)

if meter_photo:
    st.image(
        meter_photo,
        caption="Uploaded Meter Photo",
        width=350
    )

    if st.button("Read Meter"):
        result = read_meter(meter_photo)

        if result["success"]:
            st.success("Text detected successfully!")

            st.metric(
                "OCR Detected Number",
                result["reading"]
            )

            st.text_area(
                "Extracted Text",
                result["raw_text"]
            )

            st.warning(
                "Verify that this is the actual meter reading, "
                "not a meter serial number."
            )

        else:
            st.error("Unable to detect meter reading.")
            st.write(result["raw_text"])

# ---------------- BILL INPUT ----------------

st.markdown("---")
st.header("4. Enter Bill Details")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Previous Bill")

    previous_units = st.number_input(
        f"Previous Consumption ({unit_name})",
        min_value=0.0,
        value=150.0
    )

    previous_amount = st.number_input(
        "Previous Amount (₹)",
        min_value=0.0,
        value=900.0
    )

with col2:
    st.subheader("Current Bill")

    current_units = st.number_input(
        f"Current Consumption ({unit_name})",
        min_value=0.0,
        value=300.0
    )

    current_amount = st.number_input(
        "Current Amount (₹)",
        min_value=0.0,
        value=1650.0
    )

# ---------------- ANALYSIS ----------------

st.markdown("---")
st.header("5. BILLWISE AI Analysis")

if st.button("Analyze My Bill", type="primary"):

    if previous_units <= 0:
        st.error("Previous consumption must be greater than zero.")

    else:
        result = compare_bills(
            previous_units,
            current_units,
            previous_amount,
            current_amount
        )

        st.subheader("📊 Analysis Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Consumption Change",
            f"{result['unit_change']:.2f} {unit_name}",
            f"{result['unit_percentage']:.2f}%"
        )

        col2.metric(
            "Bill Amount Change",
            f"₹{result['amount_change']:.2f}",
            f"{result['amount_percentage']:.2f}%"
        )

        col3.metric(
            "Current Bill",
            f"₹{current_amount:.2f}"
        )

        st.subheader("🔍 Why Did My Bill Change?")

        st.info(result["reason"])

        # ---------------- GRAPHS ----------------

        st.markdown("---")
        st.header("6. Bill Comparison Graphs 📈")

        graph_data = pd.DataFrame(
            {
                "Previous Bill": [
                    previous_units,
                    previous_amount
                ],
                "Current Bill": [
                    current_units,
                    current_amount
                ]
            },
            index=[
                f"Consumption ({unit_name})",
                "Bill Amount (₹)"
            ]
        )

        st.bar_chart(graph_data)

        st.subheader("Consumption Comparison")

        consumption_data = pd.DataFrame(
            {
                "Previous": [previous_units],
                "Current": [current_units]
            },
            index=["Consumption"]
        )

        st.bar_chart(consumption_data)

        # ---------------- COMPLAINT LETTER ----------------

        st.markdown("---")
        st.header("7. Generate Complaint Letter 📝")

        name = st.text_input("Enter Your Name")

        consumer = st.text_input(
            "Enter Consumer Number"
        )

        address = st.text_area(
            "Enter Your Address"
        )

        department = (
            "Electricity Department"
            if utility == "Electricity"
            else "Water Supply Department"
        )

        letter = f"""
To,
The Assistant Engineer,
{department}

Subject: Request for Verification of Increased Utility Bill

Respected Sir/Madam,

I am writing to request verification of an unexpected
increase in my utility bill.

Previous Consumption: {previous_units} {unit_name}
Current Consumption: {current_units} {unit_name}

Previous Bill Amount: Rs. {previous_amount}
Current Bill Amount: Rs. {current_amount}

Consumption Change: {result['unit_percentage']}%
Bill Amount Change: {result['amount_percentage']}%

I kindly request you to:

1. Verify the meter reading.
2. Check the billing calculation.
3. Verify the applicable tariff and additional charges.
4. Inspect the meter if necessary.
5. Provide clarification or a corrected bill if an error is found.

I am attaching my previous and current bills and
meter photograph, where available, for verification.

Thank you for your assistance.

Yours faithfully,

Name: {name}
Consumer Number: {consumer}
Address: {address}
"""

        st.text_area(
            "Complaint Letter Preview",
            letter,
            height=350
        )

        st.download_button(
            label="📥 Download Complaint Letter",
            data=letter,
            file_name="BILLWISE_Complaint.txt",
            mime="text/plain"
        )

        st.success(
            "Your bill analysis and complaint letter are ready!"
        )

        st.caption(
            "This is a preliminary analysis based on manually "
            "entered values. Uploaded bills are not automatically "
            "extracted in this version."
        )

# ---------------- FOOTER ----------------

st.markdown("---")

st.caption(
    "BILLWISE AI | Smart Electricity and Water Bill Analysis"
)