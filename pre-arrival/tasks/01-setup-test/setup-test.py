#!/usr/bin/env python
"""SICSS setup test.

Confirms the local environment is wired up correctly and writes a plain-text
report describing the setup to ``participants-output/<your-github-handle>.txt``.

This script must be run through uv, passing your GitHub handle as ``--output``:

    uv run python pre-arrival/tasks/01-setup-test/setup-test.py --output your-github-handle

It stops with an error message if it was not launched by uv, since uv is how
the course manages Python and dependencies.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import os
import platform
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

# Reports are written next to this script so the path is stable no matter where
# the participant runs it from. Each participant names their file after their
# GitHub handle so we can check who has completed the setup.
OUTPUT_DIR = Path(__file__).resolve().parent / "participants-output"

# Python packages the course environment should provide (declared in
# pyproject.toml and installed by `uv sync`). Any that fail to import are
# reported as a failure, since it means the environment isn't fully set up.
CORE_LIBRARIES = [
    "numpy",
    "pandas",
    "polars",
    "matplotlib",
    "requests",
    "jupyter",
]


def require_uv() -> str:
    """Return the uv binary path, or exit with a message if not run under ``uv``.

    ``uv run`` exports ``UV`` (the path to the uv executable) into the child
    environment; a plain ``python`` invocation does not.
    """
    uv_binary = os.environ.get("UV")
    if not uv_binary:
        # Exit cleanly (no traceback) so a beginner sees just the guidance.
        sys.exit(
            "Error: this setup test must be run through uv.\n"
            "Re-run it with:\n"
            "    uv run python pre-arrival/tasks/01-setup-test/setup-test.py --output your-github-handle\n"
            "If uv is not installed, see pre-arrival/getting-started/03-install-uv-python.md."
        )
    return uv_binary


def run_command(*cmd: str) -> tuple[bool, int | None, str]:
    """Run ``cmd`` and return (found, returncode, trimmed_output).

    ``found`` is False when the executable is not on PATH; ``returncode`` is
    None when the command was found but could not be executed.
    """
    if shutil.which(cmd[0]) is None:
        return False, None, "not found"
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
    except (OSError, subprocess.SubprocessError) as exc:
        return True, None, f"error: {exc}"
    return True, result.returncode, (result.stdout or result.stderr).strip() or "unknown"


def command_output(*cmd: str) -> str:
    """Return trimmed stdout/stderr of ``cmd``, or a marker if unavailable."""
    return run_command(*cmd)[2]


def find_on_path(name: str) -> list[Path]:
    """Return every executable named ``name`` on PATH, in PATH order.

    Unlike ``shutil.which``, this returns all matches, so the report can show
    e.g. both VS Code's integrated-terminal CLI and the system install.
    """
    matches: list[Path] = []
    for entry in os.environ.get("PATH", "").split(os.pathsep):
        candidate = Path(entry) / name if entry else None
        if candidate and candidate.is_file() and os.access(candidate, os.X_OK):
            matches.append(candidate)
    return matches


def validate_handle(raw: str) -> tuple[str, list[str]]:
    """Normalize the ``--output`` value to a filename-safe GitHub handle.

    Strips any directory prefix and a trailing ``.txt``, lowercases it, and
    sanity-checks the result against GitHub's handle rules. Returns
    (handle, warnings); exits with a clear message if the value is empty.
    """
    handle = Path(raw).name.removesuffix(".txt").strip()
    if not handle:
        sys.exit(
            "Error: --output must be your GitHub handle, "
            "e.g. --output your-github-handle."
        )
    warnings: list[str] = []
    lowered = handle.lower()
    if lowered != handle:
        warnings.append(f"normalized handle to lowercase: '{handle}' -> '{lowered}'.")
    if len(lowered) > 39 or not re.fullmatch(r"[a-z0-9](?:-?[a-z0-9])*", lowered):
        warnings.append(
            f"'{lowered}' does not look like a valid GitHub handle "
            "(letters, digits, and single hyphens; 39 characters max). "
            "Writing the report anyway - please double-check the name."
        )
    return lowered, warnings


def check_imports(libraries: list[str]) -> list[tuple[str, bool, str]]:
    """Try importing each library; return (name, ok, detail) for each."""
    results: list[tuple[str, bool, str]] = []
    for name in libraries:
        try:
            __import__(name)
        except Exception as exc:  # report any import failure, not just ImportError
            results.append((name, False, f"missing ({exc.__class__.__name__})"))
        else:
            try:
                version = importlib.metadata.version(name)
            except importlib.metadata.PackageNotFoundError:
                version = "unknown"
            results.append((name, True, f"ok ({version})"))
    return results


def gather_report(
    uv_binary: str, imports: list[tuple[str, bool, str]]
) -> tuple[str, list[str], list[str]]:
    """Build the report and collect (warnings, errors) about the setup.

    ``errors`` mean the environment is not ready (a missing tool or library);
    ``warnings`` are worth fixing but don't block the setup test itself (e.g. a
    Git identity that isn't configured yet).
    """
    now = datetime.now(timezone.utc).astimezone()
    lines: list[str] = []
    warnings: list[str] = []
    errors: list[str] = []

    def section(title: str) -> None:
        lines.append("")
        lines.append(title)
        lines.append("-" * len(title))

    title = "SICSS - setup test report"
    lines.append(title)
    lines.append("=" * len(title))
    lines.append(f"Generated: {now.isoformat(timespec='seconds')}")

    section("Platform")
    lines.append(f"system:   {platform.system()} {platform.release()}")
    lines.append(f"platform: {platform.platform()}")
    lines.append(f"machine:  {platform.machine()}")

    section("Git")
    git_found, _, git_version = run_command("git", "--version")
    _, name_rc, git_name = run_command("git", "config", "--get", "user.name")
    _, email_rc, git_email = run_command("git", "config", "--get", "user.email")
    # Ask about the repo this script lives in (-C), not the current directory,
    # so the report is accurate even when run from outside the clone.
    repo_dir = str(OUTPUT_DIR.parent)
    _, remote_rc, git_remote = run_command("git", "-C", repo_dir, "remote", "get-url", "origin")
    _, branch_rc, git_branch = run_command("git", "-C", repo_dir, "branch", "--show-current")
    lines.append(f"version:    {git_version}")
    lines.append(f"user.name:  {git_name if name_rc == 0 else '(not set)'}")
    lines.append(f"user.email: {git_email if email_rc == 0 else '(not set)'}")
    lines.append(f"repository: {git_remote if remote_rc == 0 else '(not a git clone)'}")
    lines.append(f"branch:     {git_branch if branch_rc == 0 else '(unknown)'}")
    if not git_found:
        errors.append(
            "Git is not installed - see pre-arrival/getting-started/01-install-git.md."
        )
    else:
        if name_rc != 0:
            warnings.append(
                'Git user.name is not set - run: git config --global user.name "Your Name"'
            )
        if email_rc != 0:
            warnings.append(
                'Git user.email is not set - run: git config --global user.email "you@example.com"'
            )

    section("gh (GitHub CLI)")
    gh_found, _, gh_version = run_command("gh", "--version")
    lines.append(f"version: {gh_version.splitlines()[0]}")
    _, auth_rc, gh_auth = run_command("gh", "auth", "status")
    lines.append("auth status:")
    for status_line in gh_auth.splitlines():
        # Drop the token line so a secret can never land in a committed report,
        # even if a future gh changes its default masking. Scopes are kept.
        if status_line.strip().startswith("- Token:"):
            continue
        lines.append(f"  {status_line}")
    if not gh_found:
        errors.append(
            "gh (GitHub CLI) is not installed - "
            "see pre-arrival/getting-started/02-install-github-cli.md."
        )
    elif auth_rc != 0:
        warnings.append("gh is not authenticated - run: gh auth login")

    section("uv")
    lines.append(f"binary:  {uv_binary}")
    lines.append(f"version: {command_output(uv_binary, '--version')}")

    section("Python")
    lines.append(f"version:        {sys.version.splitlines()[0]}")
    lines.append(f"implementation: {platform.python_implementation()}")
    lines.append(f"executable:     {sys.executable}")
    lines.append(f"prefix:         {sys.prefix}")
    lines.append(f"virtual_env:    {os.environ.get('VIRTUAL_ENV', '(none)')}")

    section("Core libraries")
    for name, _, detail in imports:
        lines.append(f"{name:<12} {detail}")
    missing = [name for name, ok, _ in imports if not ok]
    if missing:
        noun = "library" if len(missing) == 1 else "libraries"
        errors.append(
            f"{len(missing)} core {noun} not installed: {', '.join(missing)}. "
            "Run `uv sync`, then re-run this test."
        )

    section("VS Code")
    code_matches = find_on_path("code")
    if code_matches:
        lines.append(f"version: {command_output('code', '--version').splitlines()[0]}")
        lines.append("code on PATH:")
        for match in code_matches:
            # A symlink's target isn't recoverable from the path alone (e.g. the
            # macOS /usr/local/bin/code -> .app bundle link), so show it.
            suffix = f" -> {os.path.realpath(match)}" if match.is_symlink() else ""
            lines.append(f"  {match}{suffix}")
    else:
        lines.append("code: not found on PATH")
        warnings.append(
            "VS Code's `code` command was not found on PATH - "
            "see pre-arrival/getting-started/04-install-vscode.md."
        )

    lines.append("")
    return "\n".join(lines), warnings, errors


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        required=True,
        help=(
            "Your GitHub handle. The report is saved to "
            "participants-output/<handle>.txt so we can check who has completed "
            "the setup."
        ),
    )
    return parser.parse_args(argv)


def main() -> int:
    # Check uv before parsing args so someone running plain `python setup-test.py`
    # (no uv, and often no --output) sees the uv guidance, not an argparse error.
    uv_binary = require_uv()
    args = parse_args()
    handle, handle_warnings = validate_handle(args.output)
    imports = check_imports(CORE_LIBRARIES)
    report, warnings, errors = gather_report(uv_binary, imports)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    report_path = OUTPUT_DIR / f"{handle}.txt"
    report_path.write_text(report, encoding="utf-8")

    print(report)
    print(f"Report written to {report_path.resolve()}")

    for message in handle_warnings + warnings:
        print(f"\nWarning: {message}")

    if errors:
        print("\nSetup incomplete - fix the following and re-run this test:")
        for message in errors:
            print(f"  - {message}")
        return 1

    print("\nAll set!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
