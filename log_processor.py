
import re

def process_logs(log_content):
    errors = []
    warnings = []
    infrastructure_changes = []
    lines = log_content.splitlines()

    change_keywords = [
        "created", "deleted", "updated", "modified", "scaled",
        "provisioned", "destroyed", "deployed", "restarted", "configured"
    ]

    infrastructure_resources = [
        "server", "database", "network", "instance", "kubernetes",
        "docker", "container", "cluster", "volume", "load balancer"
    ]

    for line_number, line in enumerate(lines, start=1):
        clean_line = line.strip()

        if not clean_line:
            continue

        lower_line = clean_line.lower()

        if re.search(r"\b(error|failed|failure|exception|fatal)\b", lower_line):
            errors.append({"line": line_number, "message": clean_line})

        if re.search(r"\b(warning|warn|deprecated)\b", lower_line):
            warnings.append({"line": line_number, "message": clean_line})

        if (
            any(word in lower_line for word in change_keywords)
            and any(resource in lower_line for resource in infrastructure_resources)
        ):
            infrastructure_changes.append({
                "line": line_number,
                "message": clean_line
            })

    return {
        "total_lines": len(lines),
        "errors": errors,
        "warnings": warnings,
        "infrastructure_changes": infrastructure_changes
    }


if __name__ == "__main__":
    sample_logs = """
    INFO: Deployment started
    WARNING: Database configuration is deprecated
    ERROR: Database connection failed
    INFO: Kubernetes deployment updated
    INFO: Server instance scaled
    """

    result = process_logs(sample_logs)

    print("===== DEPLOYMENT LOG ANALYSIS =====")
    print("\nErrors:")
    for item in result["errors"]:
        print(item)

    print("\nWarnings:")
    for item in result["warnings"]:
        print(item)

    print("\nInfrastructure Changes:")
    for item in result["infrastructure_changes"]:
        print(item)
