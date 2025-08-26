import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np
import tensorflow as tf
import pyttsx3

# Load pre-trained MobileNetV2
model = tf.keras.applications.MobileNetV2(weights="imagenet")

# Initialize Text-to-Speech engine
engine = pyttsx3.init()
engine.setProperty("rate", 160)   # speaking speed
engine.setProperty("volume", 1.0) # max volume

# GUI window
root = tk.Tk()
root.title(" Fruit & Vegetable Classifier with Voice")
root.geometry("550x550")

label_result = tk.Label(root, text="Upload a fruit/vegetable image", font=("Arial", 14))
label_result.pack(pady=10)

canvas = tk.Label(root)
canvas.pack()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def upload_and_predict():
    file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg;*.png;*.jpeg")])
    if not file_path:
        return

    # Show uploaded image
    img = Image.open(file_path).resize((224, 224))
    img_tk = ImageTk.PhotoImage(img)
    canvas.configure(image=img_tk)
    canvas.image = img_tk

    # Preprocess for MobileNetV2
    img_array = np.array(img)
    img_array = tf.keras.applications.mobilenet_v2.preprocess_input(img_array)
    img_array = np.expand_dims(img_array, axis=0)

    # Prediction
    predictions = model.predict(img_array)
    decoded = tf.keras.applications.mobilenet_v2.decode_predictions(predictions, top=3)[0]

    # Show results
    result_text = "Top Predictions:\n"
    for (_, label, prob) in decoded:
        result_text += f"✅ {label.capitalize()} ({prob*100:.2f}%)\n"

    label_result.config(text=result_text)

    # Speak the top prediction
    top_label = decoded[0][1].capitalize()
    confidence = decoded[0][2] * 100
    speak(f"I think this is {top_label} with {confidence:.1f} percent confidence")

# Upload button
btn_upload = tk.Button(root, text="Upload Image", command=upload_and_predict, font=("Arial", 12))
btn_upload.pack(pady=20)

root.mainloop()
