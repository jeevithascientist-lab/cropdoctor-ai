import cv2
import numpy as np
from PIL import Image

def preprocess_image(image: Image.Image, target_size=(224, 224)):
    """
    Preprocesses PIL image for Keras/TensorFlow model input:
    - Resizes to target dimensions
    - Converts to RGB array
    - Normalizes pixel values between 0 and 1
    """
    img_resized = image.resize(target_size)
    img_array = np.array(img_resized)
    
    if len(img_array.shape) == 2: # Grayscale fallback
        img_array = cv2.cvtColor(img_array, cv2.COLOR_GRAY2RGB)
    elif img_array.shape[2] == 4: # RGBA fallback
        img_array = cv2.cvtColor(img_array, cv2.COLOR_RGBA2RGB)
        
    normalized = img_array.astype("float32") / 255.0
    return np.expand_dims(normalized, axis=0)

def check_image_quality(image: Image.Image):
    """
    Basic heuristic check for blur using Laplacian variance.
    Returns True if acceptable, False if too blurry.
    """
    np_img = np.array(image.convert("L"))
    variance = cv2.Laplacian(np_img, cv2.CV_64F).var()
    if variance < 50.0:
        return False, "Image appears blurry. Please capture a well-focused photo."
    return True, "Image quality acceptable."
