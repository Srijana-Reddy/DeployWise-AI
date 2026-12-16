
import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("HINDSIGHT_API_KEY")
BASE_URL = os.getenv(
    "HINDSIGHT_BASE_URL",
    "https://api.hindsight.ai"
)
BANK_ID = os.getenv(
    "HINDSIGHT_BANK_ID",
    "deploywise-memory"
)


def get_client():
    """Connect to Hindsight Cloud."""

    if not API_KEY:
        raise ValueError(
            "HINDSIGHT_API_KEY is missing. Check your .env file."
        )

    return Hindsight(
        base_url=BASE_URL,
        api_key=API_KEY
    )


def retain_failure(error, root_cause, solution, deployment="unknown"):
    """Store deployment failure and its solution in memory."""

    client = get_client()

    content = (
        f"Deployment: {deployment}. "
        f"Failure: {error}. "
        f"Root cause: {root_cause}. "
        f"Solution: {solution}."
    )

    try:
        result = client.retain(
            bank_id=BANK_ID,
            content=content
        )
        print("Deployment failure stored successfully!")
        return result
    finally:
        client.close()


def recall_failure(query):
    """Retrieve previous deployment failures."""

    client = get_client()

    try:
        result = client.recall(
            bank_id=BANK_ID,
            query=query
        )

        print("\nPrevious memories:")

        if not result.results:
            print("No matching memories found.")
        else:
            for memory in result.results:
                print("-", memory.text)

        return result
    finally:
        client.close()


def reflect_failure(query):
    """Generate insights using previous memories."""

    client = get_client()

    try:
        response = client.reflect(
            bank_id=BANK_ID,
            query=query
        )

        print("\nHindsight Reflection:")
        print(response.text)

        return response
    finally:
        client.close()


if __name__ == "__main__":

    print("DeployWise AI - Hindsight Memory Test")

    # Test 1: Retain
    retain_failure(
        error="Database connection failed",
        root_cause="Incorrect database URL",
        solution="Configure the correct database URL",
        deployment="Test Deployment"
    )

    # Test 2: Recall
    recall_failure(
        query="Have we experienced database connection failures before?"
    )

    # Test 3: Reflect
    reflect_failure(
        query="What lessons can we learn from previous database failures?"
    )
