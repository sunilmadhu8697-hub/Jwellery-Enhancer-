import streamlit as st
import google.generativeai as genai
from PIL import Image
import os

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Luxury Jewellery AI Prompt Generator",
    page_icon="💎",
    layout="centered"
)

# ---------------- API KEY ----------------
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# ---------------- UI ----------------
st.title("💎 Luxury Jewellery Photo Prompt Generator")
st.write("Upload a jewellery image and get a premium luxury photography prompt.")

uploaded_image = st.file_uploader(
    "Upload Jewellery Image",
    type=["jpg", "jpeg", "png"]
)

background = st.selectbox(
    "Select Background Style",
    ["Dark Matte Black", "Royal Navy Blue", "Champagne Beige", "Soft Gradient"]
)

lighting = st.selectbox(
    "Select Lighting Style",
    ["Soft Cinematic Studio Light", "Warm Luxury Lighting", "Editorial High-End Light"]
)

mood = st.selectbox(
    "Select Mood",
    ["Luxury", "Royal", "Minimal", "Premium Brand"]
)

generate_btn = st.button("Generate Luxury Prompt")

# ---------------- GEMINI LOGIC ----------------
if generate_btn and uploaded_image:
    image = Image.open(uploaded_image)

    model = genai.GenerativeModel("gemini-1.5-pro")

    prompt = f"""
You are a professional luxury jewelry photography director.

Analyze the uploaded jewelry image and generate a high-end image generation prompt.

Rules:
- Preserve the exact jewelry design
- Do not alter shape, stones, or structure

Photography Style:
Background: {background}
Lighting: {lighting}
Mood: {mood}

Quality:
Ultra sharp focus
Photorealistic
Professional studio jewelry photography
Luxury brand editorial look

Output:
Write a single clean prompt suitable for Stable Diffusion, Imagen, or DALL·E.
"""

    response = model.generate_content([prompt, image])

    st.success("Luxury prompt generated successfully!")

    st.subheader("Generated Luxury Prompt")
    st.text_area(
        "Copy & Use This Prompt",
        response.text,
        height=250
    )

elif generate_btn:
    st.warning("Please upload a jewellery image first.")

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("Powered by Google Gemini • Designed for Luxury Jewellery Apps")
