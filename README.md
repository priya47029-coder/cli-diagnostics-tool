
# Packaged CLI Diagnostics Tool

## About the Project

This is a Python command-line diagnostics tool that
inspects a computer and generates system reports.

## Features

- Checks Python version
- Checks disk space
- Displays environment variables
- Detects developer tools such as Git and Node.js
- Generates JSON reports
- Generates human-readable text reports
- Supports configuration files
- Handles invalid configuration paths
- Includes unit tests

## Technologies Used

- Python
- JSON
- Setuptools
- unittest

## Project Installation

Clone or download the project.

Create a virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

Install the package:

python -m pip install -e .

## Run the Application

python -m diagnostics_tool.cli

## Generate Reports

Generate both reports:

python -m diagnostics_tool.cli --format both

Generate JSON:

python -m diagnostics_tool.cli --format json

Generate text:

python -m diagnostics_tool.cli --format text

## Use Configuration

python -m diagnostics_tool.cli --config config.json

## Run Unit Tests

python -m unittest discover -s tests -v

## Output

The application generates:

- reports/diagnostics.json
- reports/diagnostics.txt

## Author

Python Software Engineering Internship Project
