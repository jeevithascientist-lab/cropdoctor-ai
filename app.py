import os
import streamlit as st
from utils.translations import t
from database.db_manager import get_preference, set_preference, save_report
from utils.report_generator import generate_pdf_report

# Page Config
st.set_page_config(
    page_title="CropDoctor AI",
    page_icon="🌾",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom Styling (Clean white and soft green palette)
st.markdown("""
<style>
    .stApp {
        background-color: #F8F9FA;
        color: #2C3E50;
    }
    sidebar .stSidebar {
        background-color: #E8F5E9;
    }
    h1, h2, h3 {
        color: #1B5E20;
    }
    .stButton>button {
        background-color: #2E7D32;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 20px;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #1B5E20;
        color: white;
    } 
        #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {background: transparent !important;}
    .stDeployButton {display: none;}
    [data-testid="stToolbar"] {visibility: hidden;}
    [data-testid="manage-app-button"] {display: none;}
    [data-testid="stSidebarNav"] {display: none;}

</style>
""", unsafe_allow_html=True)

# Initialize Session State Language
if "lang" not in st.session_state:
    st.session_state["lang"] = get_preference("language", "English")

if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "Home"

def set_page(page_name):
    st.session_state["nav_page"] = page_name

# Sidebar Navigation
st.sidebar.markdown(f"## 🌾 {t('app_title', st.session_state['lang'])}")
st.sidebar.markdown("---")

nav_options = {
    "Home": "Home",
    "Scan a Crop": "Scan a Crop",
    "My Reports": "My Reports",
    "Crop Guide": "Crop Guide",
    "Ask an Expert": "Ask an Expert",
    "Settings": "Settings"
}

def on_nav_change():
    st.session_state["nav_page"] = st.session_state["sidebar_nav"]

st.sidebar.radio(
    "Navigation",
    list(nav_options.keys()),
    index=list(nav_options.keys()).index(st.session_state["nav_page"]) if st.session_state["nav_page"] in nav_options else 0,
    key="sidebar_nav",
    on_change=on_nav_change
)

st.sidebar.markdown("---")
st.sidebar.markdown(f"**{t('disclaimer', st.session_state['lang'])}**", unsafe_allow_html=True)

# Router
if st.session_state["nav_page"] == "Home":
    from pages.home import render
    render(set_page)

elif st.session_state["nav_page"] == "Scan a Crop":
    from pages.scan import render
    render(set_page)

elif st.session_state["nav_page"] == "Result Dashboard":
    lang = st.session_state["lang"]
    st.markdown(f"## 📊 Result Dashboard")
    
    if "last_analysis" not in st.session_state:
        st.warning("No active analysis found. Please scan a crop first.")
        if st.button("Go to Scan"):
            set_page("Scan a Crop")
            st.rerun()
    else:
        data = st.session_state["last_analysis"]
        if data["is_demo"]:
            st.warning(t("demo_mode_active", lang))
            
        st.image(data["image"], caption="Analyzed Photograph", width=300)
        
        st.markdown(f"### Selected Crop: {data['crop']} ({data['growth_stage']})")
        st.write(f"**Observed Symptoms:** {data['symptoms']}")
        
        res = data["result"]
        st.markdown("---")
        st.markdown(f"### {t('possible_match', lang)}: **{res['Possible Condition']}**")
        st.metric(label=t("confidence", lang), value=f"{res['Confidence']}%")
        
        st.markdown(f"#### {t('explanation', lang)}")
        st.write(res["Explanation"])
        
        st.markdown(f"#### {t('next_steps', lang)}")
        st.info(res["Next Steps"])
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button(f"💾 {t('save_report', lang)}"):
                os.makedirs("assets", exist_ok=True)
                img_path = "assets/latest_scan.png"
                data["image"].save(img_path)
                save_report(
                    crop=data["crop"],
                    image_path=img_path,
                    symptoms=data["symptoms"],
                    possible_match=res["Possible Condition"],
                    confidence=res["Confidence"],
                    notes=res["Explanation"] + "\n" + res["Next Steps"]
                )
                st.success("Report successfully saved to My Reports!")
        with col2:
            pdf_path = "cropdoctor_report.pdf"
            report_dict = {
                "id": "DEMO-001",
                "date": "2026-12-30",
                "crop": data["crop"],
                "symptoms": data["symptoms"],
                "possible_match": res["Possible Condition"],
                "confidence": res["Confidence"],
                "notes": res["Explanation"] + "\n\n" + res["Next Steps"]
            }
            generate_pdf_report(report_dict, pdf_path)
            with open(pdf_path, "rb") as pdf_file:
                st.download_button(
                    label=f"📥 {t('download_report', lang)}",
                    data=pdf_file,
                    file_name="cropdoctor_report.pdf",
                    mime="application/pdf"
                )

elif st.session_state["nav_page"] == "My Reports":
    from pages.reports import render
    render()

elif st.session_state["nav_page"] == "Crop Guide":
    from pages.crop_guide import render
    render()

elif st.session_state["nav_page"] == "Ask an Expert":
    from pages.expert import render
    render()

elif st.session_state["nav_page"] == "Settings":
    from pages.settings import render
    render()
