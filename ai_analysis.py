
import os
from dotenv import load_dotenv
from groq import Groq
from hindsight_memory import recall_failure

load_dotenv()

def analyze_deployment(parsed_logs):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY missing. Check your .env file.")

    client = Groq(api_key=api_key)

    # Extract errors for memory search
    errors = parsed_logs.get("errors", [])
    error_text = " ".join(
        item["message"] for item in errors
    )

    # Recall previous deployment memories
    query = error_text if error_text else "Previous deployment failures and solutions"

    memory_result = recall_failure(query)

    memories = []
    if memory_result and memory_result.results:
        memories = [item.text for item in memory_result.results]

    memory_context = "\n".join(memories) if memories else "No matching previous memories found."

    prompt = f"""
    Analyze this deployment log information.

    Errors:
    {parsed_logs.get("errors", [])}

    Warnings:
    {parsed_logs.get("warnings", [])}

    Infrastructure Changes:
    {parsed_logs.get("infrastructure_changes", [])}

    Previous Hindsight Memories:
    {memory_context}

    Explain:
    1. Possible root causes of failures.
    2. Downstream effects on deployment and infrastructure.
    3. Whether previous memories are relevant.
    4. Recommended solutions.

    Use previous memories as historical context.
    Clearly distinguish confirmed facts from possible causes.
    Do not invent information.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a DevOps deployment failure analysis assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    analysis = response.choices[0].message.content

    print("\n===== AI DEPLOYMENT ANALYSIS =====")
    print(analysis)

    return analysis


if __name__ == "__main__":
    from log_processor import process_logs

    sample_logs = """
    INFO: Deployment started
    WARNING: Database configuration is deprecated
    ERROR: Database connection failed
    INFO: Kubernetes deployment updated
    INFO: Server instance scaled
    """

    parsed_result = process_logs(sample_logs)
    analyze_deployment(parsed_result)
