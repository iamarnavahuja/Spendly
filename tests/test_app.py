import pytest

from app import app


@pytest.fixture()
def client():
    return app.test_client()


def test_landing_links_to_public_terms(client):
    assert b'<a href="/terms">Terms and Conditions</a>' in client.get("/").data
    response = client.get("/terms")
    assert response.status_code == 200
    assert "Terms and Conditions — Spendly" in response.get_data(as_text=True)
