
import json
from pathlib import Path


def generate_json_report(data, output_path):
    """Generate a JSON report."""

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    return path


def generate_text_report(data, output_path):
    """Generate a human-readable report."""

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "SYSTEM DIAGNOSTICS REPORT",
        "=========================",
        f"Operating System: {data['operating_system']}",
        "",
        "PYTHON INFORMATION",
        f"Version: {data['python']['version']}",
        f"Executable: {data['python']['executable']}",
        "",
        "DISK SPACE",
        f"Total: {data['disk']['total_gb']} GB",
        f"Used: {data['disk']['used_gb']} GB",
        f"Free: {data['disk']['free_gb']} GB",
        "",
        "ENVIRONMENT VARIABLES"
    ]

    for key, value in data["environment"].items():
        lines.append(f"{key}: {value}")

    lines.extend(["", "DEVELOPER TOOLS"])

    for tool, installed in data["developer_tools"].items():
        status = "Installed" if installed else "Not Installed"
        lines.append(f"{tool}: {status}")

    with path.open("w", encoding="utf-8") as file:
        file.write("\n".join(lines))

    return path
