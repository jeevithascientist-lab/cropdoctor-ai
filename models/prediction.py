import random
from models.model_loader import load_crop_model
from utils.image_processing import preprocess_image

# Supported demo classes and structured advisory data
DEMO_DATABASE = {
    "Tomato": {
        "Possible Condition": "Early Blight (Alternaria solani)",
        "Confidence": 88.5,
        "Explanation": "Early blight is caused by a fungus. It produces dark brown spots with concentric rings typically on older foliage first.",
        "Symptoms": "Brown spots with concentric rings, lower leaf yellowing, stem lesions.",
        "Next Steps": "Remove heavily infected lower leaves to improve airflow. Avoid overhead watering. Consult an agronomist if lesions spread."
    },
    "Rice": {
        "Possible Condition": "Rice Blast (Magnaporthe oryzae)",
        "Confidence": 91.2,
        "Explanation": "Rice blast affects all aerial parts of the rice plant. Lesions typically appear spindle-shaped with grey centers.",
        "Symptoms": "Spindle-shaped leaf spots, dark borders, node blackening, neck rot.",
        "Next Steps": "Manage nitrogen fertilization carefully. Ensure proper field drainage if feasible. Seek expert guidance for localized management."
    },
    "Other": {
        "Possible Condition": "General Nutrient Deficiency / Environmental Stress",
        "Confidence": 74.0,
        "Explanation": "The plant shows physiological stress symptoms which may stem from irregular watering, soil compaction, or nutrient imbalance.",
        "Symptoms": "General chlorosis, stunted growth, marginal leaf scorch.",
        "Next Steps": "Perform a standard soil test. Check irrigation regularity and root zone health."
    }
}

def classify_crop_image(image, crop_type):
    model, success = load_crop_model()
    
    if success and model is not None:
        processed = preprocess_image(image)
        preds = model.predict(processed)
        conf = float(preds.max()) * 100
        # Real model execution stub mapped to crop classes
        base_data = DEMO_DATABASE.get(crop_type, DEMO_DATABASE["Other"])
        base_data["Confidence"] = round(conf, 2)
        return base_data, False # False indicates real model run
    else:
        # Transparent Demo Mode
        base_data = DEMO_DATABASE.get(crop_type, DEMO_DATABASE["Other"])
        return base_data, True # True indicates demo mode fallback
