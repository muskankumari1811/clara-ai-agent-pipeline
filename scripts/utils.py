import json
import os

ACCOUNT_TEMPLATE = {
    "account_id": "",
    "company_name": "",
    "business_hours": {},
    "office_address": "",
    "services_supported": [],
    "emergency_definition": [],
    "emergency_routing_rules": [],
    "non_emergency_routing_rules": [],
    "call_transfer_rules": {},
    "integration_constraints": [],
    "after_hours_flow_summary": "",
    "office_hours_flow_summary": "",
    "questions_or_unknowns": [],
    "notes": ""
}

def save_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w") as f:
        json.dump(data, f, indent=4)

def generate_changelog(v1, v2):

    changes = []

    for key in v2:
        if v1.get(key) != v2.get(key):
            changes.append(f"{key} updated")

    return "\n".join(changes)