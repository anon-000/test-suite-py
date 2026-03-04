"""
Tests for DELETE /posts/{id}.
"""


class TestDeletePost:

    def test_delete_returns_200(self, api):
        response = api.delete_post(1)
        assert response.status_code == 200

    def test_delete_returns_empty_body(self, api):
        """JSONPlaceholder returns an empty JSON object on delete."""
        data = api.delete_post(1).json()
        assert data == {}
