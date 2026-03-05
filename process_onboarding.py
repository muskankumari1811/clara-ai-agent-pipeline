import os
import json

from scripts.update_onboarding import apply_onboarding_updates
from scripts.generate_agent import generate_agent_spec
from scripts.utils import save_json, generate_changelog

onboarding_folder = "dataset/onboarding_calls"

for file in os.listdir(onboarding_folder):

    if file.endswith(".txt"):

        account_id = file.replace(".txt","")

        v1_path = f"outputs/accounts/{account_id}/v1/memo.json"

        with open(v1_path) as f:
            v1_account = json.load(f)

        with open(os.path.join(onboarding_folder,file)) as f:
            transcript = f.read()

        v2_account = apply_onboarding_updates(v1_account, transcript)

        agent_v2 = generate_agent_spec(v2_account,"v2")

        output_folder = f"outputs/accounts/{account_id}/v2"

        save_json(f"{output_folder}/memo.json", v2_account)
        save_json(f"{output_folder}/agent.json", agent_v2)

        changelog = generate_changelog(v1_account,v2_account)

        with open(f"outputs/accounts/{account_id}/changelog.md","w") as f:
            f.write(changelog)

print("Onboarding update completed.")