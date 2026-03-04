# API Test Suite — JSONPlaceholder `/posts`

Automated test suite for the [JSONPlaceholder](https://jsonplaceholder.typicode.com) `/posts` API endpoint, built with **Python 3** and **pytest**.

---

## What's Tested

| Module                | Endpoint                               | Coverage                                                                   |
| --------------------- | -------------------------------------- | -------------------------------------------------------------------------- |
| `test_get_posts.py`   | `GET /posts`, `GET /posts/{id}`        | List retrieval, single resource, schema validation, query-string filtering |
| `test_create_post.py` | `POST /posts`                          | 201 status, echoed payload, auto-generated id                              |
| `test_update_post.py` | `PUT /posts/{id}`, `PATCH /posts/{id}` | Full & partial updates, id preservation                                    |
| `test_delete_post.py` | `DELETE /posts/{id}`                   | 200 status, empty response body                                            |
| `test_negative.py`    | Various                                | 404 for non-existent resource, invalid id format, empty payload            |

---

## Prerequisites

- **Python 3.10+**
- **pip** (comes with Python)

---

## Setup

```bash
# 1. Clone / navigate to the project
cd test-suite

# 2. Create a virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Running Tests

```bash
# Run all tests with verbose output
pytest -v

# Run a specific test file
pytest tests/test_get_posts.py -v

# Run a specific test class or method
pytest tests/test_get_posts.py::TestGetPosts::test_post_schema -v

# Generate an HTML report
pytest -v --html=report.html --self-contained-html
```

---

## Project Structure

```
test-suite/
├── README.md               # ← You are here
├── requirements.txt        # Python dependencies
├── conftest.py             # Shared pytest fixtures
├── utils/
│   ├── __init__.py
│   └── api_client.py       # Reusable HTTP client for /posts
└── tests/
    ├── __init__.py
    ├── test_get_posts.py    # GET tests
    ├── test_create_post.py  # POST tests
    ├── test_update_post.py  # PUT / PATCH tests
    ├── test_delete_post.py  # DELETE tests
    └── test_negative.py     # Negative / edge-case tests
```

---

## Design Decisions

- **Centralised API client** (`utils/api_client.py`) — all HTTP logic lives in one place; tests only assert on responses.
- **Session-scoped client** — reuses a single TCP connection across all tests for speed.
- **One file per CRUD verb** — easy to locate tests by operation; scales naturally as coverage grows.
- **pytest** chosen over unittest for its concise assertion syntax, powerful fixtures, and rich plugin ecosystem.
