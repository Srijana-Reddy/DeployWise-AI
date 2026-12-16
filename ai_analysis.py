import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def analyze_deployment(context, memories, risk):
    """
    Analyze deployment using Groq AI, Hindsight memories,
    and ML-based risk prediction.

    Arguments:
        context: Deployment details and parsed logs.
        memories: Previously recalled Hindsight experiences.
        risk: ML risk prediction result.
    """

    # --------------------------------------------------
    # STEP 1: LOAD DEPLOYMENT INFORMATION
    # --------------------------------------------------

    service = context.get("service", "Unknown")
    version = context.get("version", "Unknown")
    environment = context.get("environment", "Unknown")
    changes = context.get("changes", "")

    parsed = context.get("parsed_log", {})

    errors = parsed.get("errors", [])
    warnings = parsed.get("warnings", [])
    info = parsed.get("info", [])

    # --------------------------------------------------
    # STEP 2: PREPARE HINDSIGHT MEMORIES
    # --------------------------------------------------

    if memories:
        memory_context = "\n".join(
            str(memory) for memory in memories
        )
    else:
        memory_context = "No matching previous deployment memories found."

    # --------------------------------------------------
    # STEP 3: PREPARE ML RISK INFORMATION
    # --------------------------------------------------

    risk_score = risk.get("score", "N/A")
    risk_level = risk.get("level", "Unknown")
    predicted_status = risk.get("predicted_status", "Unknown")

    features = risk.get("features", [])

    # --------------------------------------------------
    # STEP 4: CHECK GROQ API KEY
    # --------------------------------------------------

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY missing. Check your .env file."
        )

    client = Groq(api_key=api_key)

    # --------------------------------------------------
    # STEP 5: PREPARE AI PROMPT
    # --------------------------------------------------

    prompt = f"""
You are a professional DevOps deployment failure analysis assistant.

Analyze the following deployment information.

DEPLOYMENT DETAILS:
Service: {service}
Version: {version}
Environment: {environment}

INFRASTRUCTURE CHANGES:
{changes}

DEPLOYMENT ERRORS:
{errors}

DEPLOYMENT WARNINGS:
{warnings}

INFORMATION LOGS:
{info}

HINDSIGHT PREVIOUS DEPLOYMENT EXPERIENCES:
{memory_context}

MACHINE LEARNING RISK ASSESSMENT:
Risk Score: {risk_score}/100
Risk Level: {risk_level}
Predicted Outcome: {predicted_status}

ML FEATURE CONTRIBUTIONS:
{features}

Provide a structured deployment analysis containing:

1. Deployment Summary
2. Possible Root Causes of Errors
3. Warning Analysis
4. Infrastructure Change Analysis
5. Previous Incident Comparison using Hindsight memories
6. ML Risk Assessment Interpretation
7. Potential Downstream Service Impact
8. Recommended Solutions and Preventive Actions

IMPORTANT:
- Use Hindsight memories as historical context.
- Explain how the ML risk prediction relates to the deployment.
- Clearly distinguish confirmed facts from possible causes.
- Do not invent deployment information.
- Do not claim that a deployment has failed unless confirmed.
- Provide practical recommendations.
"""

    # --------------------------------------------------
    # STEP 6: GENERATE GROQ AI ANALYSIS
    # --------------------------------------------------

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a DevOps deployment failure "
                    "analysis assistant. Provide accurate, "
                    "structured and practical analysis."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    analysis = response.choices[0].message.content

    # --------------------------------------------------
    # STEP 7: RETURN ANALYSIS TO STREAMLIT DASHBOARD
    # --------------------------------------------------

    if not analysis:
        raise ValueError("Groq returned an empty analysis.")

    return analysis
