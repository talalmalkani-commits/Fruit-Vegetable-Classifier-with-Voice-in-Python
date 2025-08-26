===========================================================
🥑 Fruit & Vegetable Classifier with Voice (Python Project)
===========================================================

This project is a **GUI-based machine learning application** that 
classifies fruits and vegetables from images using a **pre-trained 
MobileNetV2 model** (ImageNet). It also integrates **Text-to-Speech 
(pyTTSX3)** to provide voice output for the predictions.  

-----------------------------------------------------------
🚀 Features
-----------------------------------------------------------
- Upload an image of a fruit or vegetable (JPG/PNG/JPEG)
- Predicts using MobileNetV2 (pre-trained on ImageNet)
- Displays Top-3 predictions with confidence percentages
- Speaks aloud the top prediction using pyttsx3
- Simple Tkinter-based GUI

-----------------------------------------------------------
📂 Project Structure
-----------------------------------------------------------
FruitVegClassifier/
│── fruit_veg_voice_gui.py    # Main application code
│── requirements.txt          # Dependencies
│── test_images/              # Sample fruit/veg images
│── README.txt                # Project documentation

-----------------------------------------------------------
🛠 Installation
-----------------------------------------------------------
1. Clone the repository:
   git clone https://github.com/<your-username>/FruitVegClassifier.git

2. Navigate into the project folder:
   cd FruitVegClassifier

3. Install dependencies:
   pip install -r requirements.txt

-----------------------------------------------------------
▶️ Usage
-----------------------------------------------------------
Run the GUI:
   python fruit_veg_voice_gui.py

Steps:
1. Click on "Upload Image"
2. Select a fruit/vegetable image
3. View top-3 predictions with confidence scores
4. Hear the top prediction spoken aloud

-----------------------------------------------------------
🖼 Example
-----------------------------------------------------------
Example Output:
Top Predictions:
✅ Apple (92.34%)
✅ Orange (4.12%)
✅ Tomato (2.85%)

Voice Output:
"I think this is Apple with 92.3 percent confidence"

-----------------------------------------------------------
📦 Requirements
-----------------------------------------------------------
- Python 3.8+
- TensorFlow
- Pillow
- pyttsx3

Install them with:
   pip install -r requirements.txt

-----------------------------------------------------------
🎯 Future Improvements
-----------------------------------------------------------
- Add drag & drop support in GUI
- Add voice commands for hands-free use
- Maintain history of predictions
- Package the project as a desktop app (.exe)

-----------------------------------------------------------
👨‍💻 Author
-----------------------------------------------------------
Created by [Your Name]
GitHub: https://github.com/<your-username>
LinkedIn: https://linkedin.com/in/<your-link>
