# EduSense AI — Learning Analytics & Study Recommendations

EduSense is an academic AI/ML application that analyses student-performance data and produces structured study recommendations. The current recommender is primarily **feature-based and rule-driven**; this repository should be treated as an academic project, not a production educational platform.

## What is implemented

- FastAPI backend and Streamlit frontend.
- Student-performance data normalisation and analytics.
- Cohort-relative performance profiling.
- Configurable recommendation rules for concept building, revision and practice.
- Study-plan output with targeted questions.
- Leaderboard calculation and a debugging case study.

## Architecture

```mermaid
flowchart TD
    A[Student performance data] --> B[FastAPI backend]
    B --> C[Data normalisation]
    C --> D[Performance features]
    D --> E[Cohort-relative profile]
    E --> F[Configurable recommendation rules]
    F --> G[Study plan and analytics]
    G --> H[Streamlit frontend]
```

## Repository structure

- `backend/` — API routes, analytics and recommendation services.
- `frontend/` — Streamlit application.
- `data/` — sample data and configuration.
- `debug/` — debugging case study.
- `Dockerfile.backend`, `Dockerfile.frontend` — container build definitions.
- `render.yaml` — backend service blueprint.

## Local setup

Use Python 3.11 or a Python version supported by the pinned dependencies.

```bash
git clone https://github.com/sravan-jetangula/EduSense-AI-EdTech-Recommender-System.git
cd EduSense-AI-EdTech-Recommender-System

python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
```

Start the backend and frontend in separate terminals:

```bash
uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

```bash
streamlit run streamlit_app.py
```

- Frontend: http://localhost:8501
- API documentation: http://localhost:8000/docs
- Health endpoint: http://localhost:8000/health

## Recommendation approach

The project represents each student with performance, completion, skip-rate and speed-related features. It compares a student's feature vector with cohort statistics and applies configurable rules to produce a study plan. The repository documents the scoring and recommendation rules in the implementation and sample configuration.

## Deployment status

Deployment configuration is present for a separately hosted Streamlit frontend and FastAPI backend. **A deployment configuration is not proof that a public deployment is currently healthy.** No live URL is advertised here until both services have been smoke-tested end to end.

## Limitations

- Recommendations are driven by configured rules and engineered features; this is not a trained deep-learning recommender.
- Results depend on the quality and representativeness of the supplied dataset.
- Sample data is for demonstration and must not be interpreted as real student records.
- Authentication, production data governance, monitoring and operational controls are outside the current project scope.
- No UI screenshots are committed yet; add real captures after a verified local or hosted run.

## Author

Sravan Kumar Jetangula
