
from app import app

def test_home():
    # Test if the homepage works correctly
    client = app.test_client()
    response = client.get("/")

    # Check that the response is successful
    assert response.status_code == 200
    assert b"Hello!" in response.data
