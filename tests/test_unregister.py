import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setitem(activities, "Test Activity", {
        "participants": ["student@example.com", "other@example.com", "student@example.com"],
    })
    monkeypatch.setitem(activities, "Other Activity", {
        "participants": ["student@example.com"],
    })
    return TestClient(app)


def test_unregister_removes_participant_only_from_selected_activity(client):
    response = client.delete(
        "/activities/Test%20Activity/signup", params={"email": "student@example.com"}
    )

    assert response.status_code == 200
    assert activities["Test Activity"]["participants"] == ["other@example.com"]
    assert activities["Other Activity"]["participants"] == ["student@example.com"]


def test_unregister_missing_participant(client):
    response = client.delete(
        "/activities/Test%20Activity/signup", params={"email": "missing@example.com"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Student not signed up for this activity"
    assert len(activities["Test Activity"]["participants"]) == 3


def test_unregister_missing_activity(client):
    response = client.delete(
        "/activities/Missing/signup", params={"email": "student@example.com"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
