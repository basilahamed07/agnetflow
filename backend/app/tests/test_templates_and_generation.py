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


def test_admin_can_create_template(client):
    admin = _create_user(email="admin2@test.com", role="admin")
    token = create_access_token(admin.email)

    response = client.post(
        "/api/v1/templates",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "name": "Template A",
            "description": "Simple template",
            "body": "# Summary\n{% for item in items %}\n## {{ item.title }}\n{{ item.description }}\n{% endfor %}",
            "is_default": False,
        },
    )
    assert response.status_code == 201
    assert response.json()["name"] == "Template A"


def test_generation_creates_docx(client):
    admin = _create_user(email="admin3@test.com", role="admin")
    ba = _create_user(email="ba3@test.com", role="ba")
    admin_token = create_access_token(admin.email)
    ba_token = create_access_token(ba.email)

    template_response = client.post(
        "/api/v1/templates",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={
            "name": "Template B",
            "description": "Document template",
            "body": "# Selected Items\n{% for item in items %}\n## {{ item.title }}\n{{ item.description }}\n{% endfor %}",
            "is_default": False,
        },
    )
    template_id = template_response.json()["id"]

    submission_response = client.post(
        "/api/v1/submissions",
        headers={"Authorization": f"Bearer {ba_token}"},
        data={"email_text": "The system must create a report and email it to the client."},
    )
    submission_id = submission_response.json()["id"]
    items_response = client.get(
        f"/api/v1/submissions/{submission_id}/extracted-items",
        headers={"Authorization": f"Bearer {ba_token}"},
    )
    item_id = items_response.json()[0]["id"]

    generation_response = client.post(
        "/api/v1/generated-documents",
        headers={"Authorization": f"Bearer {ba_token}"},
        json={
            "submission_id": submission_id,
            "template_id": template_id,
            "selected_item_ids": [item_id],
        },
    )
    assert generation_response.status_code == 201
    assert generation_response.json()["file_path"].endswith(".docx")
