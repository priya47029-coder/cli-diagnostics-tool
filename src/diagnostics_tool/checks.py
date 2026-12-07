
import os
import sys
import platform
import shutil
from pathlib import Path


def check_python():
    """Get installed Python version."""
    return {
        "version": platform.python_version(),
        "executable": sys.executable
    }


def check_disk_space(path="."):
    """Check available disk space."""
    disk = shutil.disk_usage(path)

    return {
        "total_gb": round(disk.total / (1024 ** 3), 2),
        "used_gb": round(disk.used / (1024 ** 3), 2),
        "free_gb": round(disk.free / (1024 ** 3), 2)
    }


def check_environment():
    """Check important environment variables."""
    variables = ["PATH", "TEMP", "USERPROFILE"]

    return {
        key: os.environ.get(key, "Not Set")
        for key in variables
    }


def check_developer_tools(required_tools=None):
    """Check installed developer tools."""
    if required_tools is None:
        required_tools = ["git", "node", "npm"]

    results = {}

    for tool in required_tools:
        results[tool] = shutil.which(tool) is not None

    return results


def collect_diagnostics(disk_path=".", required_tools=None):
    """Collect all system diagnostic information."""

    return {
        "operating_system": platform.system(),
        "python": check_python(),
        "disk": check_disk_space(disk_path),
        "environment": check_environment(),
        "developer_tools": check_developer_tools(required_tools)
    }


