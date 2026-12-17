import os
import requests

DEVIN_API_KEY = os.environ["DEVIN_API_KEY"]
DEVIN_ORG_ID = os.environ["DEVIN_ORG_ID"]
DEVIN_API_URL = (
    f"https://api.devin.ai/v3/"
    f"organizations/{DEVIN_ORG_ID}/sessions"
)


def trigger_devin(repository, workflow_url):
    prompt = f"""
    Investigate the failed Python CI pipeline.
    Repository: {repository}
    Failed workflow: {workflow_url}

    Tasks:
    1. Inspect the failed CI logs.
    2. Identify the root cause.
    3. Fix the Python application.
    4. Ensure invalid withdrawals raise ValueError.
    5. Run pytest.
    6. Prepare changes for developer review.

    Do not merge or deploy automatically.
    """

    headers = {
        "Authorization": f"Bearer {DEVIN_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "prompt": prompt
    }

    response = requests.post(
        DEVIN_API_URL,
        headers=headers,
        json=payload,
        timeout=30
    )
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    repository = os.environ["GITHUB_REPOSITORY"]
    workflow_url = os.environ["WORKFLOW_URL"]

    result = trigger_devin(
        repository,
        workflow_url
    )

    print("Devin session created successfully")
    print(result)
