
import argparse
import json
import sys
from pathlib import Path

from diagnostics_tool.checks import collect_diagnostics
from diagnostics_tool.reports import (
    generate_json_report,
    generate_text_report
)


def load_config(config_path):
    """Load and validate configuration."""

    if config_path is None:
        return {
            "disk_path": ".",
            "required_tools": ["git", "node", "npm"]
        }

    path = Path(config_path)

    if not path.is_file():
        raise ValueError("Configuration file does not exist")

    try:
        with path.open("r", encoding="utf-8") as file:
            config = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        raise ValueError("Invalid configuration file") from error

    if not isinstance(config, dict):
        raise ValueError("Configuration must be a JSON object")

    disk_path = config.get("disk_path", ".")
    required_tools = config.get(
        "required_tools", ["git", "node", "npm"]
    )

    if not isinstance(disk_path, str) or not Path(disk_path).is_dir():
        raise ValueError("Invalid disk configuration path")

    if (
        not isinstance(required_tools, list)
        or not all(
            isinstance(tool, str) and tool.strip()
            for tool in required_tools
        )
    ):
        raise ValueError("Invalid required_tools configuration")

    return {
        "disk_path": disk_path,
        "required_tools": required_tools
    }


def main():
    """Run the diagnostics application."""

    parser = argparse.ArgumentParser(
        description="Python CLI System Diagnostics Tool"
    )

    parser.add_argument(
        "--config",
        help="Path to JSON configuration file"
    )

    parser.add_argument(
        "--output-dir",
        default="reports",
        help="Directory to save reports"
    )

    parser.add_argument(
        "--format",
        choices=["json", "text", "both"],
        default="both",
        help="Report format"
    )

    args = parser.parse_args()

    try:
        config = load_config(args.config)

        data = collect_diagnostics(
            config["disk_path"],
            config["required_tools"]
        )

        output_dir = Path(args.output_dir)

        if args.format in ("json", "both"):
            generate_json_report(
                data, output_dir / "diagnostics.json"
            )
            print("JSON report generated successfully!")

        if args.format in ("text", "both"):
            generate_text_report(
                data, output_dir / "diagnostics.txt"
            )
            print("Text report generated successfully!")

        print("\nSYSTEM DIAGNOSTICS REPORT")
        print("-------------------------")
        print("Operating System:", data["operating_system"])
        print("Python Version:", data["python"]["version"])
        print("Free Disk Space:", data["disk"]["free_gb"], "GB")

        print("\nDeveloper Tools:")

        for tool, installed in data["developer_tools"].items():
            status = "Installed" if installed else "Not Installed"
            print(f"{tool}: {status}")

        if not all(data["developer_tools"].values()):
            print("\nSome developer tools are missing.")
            return 1

        print("\nDiagnostics completed successfully!")
        return 0

    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
