import tensorflow as tf
from tensorflow.keras.preprocessing import image
from tkinter import Tk, filedialog
import numpy as np

# Load the trained model
model = tf.keras.models.load_model("cat_dog_model.keras")

# Browse and select an image
root = Tk()
root.withdraw()  # Hide the Tkinter root window
img_path = filedialog.askopenfilename(
    title="Select an image",
    filetypes=[("Image files", "*.jpg *.jpeg *.png")]
)
# Load and preprocess the image
img = image.load_img(img_path, target_size=(150, 150))  # Resize to match training
img_array = image.img_to_array(img)                     # Convert to array
img_array = img_array / 255.0                           # Normalize (same as during training)
img_array = np.expand_dims(img_array, axis=0)           # Add batch dimension

# Make prediction
prediction = model.predict(img_array)

# Interpret and print result
if prediction[0][0] > 0.5:
    print("Prediction: 🐶 Dog")
else:
    print("Prediction: 🐱 Cat")
