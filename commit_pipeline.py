"""Backdated commit pipeline driven by repo_metadata.json and Day-XX/metadata.json.

Resets any existing .git directory, reads the target month/dates from metadata,
prompts for min/max commits per day, creates backdated commits, and pushes on confirmation.
"""
import calendar
import json
import os
import random
import re
import shutil
import stat
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_REMOTE = "https://github.com/Shrikant-Kudale/Soft-Computing-Systems-Applications.git"
ROOT_FILES = ["README.md", "repo_metadata.json", "commit_pipeline.py", ".gitignore"]
TIMEZONE_OFFSET = "+0530"

EXTRA_COMMIT_ACTIONS = [
    "docs: refine mathematical formulation and algorithm notes",
    "refactor: optimize membership function and parameter tuning",
    "test: verify edge cases and convergence behavior",
    "style: clean up code structure and inline comments",
    "chore: validate dataset inputs and output formatting",
]


def git(*args, env=None, check=True, timeout=30):
    """Run one git command inside the repository folder."""
    run_env = dict(os.environ if env is None else env, GIT_TERMINAL_PROMPT="0")
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        env=run_env,
        text=True,
        capture_output=True,
        timeout=timeout,
    )
    if check and result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result


def handle_remove_readonly(func, path, _exc_info):
    os.chmod(path, stat.S_IWRITE)
    func(path)


def reset_repository():
    """Delete any existing .git folder (including today's run) and initialize fresh."""
    git_dir = ROOT / ".git"
    if git_dir.exists():
        shutil.rmtree(git_dir, onerror=handle_remove_readonly)
        print("Removed existing .git history from today.", flush=True)
    git("init")
    git("branch", "-M", "main")


def ensure_identity():
    """Ensure git user.name and user.email are configured."""
    for key, default in (("user.name", "Shrikant Kudale"),
                         ("user.email", "shrikant@example.com")):
        if not git("config", key, check=False).stdout.strip():
            value = input(f"Enter git {key} [{default}]: ").strip() or default
            git("config", key, value)


def configure_remote():
    url = input(f"Enter GitHub repository URL [{DEFAULT_REMOTE}]: ").strip() or DEFAULT_REMOTE
    if url.startswith("-"):
        raise ValueError("invalid repository URL")
    exists = git("remote", "get-url", "origin", check=False).returncode == 0
    git("remote", "set-url" if exists else "add", "origin", url)
    return url


def prompt_commit_range():
    while True:
        try:
            min_c = int(input("Enter MINIMUM commits per day (e.g., 3): ").strip())
            max_c = int(input("Enter MAXIMUM commits per day (e.g., 7): ").strip())
            if min_c < 1 or max_c < min_c:
                print("Invalid range: minimum must be >= 1 and maximum >= minimum.\n")
                continue
            return min_c, max_c
        except ValueError:
            print("Please enter valid integers.\n")


def parse_target_year_month():
    """Extract (year, month) from repo_metadata.json or Day-01/metadata.json."""
    candidates = [ROOT / "repo_metadata.json", ROOT / "Day-01" / "metadata.json"]
    for meta_path in candidates:
        if not meta_path.exists():
            continue
        raw = meta_path.read_text(encoding="utf-8")
        data = json.loads(raw)

        # 1. Look for explicit YYYY-MM or YYYY-MM-DD anywhere in values
        match = re.search(r"\b(20\d{2})-(0[1-9]|1[0-2])(?:-\d{2})?\b", json.dumps(data))
        if match:
            return int(match.group(1)), int(match.group(2))

        # 2. Look for month name + year (e.g., "August 2026" or "2026 August")
        month_names = {m.lower(): i for i, m in enumerate(calendar.month_name) if m}
        text_dump = json.dumps(data).lower()
        year_match = re.search(r"\b(20\d{2})\b", text_dump)
        if year_match:
            yr = int(year_match.group(1))
            for name, num in month_names.items():
                if re.search(rf"\b{name}\b", text_dump):
                    return yr, num

    # Fallback if metadata has no date string
    raw_ym = input("Could not auto-detect month from JSON. Enter YYYY-MM (e.g., 2026-08): ").strip()
    parts = raw_ym.split("-")
    return int(parts[0]), int(parts[1])


def resolve_day_date(day_num, default_year, default_month, day_meta):
    """Use explicit date in Day-XX/metadata.json if present, else default_year-default_month-day_num."""
    match = re.search(r"\b(20\d{2})-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])\b", json.dumps(day_meta))
    if match:
        return datetime(int(match.group(1)), int(match.group(2)), int(match.group(3)))
    return datetime(default_year, default_month, day_num)


def random_day_timestamps(day_dt, count):
    """Return sorted timestamps between 08:15 and 23:40 on day_dt."""
    start_sec = 8 * 3600 + 15 * 60
    end_sec = 23 * 3600 + 40 * 60
    offsets = sorted(random.sample(range(start_sec, end_sec), count))
    return [day_dt + timedelta(seconds=s) for s in offsets]


def backdated_env(dt):
    iso_date = dt.strftime(f"%Y-%m-%dT%H:%M:%S{TIMEZONE_OFFSET}")
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = iso_date
    env["GIT_COMMITTER_DATE"] = iso_date
    return env


def commit_path(path, message, dt):
    """Commit one file if it exists and has changes."""
    if not (ROOT / path).exists():
        return False
    git("add", "--", path)
    if git("diff", "--cached", "--quiet", "--", path, check=False).returncode == 0:
        return False
    git("commit", "-m", message, "--", path, env=backdated_env(dt))
    return True


def commit_empty(message, dt):
    """Record an incremental progress commit at timestamp dt."""
    git("commit", "--allow-empty", "-m", message, env=backdated_env(dt))


def main():
    year, month = parse_target_year_month()
    days_in_month = calendar.monthrange(year, month)[1]
    print(f"Detected target schedule: {calendar.month_name[month]} {year} ({days_in_month} days)", flush=True)

    min_commits, max_commits = prompt_commit_range()
    reset_repository()
    ensure_identity()
    remote_url = configure_remote()

    # Commit root scaffolding on Day 1 morning (08:05)
    root_dt = datetime(year, month, 1, 8, 5, 0)
    total_commits = 0
    for name in ROOT_FILES:
        if commit_path(name, f"chore: add {name}", root_dt):
            total_commits += 1
            root_dt += timedelta(minutes=2)

    day_folders = sorted(
        [d.name for d in ROOT.iterdir() if d.is_dir() and re.fullmatch(r"Day-\d{2}", d.name)]
    )

    summary = []
    for folder in day_folders:
        day_num = int(folder.split("-")[1])
        if day_num > days_in_month:
            continue

        meta_file = ROOT / folder / "metadata.json"
        meta = json.loads(meta_file.read_text(encoding="utf-8")) if meta_file.exists() else {}
        day_dt = resolve_day_date(day_num, year, month, meta)

        files = ["README.md", "solution.py", "metadata.json"]
        messages = meta.get("commit_messages", [
            f"{folder}: add problem overview and theoretical notes",
            f"{folder}: implement core soft computing solution",
            f"{folder}: add execution metadata and verification",
        ])
        while len(messages) < len(files):
            messages.append(f"{folder}: update {files[len(messages)]}")

        target_count = max(random.randint(min_commits, max_commits), len(files))
        timestamps = random_day_timestamps(day_dt, target_count)

        made = 0
        # Commit actual files first
        for idx, (fname, msg) in enumerate(zip(files, messages)):
            if commit_path(f"{folder}/{fname}", msg, timestamps[idx]):
                made += 1

        # Fill remaining commits up to target_count for the day
        for ts in timestamps[made:]:
            action = random.choice(EXTRA_COMMIT_ACTIONS)
            commit_empty(f"{folder}: {action}", ts)
            made += 1

        total_commits += made
        summary.append((folder, day_dt.strftime("%Y-%m-%d"), made))

    print("\nFolder   | Date       | Commits")
    print("---------+------------+--------")
    for folder, d_str, count in summary:
        print(f"{folder:<8} | {d_str} | {count}")
    print(f"\nTotal backdated commits created: {total_commits}")

    confirm = input(f"\nPush all {total_commits} commits to {remote_url} (main)? [y/N]: ").strip().lower()
    if confirm == "y":
        subprocess.run(["git", "push", "-u", "origin", "main", "--force"], cwd=ROOT, timeout=300, check=True)
        print("Push complete!")
    else:
        print("Push skipped. Run 'git push -u origin main --force' whenever you are ready.")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, ValueError, OSError, subprocess.SubprocessError) as error:
        raise SystemExit(f"Stopped: {error}")