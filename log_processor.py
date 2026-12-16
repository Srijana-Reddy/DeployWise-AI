
import re

def process_log(raw_log):
    """
    Extract errors, warnings and information
    from deployment logs.
    """

    errors = []
    warnings = []
    info = []

    lines = raw_log.splitlines()

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if re.search(r'\b(ERROR|CRITICAL|FATAL|FAILED)\b', line, re.IGNORECASE):
            errors.append(line)

        elif re.search(r'\b(WARNING|WARN)\b', line, re.IGNORECASE):
            warnings.append(line)

        elif re.search(r'\b(INFO)\b', line, re.IGNORECASE):
            info.append(line)

    return {
        "errors": errors,
        "warnings": warnings,
        "info": info,
        "total_lines": len(lines),
        "error_count": len(errors),
        "warning_count": len(warnings)
    }
