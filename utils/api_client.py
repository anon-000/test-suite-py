"""
Reusable API client for JSONPlaceholder /posts endpoint.
Centralizes base URL, HTTP methods, and default headers so tests
stay clean and changes propagate from one place.
"""

from typing import Optional

import requests


class APIClient:
    """Lightweight wrapper around requests for the JSONPlaceholder Posts API."""

    def __init__(self, base_url: str = "https://jsonplaceholder.typicode.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    # ── helpers ──────────────────────────────────────────────
    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    # ── CRUD verbs ──────────────────────────────────────────
    def get_posts(self, params: Optional[dict] = None):
        """GET /posts"""
        return self.session.get(self._url("/posts"), params=params)

    def get_post(self, post_id: int):
        """GET /posts/{id}"""
        return self.session.get(self._url(f"/posts/{post_id}"))

    def create_post(self, payload: dict):
        """POST /posts"""
        return self.session.post(self._url("/posts"), json=payload)

    def update_post(self, post_id: int, payload: dict):
        """PUT /posts/{id}  (full update)"""
        return self.session.put(self._url(f"/posts/{post_id}"), json=payload)

    def patch_post(self, post_id: int, payload: dict):
        """PATCH /posts/{id}  (partial update)"""
        return self.session.patch(self._url(f"/posts/{post_id}"), json=payload)

    def delete_post(self, post_id: int):
        """DELETE /posts/{id}"""
        return self.session.delete(self._url(f"/posts/{post_id}"))
