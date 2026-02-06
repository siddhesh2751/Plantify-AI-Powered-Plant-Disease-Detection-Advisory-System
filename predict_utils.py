import numpy as np
from PIL import Image

IMG_SIZE = 224   # MUST MATCH training

def preprocess_image(image_path):
    img = Image.open(image_path).convert("RGB")
    img = img.resize((224, 224))
    img = np.array(img)
    img = np.expand_dims(img, axis=0)
    return img

def predict_disease(model, image_path, class_names):
    img = preprocess_image(image_path)
    predictions = model.predict(img)

    confidence = float(np.max(predictions))
    class_index = int(np.argmax(predictions))
    label = class_names[class_index]

    return label, confidence
