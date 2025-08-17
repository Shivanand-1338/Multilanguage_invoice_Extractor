from dotenv import load_dotenv

load_dotenv()  ##load the all the environment variables from .env file

import streamlit as st
import os
from PIL import Image
import google.generativeai as genai 

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

##function to load Gemini Pro Version

model= genai.GenerativeModel('gemini-2.5-pro')

def get_generative_response(input,image,prompt):
    response=model.generate_content([input,image[0],prompt])
    return response.text
def input_image_details(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()

        image_parts = [
            {
                "mime_type": uploaded_file.type,
                "data": bytes_data,
            }
        ]
        return image_parts
    else:
        raise FileNotFoundError("No File Uploaded")
     
st.set_page_config(page_title="Multi Language Invoice Extractor")
st.header("Multi Language Invoice Extractor")
input=st.text_input("Input prompt:", key="input")
uploaded_file = st.file_uploader("choose an image of the invoice...", type=["jpg", "jpeg", "png"])
image=""
if uploaded_file is not None:
    image=Image.open(uploaded_file)
    st.image(image, caption='Uploaded Image.', use_column_width=True)

submit=st.button("Tell me about the invoice")

input_prompt="""
you are expert in understanding invoices.we will upload an image as invoice and you will have to answer any questions 
based on the uploaded invoice image.
"""

#if submit button is clicked
if submit:
    image_data=input_image_details(uploaded_file)
    response=get_generative_response(input_prompt,image_data,input)
    st.subheader("The response is:")
    st.write(response)