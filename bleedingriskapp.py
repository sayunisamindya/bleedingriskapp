import streamlit as st
import math

# Inject CSS to increase font size of radio button labels
st.markdown("""
    <style>
    div[data-baseweb="radio"] label {
        font-size: 24px !important;
    }
    </style>
""", unsafe_allow_html=True)

# Updated title
st.markdown("<h1 style='font-size:36px;'> Plot Polypectomy Delayed Bleeding Risk Calculator by NiNi</h1>", unsafe_allow_html=True)

# Radio inputs with spacing above question and tight spacing below
st.markdown("<p style='font-size:24px; margin-top: 30px; margin-bottom: 2px;'>Is the patient male?</p>", unsafe_allow_html=True)
male = st.radio("", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No", key="male")

st.markdown("<p style='font-size:24px; margin-top: 20px; margin-bottom: 2px;'>Hypertension?</p>", unsafe_allow_html=True)
hypertension = st.radio("", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No", key="hypertension")

st.markdown("<p style='font-size:24px; margin-top: 20px; margin-bottom: 2px;'>Anticoagulation?</p>", unsafe_allow_html=True)
anticoagulation = st.radio("", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No", key="anticoagulation")

st.markdown("<p style='font-size:24px; margin-top: 20px; margin-bottom: 2px;'>Polyp size ≥10mm?</p>", unsafe_allow_html=True)
polyp_size_10mm_or_more = st.radio("", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No", key="polyp_size")

st.markdown("<p style='font-size:24px; margin-top: 20px; margin-bottom: 2px;'>Polyp in right colon?</p>", unsafe_allow_html=True)
right_colon = st.radio("", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No", key="right_colon")

st.markdown("<p style='font-size:24px; margin-top: 20px; margin-bottom: 2px;'>Was EMR used?</p>", unsafe_allow_html=True)
EMR = st.radio("", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No", key="emr")

# Button and calculation
if st.button("Calculate Bleeding Risk"):
    logitp = (-4.595 +
              0.494 * male +
              0.432 * hypertension +
              1.397 * anticoagulation +
              0.888 * polyp_size_10mm_or_more +
              0.908 * right_colon +
              1.095 * EMR)

    p = 1 / (1 + math.exp(-logitp))

    # Styled output
    st.markdown(f"<p style='font-size:22px; color: green;'>Predicted delayed bleeding risk: <strong>{p:.1%}</strong></p>", unsafe_allow_html=True)
    st.caption(f"Logit(p) = {logitp:.3f}")
