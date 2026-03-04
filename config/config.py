"""
Central configuration — change the base URL here to point at
a different environment (staging, local mock, etc.).

Override at runtime:  API_BASE_URL=http://localhost:3000 pytest -v
"""

import os

BASE_URL = os.environ.get("API_BASE_URL", "https://jsonplaceholder.typicode.com")
