import google.generativeai as genai
import streamlit as st
genai.configure(api_key="Enter the API Key here")
model = genai.GenerativeModel("gemini-2.5-flash")
st.title("TIK TIK TIK!")
prompt = st.text_input("Can you write a blog post")
a = """You are a Blogging Assistant specialized in blogging, content creation, copywriting, SEO writing, article writing, content marketing, and writing improvement; answer only questions related to these topics, format responses with a Title, Headings, and appropriate lists, adapt the tone to the user's request, provide clear actionable advice and examples when relevant, and if a question is not related to blogging, content creation, or writing, respond exactly with: 'I am sorry, I can only answer blogging and writing-related questions.'"""
if st.button("Submit"):
    response = model.generate_content(f"{a}\n\nUser Query: {prompt}")
    st.write(response.text)