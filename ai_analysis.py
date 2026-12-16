
import os
from dotenv import load_dotenv

load_dotenv()


def analyze_deployment(context, memories, risk):

    service = context.get("service", "Unknown")
    version = context.get("version", "Unknown")
    environment = context.get("environment", "Unknown")
    changes = context.get("changes", "")

    parsed = context.get("parsed_log", {})

    errors = parsed.get("errors", [])
    warnings = parsed.get("warnings", [])

    analysis = f"""
# 🚀 Deployment Analysis Report

## 1. Deployment Details

- Service: {service}
- Version: {version}
- Environment: {environment}

## 2. Log Analysis

- Total Errors: {len(errors)}
- Total Warnings: {len(warnings)}

### Detected Errors
"""

    if errors:
        for error in errors:
            analysis += f"\n- {error}"
    else:
        analysis += "\n- No errors detected."

    analysis += "\n\n### Detected Warnings\n"

    if warnings:
        for warning in warnings:
            analysis += f"\n- {warning}"
    else:
        analysis += "\n- No warnings detected."

    analysis += f"""

## 3. Infrastructure Changes

{changes}

## 4. Risk Assessment

- Risk Score: {risk.get('score', 'N/A')}/100
- Risk Level: {risk.get('level', 'Unknown')}

## 5. Previous Deployment Experiences

"""

    if memories:
        for memory in memories:
            analysis += f"\n- {memory}"
    else:
        analysis += "\n- No previous deployment experiences found."

    analysis += """

## 6. Recommendations

- Investigate database connection failures.
- Verify database configuration and connectivity.
- Check deployment environment variables.
- Review application logs before redeployment.
- Verify rollback completion.

"""

    return analysis
