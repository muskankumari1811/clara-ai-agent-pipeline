import copy

def apply_onboarding_updates(v1_account, transcript):

    updated = copy.deepcopy(v1_account)

    text = transcript.lower()

    if "8am to 5pm" in text:
        updated["business_hours"] = {
            "days": ["Mon","Tue","Wed","Thu","Fri"],
            "start": "08:00",
            "end": "17:00",
            "timezone": "EST"
        }

    if "dispatch" in text:
        updated["emergency_routing_rules"] = [
            "transfer to dispatch phone tree"
        ]

    if "60 seconds" in text:
        updated["call_transfer_rules"] = {
            "timeout": "60 seconds",
            "fallback": "notify dispatcher"
        }

    if "inspection" in text:
        updated["non_emergency_routing_rules"] = [
            "collect inspection requests after hours"
        ]

    return updated