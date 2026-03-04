"""
Tests for PUT /posts/{id} and PATCH /posts/{id} — full & partial updates.
"""


class TestUpdatePost:
    """PUT /posts/{id} — full replacement."""

    def test_put_returns_200(self, api, sample_post):
        response = api.update_post(1, sample_post)
        assert response.status_code == 200

    def test_put_updates_title(self, api):
        payload = {"title": "Updated Title", "body": "Updated body", "userId": 1}
        data = api.update_post(1, payload).json()
        assert data["title"] == "Updated Title"

    def test_put_preserves_id(self, api, sample_post):
        data = api.update_post(1, sample_post).json()
        assert data["id"] == 1


class TestPatchPost:
    """PATCH /posts/{id} — partial update."""

    def test_patch_returns_200(self, api):
        response = api.patch_post(1, {"title": "Patched Title"})
        assert response.status_code == 200

    def test_patch_updates_only_specified_field(self, api):
        data = api.patch_post(1, {"title": "Patched Title"}).json()
        assert data["title"] == "Patched Title"
        # Other fields should still be present
        assert "body" in data
        assert "userId" in data
