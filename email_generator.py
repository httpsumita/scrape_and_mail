# Generate personalized emails with LLaMA
# email_generator.py
from transformers import pipeline
from config import LLAMA_MODEL

def generate_email(business_name, industry, location):
    """
    Use local LLaMA to generate a personalized cold email.
    """
    prompt = f"""
    Write a short cold email to {business_name}, a company in the {industry} industry located in {location}.
    The goal is to offer them professional website building services.
    Make it personalized, polite, and engaging.
    """

    generator = pipeline("text-generation", model=LLAMA_MODEL, device=-1)  # CPU
    response = generator(prompt, max_length=300, do_sample=True, temperature=0.7)

    return response[0]["generated_text"]
