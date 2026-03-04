# Posts API Test Suite

This is a test automation suite for the JSONPlaceholder `/posts` endpoint, built with Python and pytest.

## Architecture

I structured the framework into distinct layers to keep the code DRY and ensure the test files stay clean and easy to read:

- **Config (`config/config.py`)**: Holds the base URL and environment settings. The URL can be overridden at runtime via the `API_BASE_URL` environment variable.
- **Transport (`utils/api_client.py`)**: A generic HTTP client wrapper around `requests` that manages sessions and raw API calls.
- **API Wrapper (`api/posts_api.py`)**: Domain-specific methods (like `get_all_posts()` or `create_post()`). Tests only ever call this layer, completely decoupling them from the underlying HTTP mechanics.
- **Constants (`utils/constants.py`)**: Shared test data such as schema definitions — avoids duplication across test modules.
- **Fixtures (`conftest.py`)**: Shared test data and session-scoped setup, including an auto-generated text report for every run.

## Setup

You'll need Python 3 installed.

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install the necessary dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Tests

To run the entire suite, just use:

```bash
pytest -v
```

Or you can run a specific file if you're debugging:

```bash
pytest tests/test_negative.py -v
```

### Running by Marker

Tests are categorized with custom markers. To run only the negative tests:

```bash
pytest -m negative -v
```

### Pointing at a Different Environment

Override the base URL without touching code:

```bash
API_BASE_URL=http://localhost:3000 pytest -v
```

### Test Results

Every time you run `pytest`, a custom hook in `conftest.py` automatically generates a timestamped text report in the `test_results/` folder (e.g., `test_results/2026-03-04_13-58-57.txt`). This makes it super easy to track historical logs in CI or locally.

If you prefer a visual report, you can also generate an HTML version:

```bash
pytest --html=report.html --self-contained-html
```

## What's Covered

I prioritized comprehensive CRUD coverage and common negative scenarios:

- **GET**: Full list retrieval, individual ID lookup, query filtering, strict schema validation, `Content-Type` header verification, and response time assertion.
- **POST**: Validation of successful creation, auto-generated IDs, and echoed payloads.
- **PUT/PATCH**: Full object replacement vs partial field updates.
- **DELETE**: Validating resource removal and proper response format.
- **Negative Cases** (`@pytest.mark.negative`): 404 handling on non-existent endpoints, invalid ID formatting, and empty POST payload behavior.
- **Parameterized Tests**: Boundary and mid-range ID validation via `@pytest.mark.parametrize`.
