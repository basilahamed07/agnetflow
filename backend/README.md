# Requirements Management Backend

This backend is now focused on a simple Admin + BA flow:

- BA uploads a document or pastes email text
- AI extracts candidate titles and descriptions
- BA selects up to 5 extracted items
- BA chooses a predefined template
- System generates a DOCX file for download
- Admin manages BA users and templates

## Quickstart

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

Default seeded admin:

- Email: `admin@example.com`
- Password: `admin123`

## Docker

```bash
cd backend/docker
docker compose up --build
```

Open `http://127.0.0.1:8001/docs`.

## Environment

- `AZURE_OPENAI_API_KEY`: Azure OpenAI API key
- `AZURE_OPENAI_ENDPOINT`: Azure OpenAI endpoint
- `AZURE_OPENAI_API_VERSION`: Azure API version
- `AZURE_OPENAI_CHAT_DEPLOYMENT`: deployment name for extraction
- `AZURE_OPENAI_EMBEDDING_DEPLOYMENT`: optional embedding deployment
- `DATABASE_URL`: defaults to local SQLite

## Main APIs

- `POST /api/v1/auth/login`
- `GET /api/v1/auth/me`
- `POST /api/v1/auth/register` admin-only BA creation
- `GET /api/v1/users` admin-only user list
- `POST /api/v1/submissions`
- `GET /api/v1/submissions`
- `GET /api/v1/submissions/{id}`
- `GET /api/v1/submissions/{id}/extracted-items`
- `POST /api/v1/submissions/{id}/select-items`
- `GET /api/v1/templates`
- `POST /api/v1/templates` admin-only
- `PUT /api/v1/templates/{id}` admin-only
- `DELETE /api/v1/templates/{id}` admin-only
- `POST /api/v1/generated-documents`
- `GET /api/v1/generated-documents/{id}`
- `GET /api/v1/generated-documents/{id}/download`

## Notes

- Supported inputs include uploaded documents and pasted email text.
- Supported output is DOCX only.
- If Azure OpenAI is not configured or fails, extraction falls back to a heuristic parser.
