"""Read-only MCP tools for reviewing the current Git working-tree diff."""

from pathlib import Path
import subprocess

from mcp.server.fastmcp import FastMCP

SERVER = FastMCP("local-pr-review")
PROJECT_DIR = Path(__file__).resolve().parent
MAX_DIFF_CHARS = 30_000
MAX_FILE_CHARS = 20_000


def _git(*args: str) -> str:
    """Run a fixed Git subcommand without invoking a shell."""
    result = subprocess.run(
        ["git", "-C", str(PROJECT_DIR), *args],
        check=False,
        capture_output=True,
        text=True,
        timeout=15,
    )
    if result.returncode:
        message = result.stderr.strip() or "Git command failed."
        raise RuntimeError(message)
    return result.stdout


@SERVER.tool()
def get_review_diff() -> str:
    """Return the tracked, uncommitted diff for review (staged and unstaged)."""
    diff = _git("diff", "--no-ext-diff", "--unified=3", "HEAD", "--")
    if not diff:
        return "No tracked working-tree changes to review. Untracked files are omitted."
    if len(diff) > MAX_DIFF_CHARS:
        return (
            diff[:MAX_DIFF_CHARS]
            + "\n\n[Diff truncated. Review a smaller change set for full context.]"
        )
    return diff


@SERVER.tool()
def list_changed_files() -> str:
    """List tracked files changed from HEAD in the current working tree."""
    names = _git("diff", "--name-only", "HEAD", "--")
    return names or "No tracked working-tree changes. Untracked files are omitted."


@SERVER.tool()
def read_changed_file(path: str) -> str:
    """Read a tracked changed file for review; paths must be repo-relative."""
    candidate = (PROJECT_DIR / path).resolve()
    try:
        relative_path = candidate.relative_to(PROJECT_DIR).as_posix()
    except ValueError as error:
        raise ValueError("Path must stay inside the demo repository.") from error

    changed = set(_git("diff", "--name-only", "HEAD", "--").splitlines())
    if relative_path not in changed:
        raise ValueError("Only tracked files changed from HEAD can be read.")

    contents = candidate.read_text(encoding="utf-8")
    if len(contents) > MAX_FILE_CHARS:
        return contents[:MAX_FILE_CHARS] + "\n\n[File truncated.]"
    return contents


if __name__ == "__main__":
    SERVER.run(transport="stdio")
