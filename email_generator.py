# Generate personalized emails with LLaMA
# email_generator.py
from transformers import pipeline
from config import LLAMA_MODEL
import ollama
def generate_email(business_name, industry, location):
    """
    Use local LLaMA via Ollama to generate a personalized cold email.
    """

    prompt = f"""
    Write a short cold email to {business_name}, a company in the {industry} industry located in {location}.
    The goal is to offer them professional website building services.
    Make it personalized, polite, and engaging.
    """
    print(f"Generating email for {business_name} in {industry}...")
    response = ollama.chat(
        model=LLAMA_MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0.7}
    )
    print("Email generated successfully for:", business_name)

    return response["message"]["content"]
