import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Gemini API Key from .env
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

genai.configure(api_key=GEMINI_API_KEY)
# Model

model = genai.GenerativeModel("gemini-2.5-flash")

print("Using Model:", model.model_name)


def generate_content(topic):

    prompt = f"""
Create a PowerPoint presentation about {topic}.

Return ONLY in this format:

### Introduction
- point 1
- point 2
- point 3

### Applications
- point 1
- point 2
- point 3

### Advantages
- point 1
- point 2
- point 3

### Challenges
- point 1
- point 2
- point 3

### Future Scope
- point 1
- point 2
- point 3

### Conclusion
- point 1
- point 2
- point 3

Do not add extra explanations.
"""

    try:
        print("Calling Gemini...")
        response = model.generate_content(prompt)
        print("Gemini Success")
        return response.text

    except Exception as e:
        print("Gemini Error:", e)
        return None
