"""
Generic reusable HTTP client.
Knows nothing about specific endpoints — just handles transport
(base URL, session, headers, HTTP verbs).
"""

from typing import Optional

import requests


class APIClient:
    """Low-level HTTP client with session reuse."""

    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    # ── HTTP verbs ──────────────────────────────────────────
    def get(self, path: str, params: Optional[dict] = None):
        return self.session.get(self._url(path), params=params)

    def post(self, path: str, payload: dict):
        return self.session.post(self._url(path), json=payload)

    def put(self, path: str, payload: dict):
        return self.session.put(self._url(path), json=payload)

    def patch(self, path: str, payload: dict):
        return self.session.patch(self._url(path), json=payload)

    def delete(self, path: str):
        return self.session.delete(self._url(path))
