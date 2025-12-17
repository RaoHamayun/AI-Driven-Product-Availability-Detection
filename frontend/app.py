import streamlit as st
import requests
from PIL import Image
import io

BACKEND_URL = "http://127.0.0.1:8080"  # change port if needed

st.set_page_config(
    page_title="Product Availability Detection",
    layout="wide"
)

st.title("🛒 Product Availability Detection System")
st.write("Upload shelf images or videos to detect products and check availability.")

# -------------------------------
# IMAGE ANALYSIS
# -------------------------------
st.header("📸 Image Analysis")

image_file = st.file_uploader(
    "Upload a shelf image",
    type=["jpg", "jpeg", "png"]
)

if image_file:
    st.image(image_file, caption="Uploaded Image", use_column_width=True)

    if st.button("Analyze Image"):
        with st.spinner("Analyzing image..."):
            response = requests.post(
                f"{BACKEND_URL}/analyze-image/",
                files={"file": image_file}
            )

            if response.status_code == 200:
                image = Image.open(io.BytesIO(response.content))
                st.success("Analysis complete")
                st.image(image, caption="Detected Products", use_column_width=True)
            else:
                st.error("Image analysis failed")

# -------------------------------
# VIDEO ANALYSIS
# -------------------------------
st.header("🎥 Video Analysis")

video_file = st.file_uploader(
    "Upload a shelf video",
    type=["mp4", "mov", "avi"]
)

if video_file:
    st.video(video_file)

    if st.button("Analyze Video"):
        with st.spinner("Processing video..."):
            response = requests.post(
                f"{BACKEND_URL}/analyze-video/",
                files={"file": video_file}
            )

            if response.status_code == 200:
                data = response.json()
                st.success("Video processed successfully")

                st.subheader("📊 Product Availability Summary")
                st.json(data["summary"])

                video_url = f"{BACKEND_URL}{data['video_url']}"
                st.subheader("📥 Annotated Video")
                st.video(video_url)
            else:
                st.error("Video analysis failed")
