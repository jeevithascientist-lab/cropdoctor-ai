import streamlit as st
from utils.translations import t

def render():
    lang = st.session_state.get("lang", "English")
    st.markdown(f"## 👨‍🌾 {t('expert', lang)}")
    st.write("Submit a structured consultation form to share with a certified agricultural extension officer or agronomist.")
    
    st.info("ℹ️ **Notice:** This form generates a structured consultation package. Unless an active agronomist telemetry backend is plugged in, this serves as a farmer support request generator.")
    
    with st.form("expert_form"):
        farmer_name = st.text_input("Farmer Name")
        contact_info = st.text_input("Contact Number or Email")
        crop_selection = st.selectbox("Crop Type", ["Tomato", "Rice", "Other"])
        field_observations = st.text_area("Describe Field Observations & Symptoms")
        attach_latest = st.checkbox("Attach Latest Scan Report Summary")
        
        submitted = st.form_submit_button("Generate Consultation Request")
        if submitted:
            if not farmer_name or not contact_info:
                st.error("Please provide your name and contact details.")
            else:
                st.success("Consultation packet successfully prepared!")
                st.markdown("### 📄 Structured Expert Report Preview")
                st.code(f"""
--- CROPDOCTOR AI EXPERT CONSULTATION PACKET ---
Farmer Name: {farmer_name}
Contact: {contact_info}
Crop: {crop_selection}
Observations: {field_observations}
Report Attached: {attach_latest}
-----------------------------------------------
                """)
