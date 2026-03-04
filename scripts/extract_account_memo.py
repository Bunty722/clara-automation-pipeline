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
# File paths
# ---------------------------------

TRANSCRIPT_PATH = "../dataset/demo_calls/demo_001.txt"
OUTPUT_DIR = "../outputs/accounts/rapidfix_001/v1"

# ---------------------------------
# Read transcript
# ---------------------------------

def read_transcript(path):

    with open(path, "r", encoding="utf-8") as f:
        return f.read()


# ---------------------------------
# Clean LLM JSON response
# ---------------------------------

def clean_json(text):

    text = text.strip()

    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")

    return text.strip()


# ---------------------------------
# LLM extraction
# ---------------------------------

def extract_account_memo(transcript):

    prompt = f"""
You are an AI system that extracts structured business information.

Return ONLY valid JSON.

Schema:

{{
  "account_id": "",
  "company_name": "",
  "business_hours": {{
      "days": "",
      "start": "",
      "end": "",
      "timezone": ""
  }},
  "office_address": "",
  "services_supported": [],
  "emergency_definition": [],
  "emergency_routing_rules": {{
      "primary_contact": "",
      "secondary_contact": ""
  }},
  "non_emergency_routing_rules": "",
  "call_transfer_rules": "",
  "integration_constraints": "",
  "after_hours_flow_summary": "",
  "office_hours_flow_summary": "",
  "questions_or_unknowns": "",
  "notes": ""
}}

Rules:
- Follow this JSON structure
- Lists must be arrays
- Do NOT invent data
- If missing leave empty
- Output only JSON

Transcript:
{transcript}
"""

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    return response.text


# ---------------------------------
# Save memo.json
# ---------------------------------

def save_memo(json_text):

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    output_file = os.path.join(OUTPUT_DIR, "memo.json")

    try:

        cleaned = clean_json(json_text)

        parsed = json.loads(cleaned)

        # Auto-fill account_id if missing
        if not parsed.get("account_id"):
            parsed["account_id"] = "rapidfix_001"

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(parsed, f, indent=4)

        print("\n memo.json saved successfully")

    except Exception as e:

        print("\n JSON parsing failed")
        print("\nRaw Gemini Output:\n")
        print(json_text)
        print("\nError:", e)


# ---------------------------------
# Main
# ---------------------------------

if __name__ == "__main__":

    transcript = read_transcript(TRANSCRIPT_PATH)

    memo_json = extract_account_memo(transcript)

    print("\nExtracted JSON:\n")
    print(memo_json)

    save_memo(memo_json)