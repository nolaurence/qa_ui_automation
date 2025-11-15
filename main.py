import os
import sys
import argparse

from dotenv import load_dotenv
import pytest


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run selected pytest suites conveniently."
    )
    parser.add_argument(
        "--suite",
        choices=["all", "login", "general", "mock"],
        default="all",
        help="Predefined test suite to run",
    )
    parser.add_argument(
        "-k",
        dest="keyword",
        default=None,
        help="Only run tests which match the given substring expression (pytest -k)",
    )
    parser.add_argument(
        "--browser",
        choices=["chrome", "firefox"],
        default=os.environ.get("BROWSER", "chrome"),
        help="Override browser type (sets env BROWSER)",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser in headless mode (sets env HEADLESS=true)",
    )
    parser.add_argument(
        "--env-file",
        default=None,
        help="Path to a .env file to load before running",
    )
    return parser.parse_args()


def build_pytest_targets(suite: str) -> list[str]:
    if suite == "login":
        return ["tests/test_login.py"]
    if suite == "general":
        return ["tests/test_general_interview.py"]
    if suite == "mock":
        return ["tests/test_mock_interview.py"]
    return ["tests"]


def main() -> int:
    args = parse_args()

    # Load env (root .env first, then optional override file)
    load_dotenv()  # root .env if present
    if args.env_file:
        load_dotenv(args.env_file, override=True)

    # Export runtime overrides
    os.environ["BROWSER"] = args.browser
    if args.headless:
        os.environ["HEADLESS"] = "true"

    # Assemble pytest args
    pytest_args: list[str] = []
    pytest_args.extend(build_pytest_targets(args.suite))
    if args.keyword:
        pytest_args.extend(["-k", args.keyword])

    # Better stdout for CI/local
    if sys.stdout.isatty():
        pytest_args.append("-v")

    return pytest.main(pytest_args)


if __name__ == "__main__":
    raise SystemExit(main())
