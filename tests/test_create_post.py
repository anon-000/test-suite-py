"""
Tests for POST /posts — resource creation.
Validates status code, response echo, and data integrity.
"""


class TestCreatePost:

    def test_create_post_returns_201(self, api, sample_post):
        response = api.create_post(sample_post)
        assert response.status_code == 201

    def test_create_post_echoes_title(self, api, sample_post):
        data = api.create_post(sample_post).json()
        assert data["title"] == sample_post["title"]

    def test_create_post_echoes_body(self, api, sample_post):
        data = api.create_post(sample_post).json()
        assert data["body"] == sample_post["body"]

    def test_create_post_echoes_user_id(self, api, sample_post):
        data = api.create_post(sample_post).json()
        assert data["userId"] == sample_post["userId"]

    def test_create_post_assigns_id(self, api, sample_post):
        """The API should return an auto-generated id."""
        data = api.create_post(sample_post).json()
        assert "id" in data
        assert isinstance(data["id"], int)
