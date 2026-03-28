from dotenv import load_dotenv
import os
import google.generativeai as genai
import json

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found. Check your .env file.")

genai.configure(api_key=api_key)

sections = []

# --- ANALYZE SONG WITH AI ---
def analyze_song(path):
    global sections

    model = genai.GenerativeModel("gemini-1.5-flash")

    response = model.generate_content([
        """
        Analyze this song and return JSON with sections: intro, verse, chorus, bridge, outro.
        Format:
        {
            "sections": [
                {"label": "chorus", "start_time": 40, "end_time": 60}
            ]
        }
        """,
        genai.upload_file(path)
    ])

    try:
        result = json.loads(response.text)
        sections = result.get("sections", [])
    except:
        print("Failed to parse AI response")
