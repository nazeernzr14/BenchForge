# BenchForge AI

Automated Coding Task Factory for evaluating AI coding agents.

## Objective

BenchForge AI is being developed to generate five distinct feature-development benchmark tasks from an approved open-source repository. Each task is intended to include:

- A clear feature instruction
- A reference implementation
- Feature and regression tests
- A Docker execution environment
- Harbor task metadata

## Current prototype status

The current working prototype includes:

- Git repository inspection
- Pinned commit and release-tag verification
- Clean working-tree verification
- Automated baseline test execution

The baseline has been verified locally against **pallets/click 8.5.1**:

- Base commit: `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`
- Result: 2,434 passed, 24 skipped, 31,000 deselected, 1 xfailed

AI task generation, reference-solution generation, test authoring, Harbor packaging, NOP/Oracle validation, and the dashboard are planned development stages. They are not represented as completed features yet.

## Technology

- Python 3.12+
- Git
- Docker
- Harbor 0.25.x
- pytest

## Local setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the BenchForge package:

```bash
python -m pip install -e .
```

Clone the approved Click source repository:

```bash
mkdir -p workspace
git clone https://github.com/pallets/click.git workspace/click
git -C workspace/click checkout 8.5.1
```

Install Click and its test runner in the active environment:

```bash
python -m pip install -e ./workspace/click pytest
```

Run repository inspection:

```bash
benchforge inspect --repo workspace/click
```

Run baseline verification:

```bash
benchforge verify
```

The verification command checks the configured commit, release tag, clean working tree, and baseline test result.

## Configuration

The selected source repository and pinned base commit are recorded in `benchforge.toml`.

Do not commit API keys, access tokens, or other secrets.
