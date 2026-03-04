"""
Tests for GET /posts/{id} — single resource retrieval.
"""

POST_SCHEMA_KEYS = {"userId", "id", "title", "body"}


class TestGetPostById:
    """GET /posts/{id} — single resource retrieval."""

    def test_get_post_by_id_returns_200(self, api):
        response = api.get_post_by_id(1)
        assert response.status_code == 200

    def test_get_post_by_id_has_correct_id(self, api):
        data = api.get_post_by_id(1).json()
        assert data["id"] == 1

    def test_get_post_contains_all_fields(self, api):
        data = api.get_post_by_id(1).json()
        assert POST_SCHEMA_KEYS.issubset(data.keys())
