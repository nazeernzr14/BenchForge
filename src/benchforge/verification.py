import subprocess
import sys
import tomllib
from pathlib import Path

from benchforge.repository import inspect_repository


def verify_baseline(config_path="benchforge.toml"):
    config_file = Path(config_path).resolve()
    project_root = config_file.parent

    config = tomllib.loads(config_file.read_text(encoding="utf-8"))
    source = config["source_repository"]

    repo_path = (project_root / source["local_path"]).resolve()
    inspection = inspect_repository(repo_path)

    expected_commit = source["base_commit"]
    commit_matches = inspection["base_commit"] == expected_commit
    clean = inspection["clean_working_tree"]
    tag_matches = inspection["release_tag"] == source["release_tag"]

    result = {
        "repository": inspection["repository"],
        "expected_commit": expected_commit,
        "actual_commit": inspection["base_commit"],
        "commit_matches": commit_matches,
        "release_tag_matches": tag_matches,
        "clean_working_tree": clean,
        "tests_run": False,
        "tests_passed": False,
        "test_output": "",
    }

    if commit_matches and clean and tag_matches:
        command = [
            sys.executable if item == "{python}" else item
            for item in source["test_command"]
        ]

        test_result = subprocess.run(
            command,
            cwd=repo_path,
            capture_output=True,
            text=True,
            check=False,
        )

        result["tests_run"] = True
        result["tests_passed"] = test_result.returncode == 0
        result["test_return_code"] = test_result.returncode
        result["test_output"] = (
            test_result.stdout + test_result.stderr
        )[-4000:].strip()

    result["verified"] = (
        commit_matches
        and tag_matches
        and clean
        and result["tests_passed"]
    )

    return result
