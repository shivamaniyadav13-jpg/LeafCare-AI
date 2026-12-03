
from flask import Flask, render_template, request, jsonify
import tensorflow as tf
import numpy as np
from PIL import Image
import io

app = Flask(__name__)
model = tf.keras.models.load_model("tomato_disease_model.keras")
import os

class_names = sorted(
    name for name in os.listdir("dataset/tomato")
    if os.path.isdir(os.path.join("dataset/tomato", name))
)
def prepare_image(image):
    image = image.resize((224, 224))
    image = np.array(image)
    image = np.expand_dims(image, axis=0)
    return image

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/upload", methods=["POST"])
def upload():
    if "leafImage" not in request.files:
        return jsonify({"message": "No image received"}), 400

    file = request.files["leafImage"]

    if file.filename == "":
        return jsonify({"message": "No image selected"}), 400

    try:
        image = Image.open(file.stream).convert("RGB")
        processed_image = prepare_image(image)

        predictions = model.predict(processed_image, verbose=0)[0]

        predicted_index = int(np.argmax(predictions))
        disease = class_names[predicted_index]
        confidence = float(predictions[predicted_index]) * 100

        return jsonify({
            "message": "Prediction completed!",
            "disease": disease,
            "confidence": round(confidence, 2)
        })

    except Exception:
        return jsonify({
            "message": "Unable to process this image. Please try another."
        }), 400    
    
if __name__ == "__main__":
    app.run(debug=True)
