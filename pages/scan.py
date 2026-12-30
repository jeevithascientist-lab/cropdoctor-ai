import streamlit as st
from PIL import Image
from utils.translations import t
from utils.image_processing import check_image_quality
from models.prediction import classify_crop_image

def render(set_page_callback):
    lang = st.session_state.get("lang", "English")
    st.markdown(f"## 📷 {t('scan', lang)}")
    st.write("Capture or upload a clear, well-lit photograph of the affected leaf, fruit, or stem.")
    
    # Photo Quality Guidance Box
    with st.expander("💡 Photo Quality Guidelines (Click to Expand)", expanded=False):
        st.markdown("""
        - **Natural Light:** Avoid harsh shadows or direct flash blur.
        - **Focus:** Ensure the affected spot or lesion is sharp and in clear focus.
        - **Affected Area:** Center the diseased or stressed zone clearly within the frame.
        """)
        
    upload_option = st.radio("Choose input method:", ["Upload Image File", "Use Camera Capture"])
    
    image = None
    if upload_option == "Upload Image File":
        uploaded_file = st.file_uploader("Upload JPG, JPEG, or PNG", type=["jpg", "jpeg", "png"])
        if uploaded_file is not None:
            image = Image.open(uploaded_file)
    else:
        camera_file = st.camera_input("Capture Crop Photo")
        if camera_file is not None:
            image = Image.open(camera_file)
            
    if image is not None:
        st.image(image, caption="Uploaded Crop Photograph", use_column_width=True)
        
        # Quality Check
        valid, msg = check_image_quality(image)
        if not valid:
            st.warning(f"⚠️ Quality Warning: {msg}")
        else:
            st.success(f"✅ {msg}")
            
        st.markdown("### 📋 Crop & Symptom Details")
        col1, col2 = st.columns(2)
        with col1:
            crop = st.selectbox("Select Crop", ["Tomato", "Rice", "Other"])
            growth_stage = st.selectbox("Growth Stage", ["Seedling", "Vegetative", "Flowering", "Fruiting", "Maturity"])
        with col2:
            affected_part = st.selectbox("Affected Plant Part", ["Leaf", "Fruit", "Stem", "Whole plant", "Not sure"])
            symptoms = st.selectbox("Observed Symptoms", ["Yellowing", "Brown spots", "Curling", "Wilting", "Holes", "White patches", "Other", "Not sure"])
            
        if st.button(f"🔍 {t('analyse_button', lang)}", type="primary", use_container_width=True):
            with st.spinner("Screening crop health condition..."):
                result, is_demo = classify_crop_image(image, crop)
                
                # Store result in session state for Result Dashboard
                st.session_state["last_analysis"] = {
                    "crop": crop,
                    "growth_stage": growth_stage,
                    "affected_part": affected_part,
                    "symptoms": symptoms,
                    "result": result,
                    "is_demo": is_demo,
                    "image": image
                }
                set_page_callback("Result Dashboard")
                st.rerun()
