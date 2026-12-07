def test_unregister_removes_participant_only_from_selected_activity(client, activity_data):
    email = "student@example.com"

    response = client.delete(
        "/activities/Test%20Activity/signup", params={"email": email}
    )

    assert response.status_code == 200
    assert activity_data["Test Activity"]["participants"] == ["other@example.com"]
    assert activity_data["Other Activity"]["participants"] == [email]


def test_unregister_missing_participant(client, activity_data):
    original_participants = activity_data["Test Activity"]["participants"].copy()

    response = client.delete(
        "/activities/Test%20Activity/signup", params={"email": "missing@example.com"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Student not signed up for this activity"
    assert activity_data["Test Activity"]["participants"] == original_participants


def test_unregister_missing_activity(client):
    email = "student@example.com"

    response = client.delete(
        "/activities/Missing/signup", params={"email": email}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_missing_email(client, activity_data):
    original_participants = activity_data["Test Activity"]["participants"].copy()

    response = client.delete("/activities/Test%20Activity/signup")

    assert response.status_code == 422
    assert activity_data["Test Activity"]["participants"] == original_participants
