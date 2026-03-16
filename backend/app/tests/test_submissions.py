from app.core.security import create_access_token, get_password_hash
from app.tests.conftest import TestingSessionLocal
from app.models.user import User


def _create_user(*, email: str, role: str):
    with TestingSessionLocal() as db:
        user = User(
            email=email,
            full_name=email.split("@")[0].title(),
            hashed_password=get_password_hash("secret123"),
            role=role,
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user


def test_email_text_submission_extracts_items(client):
    user = _create_user(email="ba@test.com", role="ba")
    token = create_access_token(user.email)

    response = client.post(
        "/api/v1/submissions",
        headers={"Authorization": f"Bearer {token}"},
        data={"email_text": "The system must send an invoice email to the customer after purchase."},
    )
    assert response.status_code == 201
    assert response.json()["status"] == "completed"
    assert response.json()["extracted_count"] >= 1


def test_selecting_more_than_five_items_fails(client):
    user = _create_user(email="ba2@test.com", role="ba")
    token = create_access_token(user.email)

    create_response = client.post(
        "/api/v1/submissions",
        headers={"Authorization": f"Bearer {token}"},
        data={
            "email_text": "\n".join(
                [
                    "The system must capture customer name.",
                    "The system must capture customer email.",
                    "The system must capture customer phone.",
                    "The system must create an invoice.",
                    "The system must notify the BA.",
                    "The system must archive the request.",
                ]
            )
        },
    )
    submission_id = create_response.json()["id"]
    items_response = client.get(
        f"/api/v1/submissions/{submission_id}/extracted-items",
        headers={"Authorization": f"Bearer {token}"},
    )
    item_ids = [item["id"] for item in items_response.json()]

    response = client.post(
        f"/api/v1/submissions/{submission_id}/select-items",
        headers={"Authorization": f"Bearer {token}"},
        json={"item_ids": item_ids[:6]},
    )
    assert response.status_code == 422 or response.status_code == 400
