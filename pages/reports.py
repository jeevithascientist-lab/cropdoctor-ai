import streamlit as st
import os
import pandas as pd
from database.db_manager import get_all_reports, delete_report
from utils.translations import t

def render():
    lang = st.session_state.get("lang", "English")
    st.markdown(f"## 📋 {t('reports', lang)}")
    st.write("Chronological log of all performed crop scans and preliminary screenings.")
    
    reports = get_all_reports()
    
    if not reports:
        st.info("No saved reports found in database.")
        return
        
    # Export options
    df_export = pd.DataFrame(reports, columns=["ID", "Date", "Crop", "ImagePath", "Symptoms", "Possible Match", "Confidence", "Notes"])
    csv_data = df_export.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Export All Reports as CSV", csv_data, "cropdoctor_reports.csv", "text/csv")
    
    st.markdown("---")
    
    for r in reports:
        rep_id, date, crop, img_path, symptoms, match, conf, notes = r
        with st.expander(f"[{date}] Crop: {crop} | Match: {match} ({conf}%)"):
            st.write(f"**Report ID:** {rep_id}")
            st.write(f"**Symptoms Reported:** {symptoms}")
            st.write(f"**Possible Condition:** {match}")
            st.write(f"**Confidence Score:** {conf}%")
            if notes:
                st.write(f"**Notes:** {notes}")
                
            if st.button(f"Delete Report #{rep_id}", key=f"del_{rep_id}"):
                delete_report(rep_id)
                st.success(f"Report #{rep_id} deleted successfully.")
                st.rerun()
