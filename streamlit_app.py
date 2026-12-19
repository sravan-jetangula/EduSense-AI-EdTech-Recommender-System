"""Root entry point for Streamlit Community Cloud.

The Cloud app is currently configured to launch streamlit_app.py.
Keep the actual UI in frontend/app.py and delegate execution here.
"""

from pathlib import Path
import runpy

APP_FILE = Path(__file__).resolve().parent / "frontend" / "app.py"

if not APP_FILE.is_file():
    raise FileNotFoundError(
        f"EduSense AI frontend entry point was not found: {APP_FILE}"
    )

runpy.run_path(str(APP_FILE), run_name="__main__")
