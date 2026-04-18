from google import genai
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path="C:/Users/pooja/OneDrive/Desktop/legalease django/legalease/.env")
print("API KEY:", os.getenv("GEMINI_API_KEY"))

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def analyze_legal_text(text: str) -> str:
    
    prompt = f"""
    You are a legal expert AI.

    Analyze the following legal document and return:
    
    1. Summary":"...",
    2. Risk Level (low / medium / high)
    3. Risk Score":number

    Give response in this format:

    Summary: ...
    Risk Level: ...
    Risk Score: ...

    Document:
    {text}
    """

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt
    )

    return response.text