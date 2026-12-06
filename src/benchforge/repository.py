import subprocess
from pathlib import Path


def git_command(repo_path, *args):
    result = subprocess.run(
        ["git", *args],
        cwd=repo_path,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.strip()


def inspect_repository(repo_path):
    repo = Path(repo_path).resolve()

    if not (repo / ".git").exists():
        raise ValueError(f"Not a Git repository: {repo}")

    remote = git_command(repo, "remote", "get-url", "origin")
    commit = git_command(repo, "rev-parse", "HEAD")

    tag_result = subprocess.run(
        ["git", "describe", "--tags", "--exact-match", "HEAD"],
        cwd=repo,
        capture_output=True,
        text=True,
    )

    tag = tag_result.stdout.strip() if tag_result.returncode == 0 else None
    status = git_command(repo, "status", "--porcelain")

    return {
        "repository": repo.name,
        "path": str(repo),
        "remote_url": remote,
        "base_commit": commit,
        "release_tag": tag,
        "clean_working_tree": not bool(status),
    }
