from flask import Flask, request, jsonify
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
from flask_cors import CORS
from PIL import Image
import io

app = Flask(__name__)
model = load_model("cat_dog_model.keras")
CORS(app)
@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "No file found"}), 400

    file = request.files["file"]

    # Read image from uploaded file
    img = Image.open(io.BytesIO(file.read()))
    img = img.resize((150, 150))
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Make prediction
    prediction = model.predict(img_array)
    if prediction[0][0] > 0.5:
        result = "🐶 Dog"
    else:
        result = "🐱 Cat"

    return jsonify({"prediction": result})

if __name__ == "__main__":
    app.run(debug=True)
