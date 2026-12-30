import streamlit as st
from utils.translations import t

def render():
    lang = st.session_state.get("lang", "English")
    st.markdown(f"## 🌾 {t('guide', lang)}")
    st.write("Comprehensive agricultural reference guides for supported staple crops.")
    
    tab1, tab2 = st.tabs(["🍅 Tomato Guide", "🌾 Rice Guide"])
    
    with tab1:
        st.markdown("### Tomato Crop Overview")
        st.write("Tomatoes are warm-season crops requiring consistent moisture and sunlight.")
        st.markdown("#### Common Visible Symptoms & Health Problems")
        st.markdown("""
        - **Early Blight:** Dark concentric rings on older leaves.
        - **Late Blight:** Water-soaked dark patches under cool, wet conditions.
        - **Blossom End Rot:** Sunken dark patches at the blossom end due to calcium imbalance.
        """)
        st.markdown("#### Prevention & Observation Tips")
        st.markdown("Water at the base of plants to keep foliage dry. Maintain proper plant spacing for air circulation.")
        
    with tab2:
        st.markdown("### Rice Crop Overview")
        st.write("Rice is a primary cereal grain thriving in flooded or high-moisture paddy environments.")
        st.markdown("#### Common Visible Symptoms & Health Problems")
        st.markdown("""
        - **Rice Blast:** Spindle-shaped lesions on leaves and nodes.
        - **Bacterial Blight:** Yellowish-white leaf stripes leading to leaf drying.
        - **Tungro Virus:** Stunting and yellow-orange leaf discoloration transmitted by leafhoppers.
        """)
        st.markdown("#### Prevention & Observation Tips")
        st.markdown("Avoid excessive nitrogen application. Monitor standing water levels and practice recommended crop rotation.")
