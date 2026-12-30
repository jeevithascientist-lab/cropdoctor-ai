import streamlit as st
from utils.translations import t
from database.db_manager import get_all_reports

def render(set_page_callback):
    lang = st.session_state.get("lang", "English")
    
    st.markdown(f"## 🌱 {t('app_title', lang)}")
    st.markdown(f"*{t('app_subtitle', lang)}*")
    
    st.info(t("welcome", lang))
    
    # Primary CTA Button
    if st.button(f"📷 {t('scan_cta', lang)}", type="primary", use_container_width=True):
        set_page_callback("Scan a Crop")
        st.rerun()
        
    st.markdown("---")
    
    # Quick access cards
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("### 📋")
        st.markdown(f"**{t('quick_reports', lang)}**")
        reports = get_all_reports()
        st.write(f"Total Saved: {len(reports)}")
        if st.button("View Reports", key="home_rep"):
            set_page_callback("My Reports")
            st.rerun()
            
    with col2:
        st.markdown("### 🌾")
        st.markdown(f"**{t('quick_guide', lang)}**")
        st.write("Tomato & Rice Care")
        if st.button("Open Guide", key="home_gui"):
            set_page_callback("Crop Guide")
            st.rerun()
            
    with col3:
        st.markdown("### 👨‍🌾")
        st.markdown(f"**{t('quick_expert', lang)}**")
        st.write("Agronomist Connect")
        if st.button("Contact Support", key="home_exp"):
            set_page_callback("Ask an Expert")
            st.rerun()
            
    st.markdown("---")
    st.markdown("### 📌 Recent Activity")
    if reports:
        latest = reports[0]
        st.success(f"Last Scan: **{latest[2]}** on {latest[1]} — Possible Match: *{latest[5]}*")
    else:
        st.write("No scan reports recorded yet. Start by scanning a crop photograph.")
