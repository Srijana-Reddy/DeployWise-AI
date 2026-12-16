
import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

# Load environment variables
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


class HindsightMemory:
    """Hindsight memory integration for DeployWise AI."""

    def recall(self, query):
        """Retrieve previous deployment experiences."""

        client = get_client()

        try:
            result = client.recall(
                bank_id=BANK_ID,
                query=query
            )

            if not result.results:
                return []

            return [
                memory.text for memory in result.results
            ]

        finally:
            client.close()

    def retain(self, content):
        """Store deployment experience."""

        client = get_client()

        try:
            result = client.retain(
                bank_id=BANK_ID,
                content=content
            )

            return result

        finally:
            client.close()

    def reflect(self, query):
        """Generate insights from previous memories."""

        client = get_client()

        try:
            response = client.reflect(
                bank_id=BANK_ID,
                query=query
            )

            return response

        finally:
            client.close()


# Helper functions for deployment failure management

def retain_failure(error, root_cause, solution, deployment="unknown"):

    content = (
        f"Deployment: {deployment}. "
        f"Failure: {error}. "
        f"Root cause: {root_cause}. "
        f"Solution: {solution}."
    )

    memory = HindsightMemory()

    return memory.retain(content)


def recall_failure(query):

    memory = HindsightMemory()

    return memory.recall(query)


def reflect_failure(query):

    memory = HindsightMemory()

    response = memory.reflect(query)

    print("\nHindsight Reflection:")
    print(response.text)

    return response


if __name__ == "__main__":

    print("DeployWise AI - Hindsight Memory Test")

    retain_failure(
        error="Database connection failed",
        root_cause="Incorrect database URL",
        solution="Configure the correct database URL",
        deployment="Test Deployment"
    )

    print("\nMemory stored successfully!")

    memories = recall_failure(
        query="database connection failure"
    )

    print("\nRetrieved memories:")

    for memory in memories:
        print("-", memory)
