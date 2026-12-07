def test_root_redirects_to_homepage(client):
    response = client.get("/", follow_redirects=False)

    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"


def test_get_activities_returns_activity_data(client, activity_data):
    response = client.get("/activities")

    assert response.status_code == 200
    assert response.json() == activity_data
    assert response.json()["Test Activity"]["participants"] == [
        "student@example.com",
        "other@example.com",
        "student@example.com",
    ]


def test_signup_adds_participant(client, activity_data):
    email = "new+student@example.com"

    response = client.post(
        "/activities/Test%20Activity/signup", params={"email": email}
    )

    assert response.status_code == 200
    assert response.json()["message"] == f"Signed up {email} for Test Activity"
    assert activity_data["Test Activity"]["participants"][-1] == email
    assert activity_data["Other Activity"]["participants"] == ["student@example.com"]


def test_signup_rejects_duplicate_without_mutation(client, activity_data):
    original_participants = activity_data["Test Activity"]["participants"].copy()

    response = client.post(
        "/activities/Test%20Activity/signup", params={"email": "student@example.com"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"
    assert activity_data["Test Activity"]["participants"] == original_participants


def test_signup_missing_activity(client):
    email = "student@example.com"

    response = client.post("/activities/Missing/signup", params={"email": email})

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_signup_missing_email(client, activity_data):
    original_participants = activity_data["Test Activity"]["participants"].copy()

    response = client.post("/activities/Test%20Activity/signup")

    assert response.status_code == 422
    assert activity_data["Test Activity"]["participants"] == original_participants
