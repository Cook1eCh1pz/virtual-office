from crewai.tools import tool
from config.settings import get_output_dir
import subprocess


def _run_cmd(*args: str) -> str:
    result = subprocess.run(
        list(args),
        cwd=str(get_output_dir()),
        capture_output=True,
        text=True,
        timeout=60,
    )
    return result.stdout + result.stderr


@tool("github_create_repo")
def github_create_repo(name: str, description: str, private: bool = True) -> str:
    """Create a new private GitHub repository and set it as the remote origin."""
    result = _run_cmd(
        "gh", "repo", "create", name,
        "--private",
        "--description", description,
        "--source", ".",
        "--push",
    )
    return result


@tool("github_push")
def github_push(branch: str = "main") -> str:
    """Push committed changes to GitHub."""
    return _run_cmd("git", "push", "-u", "origin", branch)


@tool("github_pull")
def github_pull(branch: str = "main") -> str:
    """Pull latest changes from GitHub."""
    return _run_cmd("git", "pull", "origin", branch)


@tool("github_create_branch")
def github_create_branch(branch_name: str) -> str:
    """Create and switch to a new git branch."""
    result = _run_cmd("git", "checkout", "-b", branch_name)
    return result or f"Created and switched to branch: {branch_name}"


@tool("github_create_pr")
def github_create_pr(title: str, body: str, base: str = "main") -> str:
    """Create a pull request on GitHub."""
    return _run_cmd("gh", "pr", "create", "--title", title, "--body", body, "--base", base)


@tool("github_list_issues")
def github_list_issues(state: str = "open") -> str:
    """List GitHub issues for the repository."""
    return _run_cmd("gh", "issue", "list", "--state", state)


@tool("github_create_issue")
def github_create_issue(title: str, body: str, labels: str = "") -> str:
    """Create a new GitHub issue."""
    args = ["gh", "issue", "create", "--title", title, "--body", body]
    if labels:
        args.extend(["--label", labels])
    return _run_cmd(*args)


@tool("github_close_issue")
def github_close_issue(issue_number: int, comment: str = "") -> str:
    """Close a GitHub issue, optionally with a comment."""
    if comment:
        _run_cmd("gh", "issue", "comment", str(issue_number), "--body", comment)
    return _run_cmd("gh", "issue", "close", str(issue_number))


@tool("github_view_issue")
def github_view_issue(issue_number: int) -> str:
    """View details of a specific GitHub issue."""
    return _run_cmd("gh", "issue", "view", str(issue_number))


@tool("github_merge_pr")
def github_merge_pr(pr_number: int, method: str = "squash") -> str:
    """Merge a pull request. Method can be: merge, squash, or rebase."""
    return _run_cmd("gh", "pr", "merge", str(pr_number), f"--{method}", "--delete-branch")
