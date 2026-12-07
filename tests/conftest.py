import pytest
from fastapi.testclient import TestClient

import src.app as app_module


@pytest.fixture
def activity_data(monkeypatch):
    activities = {
        "Test Activity": {
            "description": "A test activity",
            "schedule": "Fridays",
            "max_participants": 10,
            "participants": [
                "student@example.com",
                "other@example.com",
                "student@example.com",
            ],
        },
        "Other Activity": {
            "description": "Another test activity",
            "schedule": "Mondays",
            "max_participants": 12,
            "participants": ["student@example.com"],
        },
    }
    monkeypatch.setattr(app_module, "activities", activities)
    return activities


@pytest.fixture
def client(activity_data):
    with TestClient(app_module.app) as test_client:
        yield test_client
