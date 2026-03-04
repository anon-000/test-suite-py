"""
Tests for GET /posts and GET /posts/{id}.
Validates list retrieval, single resource, and response schema.
"""

POST_SCHEMA_KEYS = {"userId", "id", "title", "body"}


class TestGetPosts:
    """GET /posts — list retrieval."""

    def test_get_all_posts_returns_200(self, api):
        response = api.get_posts()
        assert response.status_code == 200

    def test_get_all_posts_returns_list(self, api):
        data = api.get_posts().json()
        assert isinstance(data, list)
        assert len(data) > 0, "Expected a non-empty list of posts"

    def test_get_all_posts_default_count(self, api):
        """JSONPlaceholder ships 100 posts by default."""
        data = api.get_posts().json()
        assert len(data) == 100

    def test_post_schema(self, api):
        """Each post should have the expected keys with correct types."""
        post = api.get_posts().json()[0]
        assert POST_SCHEMA_KEYS.issubset(post.keys())
        assert isinstance(post["userId"], int)
        assert isinstance(post["id"], int)
        assert isinstance(post["title"], str)
        assert isinstance(post["body"], str)


class TestGetSinglePost:
    """GET /posts/{id} — single resource retrieval."""

    def test_get_post_by_id_returns_200(self, api):
        response = api.get_post(1)
        assert response.status_code == 200

    def test_get_post_by_id_has_correct_id(self, api):
        data = api.get_post(1).json()
        assert data["id"] == 1

    def test_get_post_contains_all_fields(self, api):
        data = api.get_post(1).json()
        assert POST_SCHEMA_KEYS.issubset(data.keys())

    def test_get_posts_filtered_by_user_id(self, api):
        """Query-string filtering: ?userId=1."""
        data = api.get_posts(params={"userId": 1}).json()
        assert len(data) > 0
        assert all(p["userId"] == 1 for p in data)
