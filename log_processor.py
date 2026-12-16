
import re


def process_log(raw_log):
    """
    Extract errors, warnings, information,
    and infrastructure changes from deployment logs.
    """

    errors = []
    warnings = []
    info = []
    infrastructure_changes = []

    lines = raw_log.splitlines()

    change_keywords = [
        "created", "deleted", "updated", "modified",
        "scaled", "provisioned", "destroyed", "deployed",
        "restarted", "configured"
    ]

    infrastructure_resources = [
        "server", "database", "network", "instance",
        "kubernetes", "docker", "container", "cluster",
        "volume", "load balancer"
    ]

    for line_number, line in enumerate(lines, start=1):

        clean_line = line.strip()

        if not clean_line:
            continue

        lower_line = clean_line.lower()

        # Detect errors
        if re.search(
            r"\b(error|critical|fatal|failed|failure|exception)\b",
            lower_line
        ):
            errors.append(clean_line)

        # Detect warnings
        elif re.search(
            r"\b(warning|warn|deprecated)\b",
            lower_line
        ):
            warnings.append(clean_line)

        # Detect information
        elif re.search(r"\binfo\b", lower_line):
            info.append(clean_line)

        # Detect infrastructure changes
        if (
            any(word in lower_line for word in change_keywords)
            and any(
                resource in lower_line
                for resource in infrastructure_resources
            )
        ):
            infrastructure_changes.append({
                "line": line_number,
                "message": clean_line
            })

    return {
        "errors": errors,
        "warnings": warnings,
        "info": info,
        "infrastructure_changes": infrastructure_changes,
        "total_lines": len(lines),
        "error_count": len(errors),
        "warning_count": len(warnings)
    }


# Compatibility with the incoming main branch
def process_logs(log_content):
    return process_log(log_content)


if __name__ == "__main__":

    sample_logs = """
    INFO: Deployment started
    WARNING: Database configuration is deprecated
    ERROR: Database connection failed
    INFO: Kubernetes deployment updated
    INFO: Server instance scaled
    """

    result = process_log(sample_logs)

    print("===== DEPLOYMENT LOG ANALYSIS =====")

    print("\nErrors:")
    for item in result["errors"]:
        print(item)

    print("\nWarnings:")
    for item in result["warnings"]:
        print(item)

    print("\nInformation:")
    for item in result["info"]:
        print(item)

    print("\nInfrastructure Changes:")
    for item in result["infrastructure_changes"]:
        print(item)

    print("\nTotal Lines:", result["total_lines"])
    print("Error Count:", result["error_count"])
    print("Warning Count:", result["warning_count"])
