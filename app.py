import streamlit as st
import requests
import base64
from PIL import Image
from io import BytesIO

# --- CONFIGURATION ---
ROBOFLOW_API_KEY = "YOUR_API_KEY_HERE" # Put your real key here!
PROJECT_ID = "plant-rjdtt"
VERSION = "1" 

st.set_page_config(page_title="AI Crop Doctor", page_icon="🌿")
st.title("🌿 AI Crop Disease Diagnosis")
st.write("Upload a leaf photo to get an instant diagnosis.")

uploaded_file = st.file_uploader("Choose a leaf image...", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)
    
    # Convert image to base64 for the API
    buffered = BytesIO()
    image.save(buffered, format="JPEG")
    img_str = base64.b64encode(buffered.getvalue()).decode()

    # Call Roboflow API
    url = f"https://outline.roboflow.com/{PROJECT_ID}/{VERSION}?api_key={ROBOFLOW_API_KEY}"
    
    with st.spinner('Analyzing...'):
        response = requests.post(url, data=img_str, headers={"Content-Type": "application/x-www-form-urlencoded"})
        predictions = response.json()

    if "predictions" in predictions:
        st.success("Diagnosis Complete!")
        st.json(predictions) # This shows the results
    else:
        st.error("AI could not process this image. Check your API Key.")
  
