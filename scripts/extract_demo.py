from scripts.utils import ACCOUNT_TEMPLATE

def extract_demo_data(transcript, account_id):

    account = ACCOUNT_TEMPLATE.copy()
    account["account_id"] = account_id

    text = transcript.lower()

    if "sprinkler" in text:
        account["services_supported"].append("sprinkler repair")

    if "alarm" in text:
        account["services_supported"].append("fire alarm service")

    if "inspection" in text:
        account["services_supported"].append("inspection scheduling")

    if "sprinkler leak" in text:
        account["emergency_definition"].append("sprinkler leak")

    if "fire alarm" in text:
        account["emergency_definition"].append("fire alarm triggered")

    if "dispatch" in text:
        account["emergency_routing_rules"].append(
            "transfer emergency calls to dispatch team"
        )

    if not account["business_hours"]:
        account["questions_or_unknowns"].append(
            "business hours not specified in demo call"
        )

    account["company_name"] = "SafeSprink Fire Protection"

    return account