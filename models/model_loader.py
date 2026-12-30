import os

try:
    import tensorflow as tf
except ImportError:
    tf = None

MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "trained_models")
MODEL_FILENAME = "cropdoctor_model.h5"

def load_crop_model():
    if tf is None:
        return None, False
    model_path = os.path.join(MODEL_DIR, MODEL_FILENAME)
    if os.path.exists(model_path):
        try:
            model = tf.keras.models.load_model(model_path)
            return model, True
        except Exception as e:
            return None, False
    return None, False
