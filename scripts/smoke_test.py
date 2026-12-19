"""Fast deployment smoke test for EduSense AI.

Checks backend imports, bundled datasets, API service functions, recommendation
generation, and an actual Streamlit server startup without relying on Render.
"""

from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))

from backend.main import (  # noqa: E402
    _do_analyze,
    _do_recommend,
    health,
    leaderboard,
    list_students,
    root,
)

# Backend import loads all three JSON datasets. These assertions verify that
# startup completed and that the expected API data is available.
health_data = health()
root_data = root()
students = list_students()
rankings = leaderboard()

assert health_data["status"] == "ok", health_data
assert root_data["students"] == len(students) > 0, root_data
assert root_data["questions"] > 0, root_data
assert len(rankings) == len(students), "Leaderboard does not cover all students"

for item in students:
    student_id = item["student_id"]
    analysis = _do_analyze(student_id)
    plan = _do_recommend(student_id)
    assert analysis["student_id"] == student_id
    assert "overall_score" in analysis
    assert plan["student_id"] == student_id
    assert isinstance(plan.get("steps"), list)
    for step in plan["steps"]:
        assert "dost_type" in step and "question_ids" in step

# Boot the real Streamlit entry point against an intentionally unavailable
# local API. This verifies the UI process starts independently of Render.
env = os.environ.copy()
env["API_BASE_URL"] = "http://127.0.0.1:9"
port = "8765"
process = subprocess.Popen(
    [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        "streamlit_app.py",
        "--server.headless=true",
        f"--server.port={port}",
        "--server.address=127.0.0.1",
        "--browser.gatherUsageStats=false",
    ],
    cwd=ROOT,
    env=env,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.STDOUT,
)

try:
    health_url = f"http://127.0.0.1:{port}/_stcore/health"
    deadline = time.time() + 60
    started = False
    while time.time() < deadline:
        if process.poll() is not None:
            raise RuntimeError(
                f"Streamlit exited before becoming healthy (exit={process.returncode})"
            )
        try:
            with urlopen(health_url, timeout=2) as response:
                if response.status == 200:
                    started = True
                    break
        except (URLError, TimeoutError, OSError):
            time.sleep(1)
    assert started, "Streamlit did not become healthy within 60 seconds"
finally:
    process.terminate()
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait(timeout=5)

print(
    "EduSense AI smoke test passed: "
    f"{len(students)} students, {root_data['questions']} questions, "
    "all recommendations generated, Streamlit server healthy."
)
