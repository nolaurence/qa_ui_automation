#!/usr/bin/env python3
"""Long running scheduler that executes the test suite every 30 minutes.

It runs pytest with Allure reporting, keeps each run's artifacts in
timestamped folders, and posts the result to Slack via an incoming webhook.
By default the start times align to wall-clock boundaries (e.g. 11:00, 11:30).

Environment variables:
    SLACK_WEBHOOK_URL        Incoming webhook for Slack notifications (required).
    SCHEDULE_INTERVAL_MINUTES  Interval between runs (defaults to 30).
    ALLURE_SCHEDULE_ROOT     Optional override for where run artifacts are stored.
    PYTEST_ARGS              Extra arguments passed to pytest.
    ALIGN_TO_CLOCK           Toggle alignment to wall-clock boundaries (default: true).
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional
from urllib.error import URLError
from urllib.request import Request, urlopen
import ssl

from dotenv import load_dotenv

try:
    import certifi
except ImportError:  # pragma: no cover - optional dependency
    certifi = None  # type: ignore


ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_RUN_ROOT = ROOT_DIR / "artifacts" / "scheduled_runs"

load_dotenv(ROOT_DIR / ".env")


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )


def build_run_directories(run_root: Path, timestamp: str) -> tuple[Path, Path, Path]:
    run_dir = run_root / timestamp
    results_dir = run_dir / "allure-results"
    report_dir = run_dir / "allure-report"
    for directory in (results_dir, report_dir):
        directory.mkdir(parents=True, exist_ok=True)
    return run_dir, results_dir, report_dir


def run_pytest(results_dir: Path, extra_args: Optional[str]) -> subprocess.CompletedProcess[str]:
    cmd = [sys.executable, "-m", "pytest", f"--alluredir={results_dir}", "-v"]
    if extra_args:
        cmd.extend(extra_args.split())
    logging.info("Running pytest: %s", " ".join(cmd))
    return subprocess.run(
        cmd,
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def locate_allure_binary() -> Optional[str]:
    allure_path = os.getenv("ALLURE_PATH")
    if allure_path and Path(allure_path).exists():
        return allure_path
    return shutil.which("allure")


def generate_allure_report(results_dir: Path, report_dir: Path) -> subprocess.CompletedProcess[str]:
    allure_binary = locate_allure_binary()
    if allure_binary:
        if os.name == "nt":
            cmd: list[str] = ["cmd", "/c", allure_binary, "generate", str(results_dir), "-o", str(report_dir), "--clean"]
        else:
            cmd = [allure_binary, "generate", str(results_dir), "-o", str(report_dir), "--clean"]
    else:
        cmd = [sys.executable, "-m", "allure", "generate", str(results_dir), "-o", str(report_dir), "--clean"]
        if os.name == "nt":
            cmd.insert(0, "/c")
            cmd.insert(0, "cmd")
    logging.info("Generating Allure report: %s", " ".join(cmd))
    return subprocess.run(
        cmd,
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def save_process_output(run_dir: Path, name: str, process: subprocess.CompletedProcess[str]) -> None:
    log_file = run_dir / f"{name}.log"
    combined_output = [
        "# Command:",
        process.args if isinstance(process.args, str) else " ".join(process.args),
        "\n# STDOUT:\n",
        process.stdout or "",
        "\n# STDERR:\n",
        process.stderr or "",
    ]
    log_file.write_text("".join(combined_output), encoding="utf-8")


def extract_pytest_summary(stdout: Optional[str]) -> Optional[str]:
    if not stdout:
        return None
    lines = [line.strip() for line in stdout.splitlines() if line.strip()]
    for line in reversed(lines):
        if line.startswith("=") and " in " in line:
            return line.strip("= ").strip()
    return None


def send_slack_message(webhook_url: str, message: str) -> None:
    payload = json.dumps({"text": message}).encode("utf-8")
    request = Request(
        webhook_url,
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    context: Optional[ssl.SSLContext] = None
    if certifi is not None:
        context = ssl.create_default_context(cafile=certifi.where())
    urlopen_kwargs = {"context": context} if context is not None else {}
    with urlopen(request, **urlopen_kwargs) as response:  # type: ignore[arg-type]
        if response.status != 200:
            logging.warning("Slack webhook returned status %s", response.status)


def notify_slack(webhook_url: Optional[str], success: bool, summary: Optional[str]) -> None:
    if not webhook_url:
        logging.warning("SLACK_WEBHOOK_URL is not set; skipping Slack notification.")
        return

    status_emoji = ":white_check_mark:" if success else ":x:"
    status_text = "passed" if success else "failed"

    lines = [
        f"{status_emoji} Scheduled test run {status_text}.",
    ]
    if summary:
        lines.insert(1, f"• Summary: {summary}")

    try:
        send_slack_message(webhook_url, "\n".join(lines))
    except URLError as url_err:
        logging.error("Failed to reach Slack webhook: %s", url_err)
    except Exception as exc:
        logging.exception("Unexpected error sending Slack notification: %s", exc)


def run_once(run_root: Path, extra_pytest_args: Optional[str]) -> None:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    logging.info("Starting scheduled test run at %s", timestamp)
    run_dir, results_dir, report_dir = build_run_directories(run_root, timestamp)

    pytest_process = run_pytest(results_dir, extra_pytest_args)
    save_process_output(run_dir, "pytest", pytest_process)

    summary = extract_pytest_summary(pytest_process.stdout)
    success = pytest_process.returncode == 0

    allure_process = generate_allure_report(results_dir, report_dir)
    save_process_output(run_dir, "allure", allure_process)
    if allure_process.returncode != 0:
        logging.error("Allure report generation failed. See %s for details.", run_dir / "allure.log")

    webhook_url = os.getenv("SLACK_WEBHOOK_URL")
    notify_slack(webhook_url, success, summary)


def parse_bool_env(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def next_aligned_run_time(now: datetime, interval_minutes: int) -> datetime:
    aligned = now.replace(second=0, microsecond=0)
    if aligned.minute % interval_minutes == 0 and now.second == 0 and now.microsecond == 0:
        return aligned

    minute_block = (aligned.minute // interval_minutes) * interval_minutes
    candidate = aligned.replace(minute=minute_block)
    if candidate <= aligned:
        candidate += timedelta(minutes=interval_minutes)
    return candidate


def scheduler_loop(run_root: Path, interval_minutes: int, extra_pytest_args: Optional[str], align_to_clock: bool) -> None:
    logging.info(
        "Scheduler started; interval=%s minutes, run root=%s, align_to_clock=%s",
        interval_minutes,
        run_root,
        align_to_clock,
    )
    next_run: Optional[datetime] = None
    while True:
        if align_to_clock:
            now = datetime.now()
            if next_run is None:
                next_run = next_aligned_run_time(now, interval_minutes)
            if now < next_run:
                sleep_seconds = (next_run - now).total_seconds()
                logging.info(
                    "Next aligned run scheduled at %s (sleeping %.1fs)",
                    next_run.strftime("%Y-%m-%d %H:%M:%S"),
                    sleep_seconds,
                )
                time.sleep(sleep_seconds)
                continue
        start = time.monotonic()
        try:
            run_once(run_root, extra_pytest_args)
        except Exception as exc:  # pylint: disable=broad-except
            logging.exception("Unexpected error during scheduled run: %s", exc)
            webhook_url = os.getenv("SLACK_WEBHOOK_URL")
            notify_slack(
                webhook_url,
                success=False,
                summary="Scheduler encountered an unexpected exception.",
            )
        if align_to_clock:
            next_run = next_aligned_run_time(datetime.now(), interval_minutes)
            logging.info(
                "Run completed in %.1fs; next aligned run at %s",
                time.monotonic() - start,
                next_run.strftime("%Y-%m-%d %H:%M:%S"),
            )
        else:
            elapsed = time.monotonic() - start
            sleep_seconds = max(0, interval_minutes * 60 - int(elapsed))
            logging.info("Run completed in %.1fs; sleeping for %s seconds", elapsed, sleep_seconds)
            time.sleep(sleep_seconds)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run pytest with Allure every 30 minutes and notify Slack.")
    parser.add_argument(
        "--interval-minutes",
        type=int,
        default=int(os.getenv("SCHEDULE_INTERVAL_MINUTES", "30")),
        help="Interval between test executions in minutes (default: %(default)s).",
    )
    parser.add_argument(
        "--once",
        action="store_true",
        help="Run the tests a single time and exit.",
    )
    parser.add_argument(
        "--run-root",
        type=Path,
        default=Path(os.getenv("ALLURE_SCHEDULE_ROOT", DEFAULT_RUN_ROOT)),
        help="Directory where timestamped run artifacts are stored.",
    )
    parser.add_argument(
        "--pytest-args",
        default=os.getenv("PYTEST_ARGS"),
        help="Extra arguments appended to the pytest command.",
    )
    align_default = parse_bool_env("ALIGN_TO_CLOCK", True)
    parser.add_argument(
        "--align-clock",
        dest="align_clock",
        action="store_true",
        default=align_default,
        help="Align runs to wall-clock boundaries (default: %(default)s; env: ALIGN_TO_CLOCK).",
    )
    parser.add_argument(
        "--no-align-clock",
        dest="align_clock",
        action="store_false",
        help="Disable wall-clock alignment and simply sleep the interval after each run.",
    )
    return parser.parse_args()


def main() -> None:
    configure_logging()
    args = parse_args()
    args.run_root.mkdir(parents=True, exist_ok=True)
    if args.once:
        run_once(args.run_root, args.pytest_args)
    else:
        logging.info("Press Ctrl+C to stop the scheduler.")
        try:
            scheduler_loop(args.run_root, args.interval_minutes, args.pytest_args, args.align_clock)
        except KeyboardInterrupt:
            logging.info("Scheduler stopped by user.")


if __name__ == "__main__":
    main()
