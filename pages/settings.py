import streamlit as st
from utils.translations import t
from database.db_manager import set_preference, get_preference

def render():
    lang = st.session_state.get("lang", "English")
    st.markdown(f"## ⚙️ {t('settings', lang)}")
    st.write("Configure application preferences and system settings.")
    
    st.markdown("### Language Selection / ಭಾಷಾ ಆಯ್ಕೆ")
    selected_lang = st.radio("Choose Language", ["English", "Kannada"], index=0 if lang == "English" else 1)
    
    if selected_lang != lang:
        st.session_state["lang"] = selected_lang
        set_preference("language", selected_lang)
        st.success(f"Language updated to {selected_lang}. Refreshing...")
        st.rerun()
        
    st.markdown("---")
    st.markdown("### System & Model Info")
    st.write("- **Active Model Status:** Custom Model / Demo Fallback Active")
    st.write("- **Database Storage:** SQLite (`cropdoctor.db`)")
    st.write("- **Application Version:** 1.0.0-PROD")
