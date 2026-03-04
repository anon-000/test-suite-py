"""
Shared pytest fixtures and hooks available to all test modules.
"""

import os
from datetime import datetime

import pytest

from config.config import BASE_URL
from utils.api_client import APIClient
from api.posts_api import PostsAPI

# ── Directory for persisted test results ────────────────────
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "test_results")


# ── Fixtures ────────────────────────────────────────────────
@pytest.fixture(scope="session")
def api():
    """Session-scoped Posts API — reuses one TCP connection for speed."""
    client = APIClient(base_url=BASE_URL)
    return PostsAPI(client)


@pytest.fixture
def sample_post():
    """Sample payload used by create / update tests."""
    return {
        "title": "Test Post Title",
        "body": "This is a test post body for validation.",
        "userId": 1,
    }


# ── Hooks — collect results & write report file ────────────
def pytest_configure(config):
    """Initialise a list to accumulate test results."""
    config._results = []


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture the outcome of each test phase (setup → call → teardown)."""
    outcome = yield
    report = outcome.get_result()

    # We only care about the actual test execution ("call") phase,
    # unless setup/teardown itself errors out.
    if report.when == "call" or (report.when != "call" and report.failed):
        duration = f"{report.duration:.4f}s"
        status = report.outcome.upper()  # PASSED / FAILED / SKIPPED
        item.config._results.append(
            {
                "name": item.nodeid,
                "status": status,
                "duration": duration,
            }
        )


def pytest_sessionfinish(session, exitstatus):
    """Write collected results to a timestamped text file."""
    results = session.config._results
    if not results:
        return

    os.makedirs(RESULTS_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filepath = os.path.join(RESULTS_DIR, f"{timestamp}.txt")

    # ── Compute column widths ───────────────────────────────
    headers = ("No.", "Test Name", "Status", "Duration")
    rows = [
        (str(i + 1), r["name"], r["status"], r["duration"])
        for i, r in enumerate(results)
    ]

    col_widths = [len(h) for h in headers]
    for row in rows:
        for idx, cell in enumerate(row):
            col_widths[idx] = max(col_widths[idx], len(cell))

    # ── Build table ─────────────────────────────────────────
    def fmt_row(cells):
        return "| " + " | ".join(c.ljust(col_widths[i]) for i, c in enumerate(cells)) + " |"

    separator = "+-" + "-+-".join("-" * w for w in col_widths) + "-+"

    passed = sum(1 for r in results if r["status"] == "PASSED")
    failed = sum(1 for r in results if r["status"] == "FAILED")
    skipped = sum(1 for r in results if r["status"] == "SKIPPED")
    total = len(results)

    lines = [
        f"Test Run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Total: {total}  |  Passed: {passed}  |  Failed: {failed}  |  Skipped: {skipped}",
        "",
        separator,
        fmt_row(headers),
        separator,
    ]
    for row in rows:
        lines.append(fmt_row(row))
    lines.append(separator)
    lines.append("")

    with open(filepath, "w") as f:
        f.write("\n".join(lines))
