import json
import os

# -----------------------------
# Account ID
# -----------------------------

ACCOUNT_ID = "rapidfix_001"

BASE_PATH = f"../outputs/accounts/{ACCOUNT_ID}"

# -----------------------------
# Load memo
# -----------------------------

def load_memo(version):

    path = os.path.join(BASE_PATH, version, "memo.json")

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# -----------------------------
# Build system prompt
# -----------------------------

def build_system_prompt(memo):

    company = memo["company_name"]

    services = ", ".join(memo["services_supported"])

    hours = memo["business_hours"]

    timezone = hours["timezone"]

    prompt = f"""
You are an AI receptionist for {company}.

Office hours:
{hours}

Services supported:
{services}

During business hours:
- greet caller
- ask reason for call
- collect name and phone number
- determine emergency or non-emergency
- route appropriately
- confirm next steps
- close politely

After hours:
- ask if issue is emergency
- collect name, phone number, address
- attempt transfer
- if transfer fails reassure caller technician will follow up

Timezone: {timezone}

Never mention internal tools or function calls.
"""

    return prompt.strip()


# -----------------------------
# Generate agent spec
# -----------------------------

def generate_agent_spec(memo, version):

    spec = {

        "agent_name": memo["company_name"] + " AI Receptionist",

        "voice_style": "friendly professional",

        "timezone": memo["business_hours"]["timezone"],

        "business_hours": memo["business_hours"],

        "office_address": memo["office_address"],

        "services_supported": memo["services_supported"],

        "emergency_definition": memo["emergency_definition"],

        "emergency_routing_rules": memo["emergency_routing_rules"],

        "system_prompt": build_system_prompt(memo),

        "call_transfer_protocol": {
            "timeout_seconds": 20,
            "retry_attempts": 1,
            "fallback_message": "I'm sorry, I couldn't reach the technician right now. Someone will call you back shortly."
        },

        "fallback_protocol": {
            "message": "If transfer fails collect caller info and assure follow-up."
        },

        "version": version
    }

    return spec


# -----------------------------
# Save agent spec
# -----------------------------

def save_agent_spec(spec, version):

    path = os.path.join(BASE_PATH, version, "agent_spec.json")

    with open(path, "w", encoding="utf-8") as f:
        json.dump(spec, f, indent=4)

    print(f"\nagent_spec.json created for {version}")


# -----------------------------
# Main
# -----------------------------

if __name__ == "__main__":

    for version in ["v1", "v2"]:

        memo = load_memo(version)

        spec = generate_agent_spec(memo, version)

        save_agent_spec(spec, version)