import json
import os

# -----------------------------
# Paths
# -----------------------------

V1_MEMO_PATH = "../outputs/accounts/rapidfix_001/v1/memo.json"
OUTPUT_DIR = "../outputs/accounts/rapidfix_001/v2"

# Temporary updates file (we will simulate input)
UPDATES_PATH = "../scripts/updates.json"


# -----------------------------
# Load JSON
# -----------------------------

def load_json(path):

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# -----------------------------
# Save JSON
# -----------------------------

def save_json(data, path):

    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


# -----------------------------
# Apply updates
# -----------------------------

def apply_updates(memo, updates):

    changes = {}

    # Business hours update
    if "business_hours_update" in updates:

        old = memo["business_hours"].copy()

        memo["business_hours"].update(updates["business_hours_update"])

        changes["business_hours"] = {
            "old": old,
            "new": memo["business_hours"]
        }

    # Emergency definition update
    if "new_emergency_definition" in updates:

        old = memo["emergency_definition"].copy()

        memo["emergency_definition"].extend(updates["new_emergency_definition"])

        changes["emergency_definition"] = {
            "old": old,
            "new": memo["emergency_definition"]
        }

    # Emergency routing update
    if "emergency_call_routing_update" in updates:

        old = memo["emergency_routing_rules"].copy()

        memo["emergency_routing_rules"] = updates["emergency_call_routing_update"]

        changes["emergency_routing_rules"] = {
            "old": old,
            "new": memo["emergency_routing_rules"]
        }

    # Integration constraints
    if "integration_constraints" in updates:

        old = memo.get("integration_constraints", [])

        memo["integration_constraints"] = updates["integration_constraints"]

        changes["integration_constraints"] = {
            "old": old,
            "new": memo["integration_constraints"]
        }

    return memo, changes


# -----------------------------
# Main
# -----------------------------

if __name__ == "__main__":

    memo_v1 = load_json(V1_MEMO_PATH)

    updates = load_json(UPDATES_PATH)

    updated_memo, changes = apply_updates(memo_v1, updates)

    memo_v2_path = os.path.join(OUTPUT_DIR, "memo.json")
    changes_path = os.path.join(OUTPUT_DIR, "changes.json")

    save_json(updated_memo, memo_v2_path)
    save_json(changes, changes_path)

    print("\n v2 memo.json created")
    print(" changes.json created")