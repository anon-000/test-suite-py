"""
Tests for GET /posts — list retrieval, schema validation,
response headers, and performance.
"""

import pytest

from utils.constants import POST_SCHEMA_KEYS


class TestGetPosts:
    """GET /posts — list retrieval."""

    def test_get_all_posts_returns_200(self, api):
        response = api.get_all_posts()
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"

    def test_get_all_posts_returns_list(self, api):
        data = api.get_all_posts().json()
        assert isinstance(data, list)
        assert len(data) > 0, "Expected a non-empty list of posts"

    def test_get_all_posts_default_count(self, api):
        """JSONPlaceholder ships 100 posts by default."""
        data = api.get_all_posts().json()
        assert len(data) == 100, f"Expected 100 posts, got {len(data)}"

    def test_post_schema(self, api):
        """Each post should have the expected keys with correct types."""
        post = api.get_all_posts().json()[0]
        assert POST_SCHEMA_KEYS.issubset(post.keys()), f"Missing keys: {POST_SCHEMA_KEYS - post.keys()}"
        assert isinstance(post["userId"], int)
        assert isinstance(post["id"], int)
        assert isinstance(post["title"], str)
        assert isinstance(post["body"], str)

    def test_get_posts_filtered_by_user_id(self, api):
        """Query-string filtering: ?userId=1."""
        data = api.get_all_posts(params={"userId": 1}).json()
        assert len(data) > 0, "Filter returned no results"
        assert all(p["userId"] == 1 for p in data), "Filter did not restrict to userId=1"

    # ── Header & Performance ────────────────────────────────
    def test_response_content_type_is_json(self, api):
        """Response Content-Type header must indicate JSON."""
        response = api.get_all_posts()
        content_type = response.headers.get("Content-Type", "")
        assert "application/json" in content_type, f"Expected JSON content type, got '{content_type}'"

    def test_get_all_posts_responds_within_threshold(self, api):
        """API should respond within a reasonable time frame."""
        response = api.get_all_posts()
        elapsed = response.elapsed.total_seconds()
        assert elapsed < 2, f"Response took {elapsed:.2f}s, expected < 2s"

    # ── Parameterized ───────────────────────────────────────
    @pytest.mark.parametrize("post_id", [1, 50, 100])
    def test_get_valid_post_ids(self, api, post_id):
        """Boundary & mid-range IDs should all return 200 with correct id."""
        response = api.get_post_by_id(post_id)
        assert response.status_code == 200, f"Expected 200 for post {post_id}, got {response.status_code}"
        assert response.json()["id"] == post_id
