# SEO Content Generation Agent

A backend service that generates SEO-optimized articles using an agentic approach. It analyzes SERP data to create structured, high-quality content.

## Features

- **SERP Analysis**: Mocks fetching top search results to understand the competitive landscape.
- **Content Generation**: Uses a (mock) LLM to generate structured outlines and full articles.
- **Job Management**: Asynchronous job processing with status tracking (Pending, Running, Completed, Failed).
- **SEO Optimization**: Includes metadata, keyword usage, and internal/external linking suggestions.
- **Persistence**: Uses SQLite to store job status and results.

## Requirements

- Python 3.8+
- FastAPI
- SQLAlchemy
- Pydantic

## Installation

1. Clone the repository.
2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Start the server:
   ```bash
   uvicorn app.main:app --reload
   ```

2. Submit a job:
   ```bash
   curl -X POST "http://localhost:8000/api/v1/articles" \
     -H "Content-Type: application/json" \
     -d '{"topic": "remote work productivity", "target_word_count": 1500}'
   ```

3. Check job status (replace `{job_id}` with the ID returned from step 2):
   ```bash
   curl "http://localhost:8000/api/v1/jobs/{job_id}"
   ```

## Testing

Run the test suite:
```bash
pytest tests/
```

## Architecture

- **`app/main.py`**: FastAPI entry point and endpoints.
- **`app/services/serp.py`**: Mock service for fetching and analyzing search results.
- **`app/services/content.py`**: Mock service for generating outlines and content.
- **`app/services/jobs.py`**: Handles job creation and background processing using threads.
- **`app/models.py`**: Pydantic models for API data exchange.
- **`app/db_models.py`**: SQLAlchemy models for database persistence.

## Design Decisions

- **FastAPI**: Chosen for its speed, automatic validation, and async support.
- **SQLite**: Simple, file-based database for easy setup and persistence.
- **Background Threads**: Used for processing jobs asynchronously to avoid blocking the API. In a production environment, this would be replaced by Celery or a similar task queue.
- **Mock Services**: External dependencies (SERP API, LLM) are mocked to ensure the project is runnable without API keys.
