from django.shortcuts import render
import google.generativeai as genai
from django.conf import settings


def home(request):
    return render(request, 'home.html')


def auth_page(request):
    return render(request, 'auth.html')


def dashboard(request):
    return render(request, 'dashboard.html')


def generate_from_gemini(request):
   # ye jo client hai vo genai.Client s()apne ap .env se gemini ki api key nikal leta hai

    client = genai.Client() # helpr of gemini model baat krne ke liye
    prompt = f""" You are a professional legal assistant AI.

Analyze the following legal document carefully and provide a structured response.

Your tasks:

1. Summary:
- Provide a clear and simple summary of the document in 5-6 lines.

2. Key Clauses:
- Extract important clauses (e.g., termination, payment, liability, confidentiality, non-compete, jurisdiction).
- Explain each clause in simple language.

3. Risks / Red Flags:
- Identify any risky, unfair, or harmful clauses.
- Explain why they are risky.

4. Obligations:
- List obligations of each party clearly.

5. Suggestions:
- Suggest improvements or safer alternatives for risky clauses.


6. Final Verdict:
- Give an overall risk level (Low / Medium / High)
- Brief justification

Make sure:
- Use simple English
- Be precise and structured
- Do NOT give legal advice disclaimers
- Format output clearly with headings

Document:
{text}
"""
    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
    )

    return JsonResponse({
        "response": response.text
    })