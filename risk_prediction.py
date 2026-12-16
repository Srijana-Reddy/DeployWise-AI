
def calculate_risk(parsed, memories, changes):
    score = 0
    reasons = []

    # Check deployment errors
    if parsed.get("error_count", 0) > 0:
        score += 25
        reasons.append("Errors detected in deployment logs")

    # Check deployment failure
    if parsed.get("deployment_failed_signal", False):
        score += 20
        reasons.append("Deployment failure signal detected")

    # Check warnings
    if parsed.get("warning_count", 0) >= 3:
        score += 10
        reasons.append("Multiple warnings detected")

    # Check infrastructure changes
    sensitive_changes = [
        "database",
        "network",
        "firewall",
        "configuration",
        "migration",
        "security",
        "server"
    ]

    if any(word in changes.lower() for word in sensitive_changes):
        score += 15
        reasons.append("Sensitive infrastructure changes detected")

    # Check relevant historical failures
    relevant_memories = [
        memory for memory in (memories or [])
        if isinstance(memory, dict)
        and memory.get("relevant") is True
        and memory.get("outcome", "").lower() == "failure"
    ]

    if relevant_memories:
        score += 20
        reasons.append("Relevant historical deployment failure found")

    # Limit score
    score = min(score, 100)

    # Classify risk
    if score >= 60:
        level = "High"
    elif score >= 30:
        level = "Medium"
    else:
        level = "Low"

    return {
        "score": score,
        "level": level,
        "reasons": reasons,
        "similar_memory_count": len(relevant_memories)
    }
