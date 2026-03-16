from app.core.security import create_access_token, get_password_hash
from app.models.user import User
from app.tests.conftest import TestingSessionLocal


def test_admin_can_register_ba_and_ba_can_login(client):
    with TestingSessionLocal() as db:
        admin = User(
            email="admin@test.com",
            full_name="Admin User",
            hashed_password=get_password_hash("secret123"),
            role="admin",
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)
        admin_token = create_access_token(admin.email)

    register_response = client.post(
        "/api/v1/auth/register",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={
            "email": "ba@example.com",
            "full_name": "BA User",
            "password": "secret123",
            "role": "ba",
        },
    )
    assert register_response.status_code == 201

    login_response = client.post(
        "/api/v1/auth/login",
        data={"username": "ba@example.com", "password": "secret123"},
    )
    assert login_response.status_code == 200
    assert "access_token" in login_response.json()
