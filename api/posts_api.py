"""
Posts API wrapper — endpoint-specific methods built on top of the
generic API client.  Tests call this layer, never the raw client.
"""

from utils.api_client import APIClient


class PostsAPI:
    """High-level interface for /posts operations."""

    POSTS_ENDPOINT = "/posts"

    def __init__(self, client: APIClient):
        self.client = client

    # ── READ ────────────────────────────────────────────────
    def get_all_posts(self, params=None):
        """GET /posts"""
        return self.client.get(self.POSTS_ENDPOINT, params=params)

    def get_post_by_id(self, post_id):
        """GET /posts/{id}"""
        return self.client.get(f"{self.POSTS_ENDPOINT}/{post_id}")

    # ── CREATE ──────────────────────────────────────────────
    def create_post(self, payload: dict):
        """POST /posts"""
        return self.client.post(self.POSTS_ENDPOINT, payload)

    # ── UPDATE ──────────────────────────────────────────────
    def update_post(self, post_id: int, payload: dict):
        """PUT /posts/{id}  (full replacement)"""
        return self.client.put(f"{self.POSTS_ENDPOINT}/{post_id}", payload)

    def patch_post(self, post_id: int, payload: dict):
        """PATCH /posts/{id}  (partial update)"""
        return self.client.patch(f"{self.POSTS_ENDPOINT}/{post_id}", payload)

    # ── DELETE ──────────────────────────────────────────────
    def delete_post(self, post_id: int):
        """DELETE /posts/{id}"""
        return self.client.delete(f"{self.POSTS_ENDPOINT}/{post_id}")
