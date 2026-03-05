import os

from scripts.extract_demo import extract_demo_data
from scripts.generate_agent import generate_agent_spec
from scripts.utils import save_json

demo_folder = "dataset/demo_calls"

for file in os.listdir(demo_folder):

    if file.endswith(".txt"):

        path = os.path.join(demo_folder, file)

        with open(path) as f:
            transcript = f.read()

        account_id = file.replace(".txt", "")

        account = extract_demo_data(transcript, account_id)

        agent = generate_agent_spec(account, "v1")

        output_folder = f"outputs/accounts/{account_id}/v1"

        save_json(f"{output_folder}/memo.json", account)
        save_json(f"{output_folder}/agent.json", agent)

print("Demo pipeline completed.")