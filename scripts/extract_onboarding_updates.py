import os
import json
from dotenv import load_dotenv
from google import genai

# ---------------------------------
# Load environment variables
# ---------------------------------

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

# ---------------------------------
# Paths
# ---------------------------------

TRANSCRIPT_PATH = "../dataset/onboarding_calls/onboarding_001.txt"


# ---------------------------------
# Read transcript
# ---------------------------------

def read_transcript(path):

    with open(path, "r", encoding="utf-8") as f:
        return f.read()


# ---------------------------------
# Clean JSON returned by LLM
# ---------------------------------

def clean_json(text):

    text = text.strip()

    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")

    return text.strip()


# ---------------------------------
# Extract updates using Gemini
# ---------------------------------

def extract_updates(transcript):

    prompt = f"""
Extract ONLY the configuration updates from this onboarding transcript.

Return STRICT JSON.

Schema:

{{
  "business_hours_update": {{
    "saturday": {{
      "start": "",
      "end": "",
      "timezone": ""
    }}
  }},
  "new_emergency_definition": [],
  "emergency_call_routing_update": {{
    "primary_contact": "",
    "secondary_contact": ""
  }},
  "integration_constraints": []
}}

Rules:
- Only include fields that changed
- Lists must be arrays
- Routing rules must be objects
- Do NOT return explanations
- Output ONLY JSON

Transcript:
{transcript}
"""

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    return response.text


# ---------------------------------
# Main
# ---------------------------------

if __name__ == "__main__":

    transcript = read_transcript(TRANSCRIPT_PATH)

    updates = extract_updates(transcript)

    print("\nRaw Gemini Output:\n")
    print(updates)

    try:

        cleaned = clean_json(updates)

        parsed = json.loads(cleaned)

        print("\nParsed Updates JSON:\n")
        print(json.dumps(parsed, indent=4))

    except Exception as e:

        print("\nFailed to parse JSON")
        print(e)