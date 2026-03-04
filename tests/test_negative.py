"""
Negative tests — verify the API handles invalid requests gracefully.
"""

import pytest


@pytest.mark.negative
class TestNegativeCases:

    def test_get_nonexistent_post_returns_404(self, api):
        """Requesting a post ID that does not exist should return 404."""
        response = api.get_post_by_id(99999)
        assert response.status_code == 404

    def test_get_nonexistent_post_returns_empty_body(self, api):
        """404 response body should be an empty JSON object."""
        data = api.get_post_by_id(99999).json()
        assert data == {}

    def test_get_post_with_invalid_id_format(self, api):
        """Non-numeric ID should return 404."""
        response = api.get_post_by_id("abc")
        assert response.status_code == 404

    def test_create_post_with_empty_payload(self, api):
        """Posting an empty body — API still returns 201 (it's lenient),
        but the response should at least contain an id."""
        response = api.create_post({})
        assert response.status_code == 201
        assert "id" in response.json()
