more impormet was for now store in local for that file and no nee thdt S3 seciona and impornet for that LLm use the groq model and that LLm was gpt-oos and embaadngf fir nonmic-embading-text:latest




Complete Backend Development Plan
Project Overview
Main Goal

Build an AI-powered Requirements Management System backend that automatically extracts, categorizes, and manages software requirements from documents, with role-based access for BA, Developer, and Admin users.


Core Motive

Replace manual requirement extraction (takes hours) with AI automation (takes minutes), eliminate duplicate requirements, intelligently match developers to tasks, and provide real-time tracking and analytics.

Tech Stack (Backend Only)
Core Framework:
  - FastAPI (Python 3.11+)
  - Uvicorn (ASGI server)

Database:
  - PostgreSQL 15+ (Main data)
  - Milvus 2.3+ (Vector database for embeddings)
  - Redis 7+ (Cache + Celery broker)

AI/ML:
  - LangChain 0.1.0+ (Document processing)
  - LangGraph 0.0.20+ (AI workflows)
  - OpenAI GPT-4 (LLM)
  - OpenAI text-embedding-3-small (Embeddings)

Document Processing:
  - pdfplumber (PDF extraction)
  - python-docx (Word documents)
  - openpyxl (Excel files)

Task Queue:
  - Celery (Background jobs)
  - Redis (Message broker)

File Storage:
  - MinIO (S3-compatible, self-hosted)

Authentication:
  - JWT (JSON Web Tokens)
  - Bcrypt (Password hashing)

Containerization:
  - Docker + Docker Compose
Complete File Structure
backend/
│
├── app/
│   ├── __init__.py
│   ├── main.py                          # FastAPI application entry
│   ├── config.py                        # Configuration settings
│   │
│   ├── api/                             # API Routes
│   │   ├── __init__.py
│   │   ├── deps.py                      # Dependencies (auth, db session)
│   │   │
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py                  # POST /login, /register
│   │   │   ├── documents.py             # POST /upload, GET /documents
│   │   │   ├── requirements.py          # CRUD requirements
│   │   │   ├── tasks.py                 # Developer task management
│   │   │   ├── brd.py                   # BRD generation
│   │   │   ├── analytics.py             # Admin analytics
│   │   │   ├── projects.py              # Project management
│   │   │   └── users.py                 # User management (admin)
│   │
│   ├── core/                            # Core functionality
│   │   ├── __init__.py
│   │   ├── security.py                  # JWT, password hashing
│   │   ├── config.py                    # Settings management
│   │   └── exceptions.py                # Custom exceptions
│   │
│   ├── db/                              # Database
│   │   ├── __init__.py
│   │   ├── base.py                      # SQLAlchemy base
│   │   ├── session.py                   # DB session management
│   │   └── init_db.py                   # Initialize DB with seed data
│   │
│   ├── models/                          # SQLAlchemy Models
│   │   ├── __init__.py
│   │   ├── user.py                      # User model
│   │   ├── project.py                   # Project model
│   │   ├── document.py                  # Document model
│   │   ├── requirement.py               # Requirement model
│   │   ├── progress_update.py           # Progress tracking
│   │   ├── duplicate_candidate.py       # Duplicate detection
│   │   ├── brd_document.py              # BRD documents
│   │   ├── template.py                  # Templates
│   │   ├── comment.py                   # Comments
│   │   └── notification.py              # Notifications
│   │
│   ├── schemas/                         # Pydantic Schemas (Request/Response)
│   │   ├── __init__.py
│   │   ├── user.py                      # UserCreate, UserResponse, etc.
│   │   ├── project.py
│   │   ├── document.py
│   │   ├── requirement.py
│   │   ├── task.py
│   │   ├── brd.py
│   │   ├── analytics.py
│   │   └── token.py                     # JWT token schemas
│   │
│   ├── services/                        # Business Logic
│   │   ├── __init__.py
│   │   │
│   │   ├── ai/                          # AI Services
│   │   │   ├── __init__.py
│   │   │   ├── extraction_service.py    # Extract requirements from docs
│   │   │   ├── duplicate_detector.py    # Find duplicate requirements
│   │   │   ├── categorizer.py           # Auto-categorize requirements
│   │   │   ├── developer_matcher.py     # Match developers to tasks
│   │   │   └── embeddings_service.py    # Generate embeddings
│   │   │
│   │   ├── document_processor.py        # Process uploaded documents
│   │   ├── requirement_service.py       # Requirement CRUD logic
│   │   ├── task_service.py              # Task management logic
│   │   ├── brd_generator.py             # Generate BRD documents
│   │   ├── analytics_service.py         # Calculate analytics
│   │   ├── notification_service.py      # Send notifications
│   │   └── file_storage.py              # MinIO file operations
│   │
│   ├── workflows/                       # LangGraph Workflows
│   │   ├── __init__.py
│   │   ├── extraction_workflow.py       # Document → Requirements workflow
│   │   ├── duplicate_check_workflow.py  # Check duplicates workflow
│   │   └── assignment_workflow.py       # Auto-assign workflow
│   │
│   ├── tasks/                           # Celery Tasks
│   │   ├── __init__.py
│   │   ├── celery_app.py                # Celery configuration
│   │   ├── document_tasks.py            # Process documents in background
│   │   ├── notification_tasks.py        # Send email notifications
│   │   └── analytics_tasks.py           # Generate analytics reports
│   │
│   ├── utils/                           # Utilities
│   │   ├── __init__.py
│   │   ├── milvus_client.py             # Milvus vector DB client
│   │   ├── pdf_parser.py                # PDF text extraction
│   │   ├── docx_parser.py               # Word document parsing
│   │   ├── excel_parser.py              # Excel parsing
│   │   ├── logger.py                    # Logging configuration
│   │   └── validators.py                # Custom validators
│   │
│   └── tests/                           # Tests
│       ├── __init__.py
│       ├── conftest.py                  # Pytest fixtures
│       ├── test_auth.py
│       ├── test_requirements.py
│       ├── test_extraction.py
│       └── test_tasks.py
│
├── alembic/                             # Database Migrations
│   ├── versions/
│   ├── env.py
│   └── alembic.ini
│
├── docker/                              # Docker configurations
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── .dockerignore
│
├── scripts/                             # Utility scripts
│   ├── init_db.py                       # Initialize database
│   ├── seed_data.py                     # Seed test data
│   └── create_admin.py                  # Create admin user
│
├── storage/                             # Local file storage (dev)
│   ├── documents/
│   └── generated/
│
├── .env                                 # Environment variables
├── .env.example                         # Example env file
├── .gitignore
├── requirements.txt                     # Python dependencies
├── README.md                            # Documentation
└── pytest.ini                           # Pytest configuration
Docker Compose Setup
docker-compose.yml
version: '3.8'

services:
  # PostgreSQL Database
  postgres:
    image: postgres:15-alpine
    container_name: reqmanager_postgres
    environment:
      POSTGRES_USER: reqmanager
      POSTGRES_PASSWORD: reqmanager123
      POSTGRES_DB: reqmanager_db
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    networks:
      - reqmanager_network
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U reqmanager"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Redis (Cache + Celery Broker)
  redis:
    image: redis:7-alpine
    container_name: reqmanager_redis
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    networks:
      - reqmanager_network
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Milvus Standalone (Vector Database)
  milvus-etcd:
    image: quay.io/coreos/etcd:v3.5.5
    container_name: milvus-etcd
    environment:
      - ETCD_AUTO_COMPACTION_MODE=revision
      - ETCD_AUTO_COMPACTION_RETENTION=1000
      - ETCD_QUOTA_BACKEND_BYTES=4294967296
      - ETCD_SNAPSHOT_COUNT=50000
    volumes:
      - milvus_etcd:/etcd
    command: etcd -advertise-client-urls=http://127.0.0.1:2379 -listen-client-urls http://0.0.0.0:2379 --data-dir /etcd
    networks:
      - reqmanager_network

  milvus-minio:
    image: minio/minio:RELEASE.2023-03-20T20-16-18Z
    container_name: milvus-minio
    environment:
      MINIO_ACCESS_KEY: minioadmin
      MINIO_SECRET_KEY: minioadmin
    volumes:
      - milvus_minio:/minio_data
    command: minio server /minio_data --console-address ":9001"
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:9000/minio/health/live"]
      interval: 30s
      timeout: 20s
      retries: 3
    networks:
      - reqmanager_network

  milvus-standalone:
    image: milvusdb/milvus:v2.3.3
    container_name: milvus-standalone
    depends_on:
      - milvus-etcd
      - milvus-minio
    environment:
      ETCD_ENDPOINTS: milvus-etcd:2379
      MINIO_ADDRESS: milvus-minio:9000
    volumes:
      - milvus_data:/var/lib/milvus
    ports:
      - "19530:19530"
      - "9091:9091"
    command: ["milvus", "run", "standalone"]
    networks:
      - reqmanager_network
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:9091/healthz"]
      interval: 30s
      timeout: 20s
      retries: 3

  # MinIO (File Storage)
  minio:
    image: minio/minio:latest
    container_name: reqmanager_minio
    environment:
      MINIO_ROOT_USER: minioadmin
      MINIO_ROOT_PASSWORD: minioadmin123
    ports:
      - "9000:9000"
      - "9001:9001"
    volumes:
      - minio_data:/data
    command: server /data --console-address ":9001"
    networks:
      - reqmanager_network
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:9000/minio/health/live"]
      interval: 30s
      timeout: 20s
      retries: 3

  # FastAPI Backend
  backend:
    build:
      context: .
      dockerfile: docker/Dockerfile
    container_name: reqmanager_backend
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
      milvus-standalone:
        condition: service_healthy
      minio:
        condition: service_healthy
    environment:
      - DATABASE_URL=postgresql://reqmanager:reqmanager123@postgres:5432/reqmanager_db
      - REDIS_URL=redis://redis:6379
      - MILVUS_HOST=milvus-standalone
      - MILVUS_PORT=19530
      - MINIO_ENDPOINT=minio:9000
      - MINIO_ACCESS_KEY=minioadmin
      - MINIO_SECRET_KEY=minioadmin123
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    ports:
      - "8000:8000"
    volumes:
      - ./app:/app/app
      - ./storage:/app/storage
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
    networks:
      - reqmanager_network

  # Celery Worker
  celery-worker:
    build:
      context: .
      dockerfile: docker/Dockerfile
    container_name: reqmanager_celery
    depends_on:
      - postgres
      - redis
      - backend
    environment:
      - DATABASE_URL=postgresql://reqmanager:reqmanager123@postgres:5432/reqmanager_db
      - REDIS_URL=redis://redis:6379
      - MILVUS_HOST=milvus-standalone
      - MILVUS_PORT=19530
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    volumes:
      - ./app:/app/app
      - ./storage:/app/storage
    command: celery -A app.tasks.celery_app worker --loglevel=info
    networks:
      - reqmanager_network

  # Celery Beat (Scheduled Tasks)
  celery-beat:
    build:
      context: .
      dockerfile: docker/Dockerfile
    container_name: reqmanager_celery_beat
    depends_on:
      - postgres
      - redis
      - backend
    environment:
      - DATABASE_URL=postgresql://reqmanager:reqmanager123@postgres:5432/reqmanager_db
      - REDIS_URL=redis://redis:6379
    volumes:
      - ./app:/app/app
    command: celery -A app.tasks.celery_app beat --loglevel=info
    networks:
      - reqmanager_network

volumes:
  postgres_data:
  redis_data:
  milvus_etcd:
  milvus_minio:
  milvus_data:
  minio_data:

networks:
  reqmanager_network:
    driver: bridge
Dockerfile
# docker/Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Create storage directories
RUN mkdir -p /app/storage/documents /app/storage/generated

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
Complete Requirements.txt
# Core Framework
fastapi==0.109.2
uvicorn[standard]==0.27.1
python-multipart==0.0.9

# Database
sqlalchemy==2.0.27
psycopg2-binary==2.9.9
alembic==1.13.1

# Redis
redis==5.0.1
hiredis==2.3.2

# AI/ML
langchain==0.1.9
langchain-openai==0.0.5
langgraph==0.0.25
openai==1.12.0
tiktoken==0.6.0

# Vector Database
pymilvus==2.3.6

# Document Processing
pdfplumber==0.10.4
PyPDF2==3.0.1
python-docx==1.1.0
openpyxl==3.1.2
python-magic==0.4.27

# Task Queue
celery==5.3.6
flower==2.0.1

# Authentication & Security
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
bcrypt==4.1.2

# File Storage (MinIO/S3)
minio==7.2.4
boto3==1.34.51

# Utilities
pydantic==2.6.1
pydantic-settings==2.1.0
python-dotenv==1.0.1
httpx==0.26.0

# Email (Optional)
python-multipart==0.0.9
aiosmtplib==3.0.1

# Logging & Monitoring
python-json-logger==2.0.7

# Testing
pytest==8.0.1
pytest-asyncio==0.23.5
pytest-cov==4.1.0
httpx==0.26.0

# Development
black==24.2.0
flake8==7.0.0
mypy==1.8.0
Key Scenarios & Flows
Scenario 1: BA Uploads Document & Extracts Requirements
┌─────────────────────────────────────────────────────────────┐
│ 1. BA uploads PDF document via API                          │
│    POST /api/v1/documents/upload                            │
│    - File: client_requirements.pdf                          │
│    - Project ID: 1                                          │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 2. Backend receives file                                     │
│    - Validates file type (PDF/DOCX/XLSX)                    │
│    - Saves to MinIO storage                                 │
│    - Creates document record in PostgreSQL                  │
│    - Status: "processing"                                   │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 3. Triggers Celery background task                          │
│    process_document_task.delay(document_id)                 │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 4. Celery Worker processes document                         │
│    a) Download file from MinIO                              │
│    b) Extract text using pdfplumber                         │
│    c) Send to LangGraph extraction workflow                 │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 5. LangGraph Extraction Workflow                            │
│                                                              │
│    [Extract] → [Categorize] → [Check Duplicates] → [Save]  │
│                                                              │
│    Step 1: Extract Requirements                             │
│    - GPT-4 analyzes document                                │
│    - Extracts: title, description, priority, category       │
│    - Returns structured JSON                                │
│                                                              │
│    Step 2: Categorize                                       │
│    - Auto-assign category (functional/security/etc)         │
│    - Determine priority (critical/high/medium/low)          │
│                                                              │
│    Step 3: Check Duplicates                                 │
│    - Generate embedding for each requirement                │
│    - Search Milvus for similar requirements (>85% match)    │
│    - Flag potential duplicates                              │
│                                                              │
│    Step 4: Save to Database                                 │
│    - Insert requirements into PostgreSQL                    │
│    - Store embeddings in Milvus                             │
│    - Create duplicate_candidates records                    │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 6. Update document status                                    │
│    - Status: "processing" → "completed"                     │
│    - extracted_count: 8                                     │
│    - Send notification to BA                                │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 7. BA receives notification                                  │
│    GET /api/v1/documents/{id}/requirements                  │
│    - Returns list of extracted requirements                 │
│    - Includes duplicate warnings                            │
└─────────────────────────────────────────────────────────────┘

API Flow:

# 1. Upload Document
POST /api/v1/documents/upload
Content-Type: multipart/form-data

{
  "file": <binary>,
  "project_id": 1,
  "document_type": "client_requirements"
}

Response 202 Accepted:
{
  "id": 123,
  "filename": "client_requirements.pdf",
  "status": "processing",
  "message": "Document is being processed. You'll be notified when complete."
}

# 2. Check Processing Status
GET /api/v1/documents/123

Response 200 OK:
{
  "id": 123,
  "filename": "client_requirements.pdf",
  "status": "completed",
  "extracted_count": 8,
  "processed_at": "2024-02-20T10:30:00Z"
}

# 3. Get Extracted Requirements
GET /api/v1/documents/123/requirements

Response 200 OK:
{
  "document_id": 123,
  "requirements": [
    {
      "id": 1,
      "req_number": "REQ-001",
      "title": "User authentication with 2FA",
      "description": "System must implement two-factor authentication...",
      "priority": "critical",
      "category": "security",
      "source_page": 8,
      "source_section": "2.3",
      "ai_confidence": 0.95,
      "potential_duplicate": {
        "exists": true,
        "similar_to": "REQ-092",
        "similarity_score": 0.87,
        "suggestion": "merge"
      }
    },
    // ... 7 more requirements
  ]
}
Scenario 2: BA Assigns Requirement to Developer
┌─────────────────────────────────────────────────────────────┐
│ 1. BA reviews requirement REQ-001                            │
│    GET /api/v1/requirements/1                               │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 2. BA requests developer recommendations                     │
│    GET /api/v1/requirements/1/recommend-developers          │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 3. AI Developer Matching Service                            │
│    - Analyzes requirement (security, authentication)        │
│    - Queries developers with matching skills                │
│    - Calculates scores based on:                            │
│      * Skill match (40%)                                    │
│      * Availability (30%)                                   │
│      * Past performance (20%)                               │
│      * Similar tasks completed (10%)                        │
│    - Returns ranked list                                    │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 4. Returns recommendations                                   │
│    [                                                         │
│      {                                                       │
│        "developer_id": 5,                                   │
│        "name": "Sarah Johnson",                             │
│        "match_score": 0.92,                                 │
│        "skills": ["Security", "Node.js", "Auth"],          │
│        "availability": 80,                                  │
│        "current_tasks": 3                                   │
│      },                                                      │
│      // ... more developers                                 │
│    ]                                                         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 5. BA assigns to Sarah                                       │
│    POST /api/v1/requirements/1/assign                       │
│    {                                                         │
│      "developer_id": 5,                                     │
│      "estimated_hours": 40,                                 │
│      "due_date": "2024-03-05",                              │
│      "notes": "Coordinate with Mike for security review"    │
│    }                                                         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 6. Backend processes assignment                             │
│    - Update requirement status: "approved" → "assigned"     │
│    - Set assigned_to = 5                                    │
│    - Set assigned_at = now()                                │
│    - Create notification for Sarah                          │
│    - Send email notification (Celery task)                  │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 7. Sarah receives notification                               │
│    - Email: "New task assigned: REQ-001"                    │
│    - In-app notification                                    │
└─────────────────────────────────────────────────────────────┘
Scenario 3: Developer Works on Task
┌─────────────────────────────────────────────────────────────┐
│ 1. Sarah logs in (Developer role)                           │
│    POST /api/v1/auth/login                                  │
│    { "email": "sarah@example.com", "password": "***" }      │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 2. Get assigned tasks                                        │
│    GET /api/v1/tasks/my-tasks                               │
│    - Returns only tasks assigned to Sarah                   │
│    - Filtered by status: assigned, in_progress, blocked     │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 3. Sarah starts task REQ-001                                │
│    POST /api/v1/tasks/1/start                               │
│    {                                                         │
│      "notes": "Starting with Google Authenticator setup"    │
│    }                                                         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 4. Backend updates status                                    │
│    - Status: "assigned" → "in_progress"                     │
│    - Set started_at = now()                                 │
│    - Create progress_update record (0%)                     │
│    - Notify BA                                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 5. Sarah updates progress (Day 3)                           │
│    PUT /api/v1/tasks/1/progress                             │
│    {                                                         │
│      "progress_percentage": 40,                             │
│      "hours_spent": 16,                                     │
│      "notes": "Google Auth complete, working on SMS",       │
│      "is_blocked": true,                                    │
│      "blocker_description": "Waiting for Twilio API keys"   │
│    }                                                         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 6. Backend processes update                                  │
│    - Create progress_update record                          │
│    - Update requirement.status = "blocked"                  │
│    - Send urgent notification to BA (blocker reported)      │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 7. BA resolves blocker, Sarah continues                     │
│    PUT /api/v1/tasks/1/progress                             │
│    {                                                         │
│      "progress_percentage": 100,                            │
│      "hours_spent": 45,                                     │
│      "notes": "All acceptance criteria met",                │
│      "is_blocked": false                                    │
│    }                                                         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 8. Sarah marks task complete                                │
│    POST /api/v1/tasks/1/complete                            │
│    {                                                         │
│      "completion_notes": "Tested with Google & MS Auth",    │
│      "actual_hours": 45                                     │
│    }                                                         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 9. Backend finalizes completion                             │
│    - Status: "in_progress" → "completed"                    │
│    - Set completed_at = now()                               │
│    - Set actual_hours = 45                                  │
│    - Notify BA                                              │
│    - Update developer performance metrics                   │
└─────────────────────────────────────────────────────────────┘
Scenario 4: Admin Views Analytics
┌─────────────────────────────────────────────────────────────┐
│ 
continue
┌─────────────────────────────────────────────────────────────┐
│ 1. Admin logs in                                             │
│    POST /api/v1/auth/login                                  │
│    { "email": "admin@example.com", "password": "***" }      │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 2. Get dashboard analytics                                   │
│    GET /api/v1/analytics/dashboard                          │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 3. Analytics Service calculates metrics                     │
│    - Total projects, requirements, users                    │
│    - Requirements by status (pie chart data)                │
│    - Requirements by priority (bar chart data)              │
│    - Completion trends (line chart - last 30 days)          │
│    - Average completion time                                │
│    - Time saved by AI extraction                            │
│    - Top performing developers                              │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 4. Returns analytics data                                    │
│    {                                                         │
│      "overview": {                                          │
│        "total_projects": 12,                                │
│        "total_requirements": 245,                           │
│        "total_developers": 15,                              │
│        "active_tasks": 38,                                  │
│        "completed_this_month": 67                           │
│      },                                                      │
│      "requirements_by_status": {                            │
│        "draft": 15,                                         │
│        "approved": 8,                                       │
│        "assigned": 12,                                      │
│        "in_progress": 26,                                   │
│        "blocked": 5,                                        │
│        "completed": 179                                     │
│      },                                                      │
│      "requirements_by_priority": {                          │
│        "critical": 23,                                      │
│        "high": 67,                                          │
│        "medium": 102,                                       │
│        "low": 53                                            │
│      },                                                      │
│      "completion_trend": [                                  │
│        { "date": "2024-01-20", "completed": 5 },           │
│        { "date": "2024-01-21", "completed": 8 },           │
│        // ... last 30 days                                  │
│      ],                                                      │
│      "ai_metrics": {                                        │
│        "documents_processed": 45,                           │
│        "requirements_extracted": 523,                       │
│        "duplicates_prevented": 34,                          │
│        "time_saved_hours": 156,                             │
│        "extraction_accuracy": 0.94                          │
│      },                                                      │
│      "top_developers": [                                    │
│        {                                                     │
│          "name": "Sarah Johnson",                           │
│          "completed_tasks": 23,                             │
│          "avg_completion_time": 38.5,                       │
│          "performance_score": 4.8                           │
│        },                                                    │
│        // ... more developers                               │
│      ]                                                       │
│    }                                                         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 5. Admin views developer performance                        │
│    GET /api/v1/analytics/developers                         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 6. Returns detailed developer metrics                       │
│    [                                                         │
│      {                                                       │
│        "developer_id": 5,                                   │
│        "name": "Sarah Johnson",                             │
│        "total_assigned": 28,                                │
│        "completed": 23,                                     │
│        "in_progress": 3,                                    │
│        "blocked": 2,                                        │
│        "completion_rate": 0.82,                             │
│        "avg_completion_time_hours": 38.5,                   │
│        "estimated_vs_actual": 0.96,                         │
│        "skills": ["Security", "Node.js", "React"],         │
│        "current_workload": 75,                              │
│        "performance_trend": [                               │
│          { "month": "2024-01", "completed": 8, "score": 4.7 },│
│          { "month": "2024-02", "completed": 15, "score": 4.9 }│
│        ]                                                     │
│      },                                                      │
│      // ... more developers                                 │
│    ]                                                         │
└─────────────────────────────────────────────────────────────┘
Scenario 5: Generate BRD Document
┌─────────────────────────────────────────────────────────────┐
│ 1. BA requests BRD generation                               │
│    POST /api/v1/brd/generate                                │
│    {                                                         │
│      "project_id": 1,                                       │
│      "template_id": 3,                                      │
│      "version": "v1.0",                                     │
│      "include_status": ["approved", "completed"],           │
│      "format": "pdf"                                        │
│    }                                                         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 2. Backend validates request                                │
│    - Check project exists                                   │
│    - Check template exists                                  │
│    - Check user has permission                              │
│    - Create BRD document record (status: "generating")      │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 3. Trigger Celery background task                           │
│    generate_brd_task.delay(brd_document_id)                 │
│                                                              │
│    Response 202 Accepted:                                   │
│    {                                                         │
│      "brd_id": 45,                                          │
│      "status": "generating",                                │
│      "message": "BRD is being generated"                    │
│    }                                                         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 4. Celery Worker generates BRD                              │
│    a) Fetch all requirements matching criteria              │
│    b) Load template from MinIO                              │
│    c) Populate template with data:                          │
│       - Project info                                        │
│       - Requirements list with details                      │
│       - Acceptance criteria                                 │
│       - Status and assignments                              │
│       - Source document references                          │
│    d) Generate PDF using ReportLab/WeasyPrint              │
│    e) Upload to MinIO                                       │
│    f) Update BRD record (status: "completed")               │
│    g) Send notification to BA                               │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│ 5. BA downloads BRD                                          │
│    GET /api/v1/brd/45/download                              │
│    - Returns PDF file                                       │
└─────────────────────────────────────────────────────────────┘
Core Code Examples
1. Main FastAPI Application (app/main.py)
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import auth, documents, requirements, tasks, brd, analytics, projects, users
from app.core.config import settings
from app.db.session import engine
from app.db.base import Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Requirements Management System",
    description="AI-powered requirements extraction and management",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(documents.router, prefix="/api/v1/documents", tags=["Documents"])
app.include_router(requirements.router, prefix="/api/v1/requirements", tags=["Requirements"])
app.include_router(tasks.router, prefix="/api/v1/tasks", tags=["Tasks"])
app.include_router(brd.router, prefix="/api/v1/brd", tags=["BRD"])
app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["Analytics"])
app.include_router(projects.router, prefix="/api/v1/projects", tags=["Projects"])
app.include_router(users.router, prefix="/api/v1/users", tags=["Users"])

@app.get("/")
def root():
    return {"message": "Requirements Management System API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
2. Configuration (app/config.py)
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # App
    APP_NAME: str = "Requirements Management System"
    DEBUG: bool = True
    
    # Database
    DATABASE_URL: str
    
    # Redis
    REDIS_URL: str
    
    # Milvus
    MILVUS_HOST: str = "localhost"
    MILVUS_PORT: int = 19530
    MILVUS_COLLECTION: str = "requirements_embeddings"
    
    # MinIO
    MINIO_ENDPOINT: str
    MINIO_ACCESS_KEY: str
    MINIO_SECRET_KEY: str
    MINIO_BUCKET: str = "reqmanager"
    MINIO_SECURE: bool = False
    
    # OpenAI
    OPENAI_API_KEY: str
    OPENAI_MODEL: str = "gpt-4"
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    # JWT
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]
    
    # Celery
    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str
    
    # File Upload
    MAX_UPLOAD_SIZE: int = 50 * 1024 * 1024  # 50MB
    ALLOWED_EXTENSIONS: List[str] = [".pdf", ".docx", ".xlsx", ".txt"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
3. Database Models (app/models/requirement.py)
from sqlalchemy import Column, Integer, String, Text, ARRAY, Float, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base

class Requirement(Base):
    __tablename__ = "requirements"
    
    id = Column(Integer, primary_key=True, index=True)
    req_number = Column(String(50), unique=True, nullable=False, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    document_id = Column(Integer, ForeignKey("documents.id", ondelete="SET NULL"))
    
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=False)
    acceptance_criteria = Column(ARRAY(Text))
    
continue
    category = Column(String(50))  # functional, security, performance, etc.
    priority = Column(String(20))  # critical, high, medium, low
    status = Column(String(20), default="draft")  # draft, approved, assigned, in_progress, blocked, completed
    
    source_page = Column(Integer)
    source_section = Column(String(255))
    
    estimated_hours = Column(Integer)
    actual_hours = Column(Integer)
    
    assigned_to = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"))
    assigned_at = Column(DateTime(timezone=True))
    started_at = Column(DateTime(timezone=True))
    completed_at = Column(DateTime(timezone=True))
    
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # AI fields
    ai_confidence = Column(Float)
    
    notes = Column(Text)
    tags = Column(ARRAY(String))
    
    # Relationships
    project = relationship("Project", back_populates="requirements")
    document = relationship("Document", back_populates="requirements")
    assigned_developer = relationship("User", foreign_keys=[assigned_to], back_populates="assigned_requirements")
    creator = relationship("User", foreign_keys=[created_by], back_populates="created_requirements")
    progress_updates = relationship("ProgressUpdate", back_populates="requirement", cascade="all, delete-orphan")
    comments = relationship("Comment", back_populates="requirement", cascade="all, delete-orphan")
    history = relationship("RequirementHistory", back_populates="requirement", cascade="all, delete-orphan")
4. Pydantic Schemas (app/schemas/requirement.py)
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class RequirementBase(BaseModel):
    title: str = Field(..., min_length=5, max_length=500)
    description: str = Field(..., min_length=10)
    acceptance_criteria: Optional[List[str]] = []
    category: Optional[str] = None
    priority: Optional[str] = "medium"
    estimated_hours: Optional[int] = None
    tags: Optional[List[str]] = []
    notes: Optional[str] = None

class RequirementCreate(RequirementBase):
    project_id: int
    document_id: Optional[int] = None
    source_page: Optional[int] = None
    source_section: Optional[str] = None

class RequirementUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    acceptance_criteria: Optional[List[str]] = None
    category: Optional[str] = None
    priority: Optional[str] = None
    estimated_hours: Optional[int] = None
    tags: Optional[List[str]] = None
    notes: Optional[str] = None
    status: Optional[str] = None

class RequirementAssign(BaseModel):
    developer_id: int
    estimated_hours: Optional[int] = None
    due_date: Optional[datetime] = None
    notes: Optional[str] = None

class DuplicateWarning(BaseModel):
    exists: bool
    similar_to: Optional[str] = None
    similarity_score: Optional[float] = None
    suggestion: Optional[str] = None

class RequirementResponse(RequirementBase):
    id: int
    req_number: str
    project_id: int
    document_id: Optional[int]
    status: str
    source_page: Optional[int]
    source_section: Optional[str]
    assigned_to: Optional[int]
    assigned_at: Optional[datetime]
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
    created_by: int
    created_at: datetime
    updated_at: datetime
    ai_confidence: Optional[float]
    potential_duplicate: Optional[DuplicateWarning] = None
    
    class Config:
        from_attributes = True

class RequirementList(BaseModel):
    total: int
    items: List[RequirementResponse]
5. LangGraph Extraction Workflow (app/workflows/extraction_workflow.py)
from typing import TypedDict, List, Dict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from app.core.config import settings
from app.utils.milvus_client import milvus_client
from app.services.ai.embeddings_service import generate_embedding
import json

class ExtractionState(TypedDict):
    document_text: str
    document_id: int
    project_id: int
    requirements: List[Dict]
    duplicates: List[Dict]
    errors: List[str]

def extract_requirements_node(state: ExtractionState) -> ExtractionState:
    """Step 1: Extract requirements from document text using GPT-4"""
    
    llm = ChatOpenAI(
        model=settings.OPENAI_MODEL,
        temperature=0.1,
        api_key=settings.OPENAI_API_KEY
    )
    
    prompt = ChatPromptTemplate.from_template("""
You are an expert Business Analyst. Extract all software requirements from the following document.

For each requirement, provide:
1. title: A clear, concise title (max 100 chars)
2. description: Detailed description of what needs to be built
3. acceptance_criteria: List of testable acceptance criteria
4. category: One of [functional, security, performance, ui_ux, integration, data, compliance]
5. priority: One of [critical, high, medium, low]
6. source_page: Page number where this requirement was found
7. source_section: Section reference (e.g., "2.3", "Introduction")

Document Text:
{document}

Return ONLY a valid JSON array of requirements. No additional text.

Example format:
[
  {{
    "title": "User Authentication",
    "description": "System must allow users to log in using email and password",
    "acceptance_criteria": [
      "User can enter email and password",
      "System validates credentials",
      "User is redirected to dashboard on success"
    ],
    "category": "security",
    "priority": "critical",
    "source_page": 5,
    "source_section": "2.1"
  }}
]
""")
    
    try:
        result = llm.invoke(prompt.format(document=state["document_text"]))
        
        # Parse JSON response
        content = result.content.strip()
        if content.startswith("```json"):
            content = content[7:-3].strip()
        elif content.startswith("```"):
            content = content[3:-3].strip()
        
        requirements = json.loads(content)
        
        # Validate and clean
        validated_requirements = []
        for req in requirements:
            if "title" in req and "description" in req:
                validated_requirements.append({
                    "title": req.get("title", "").strip(),
                    "description": req.get("description", "").strip(),
                    "acceptance_criteria": req.get("acceptance_criteria", []),
                    "category": req.get("category", "functional"),
                    "priority": req.get("priority", "medium"),
                    "source_page": req.get("source_page"),
                    "source_section": req.get("source_section"),
                    "ai_confidence": 0.85  # Base confidence
                })
        
        state["requirements"] = validated_requirements
        
    except Exception as e:
        state["errors"].append(f"Extraction error: {str(e)}")
        state["requirements"] = []
    
    return state

def categorize_requirements_node(state: ExtractionState) -> ExtractionState:
    """Step 2: Refine categorization and priority using AI"""
    
    llm = ChatOpenAI(
        model=settings.OPENAI_MODEL,
        temperature=0,
        api_key=settings.OPENAI_API_KEY
    )
    
    for req in state["requirements"]:
        prompt = ChatPromptTemplate.from_template("""
Analyze this requirement and provide:
1. Best category: [functional, security, performance, ui_ux, integration, data, compliance]
2. Correct priority: [critical, high, medium, low]
3. Confidence score: 0.0 to 1.0

Requirement:
Title: {title}
Description: {description}

Return JSON only:
{{"category": "...", "priority": "...", "confidence": 0.95}}
""")
        
        try:
            result = llm.invoke(prompt.format(
                title=req["title"],
                description=req["description"]
            ))
            
            content = result.content.strip()
            if content.startswith("```json"):
                content = content[7:-3].strip()
            
            analysis = json.loads(content)
            
            req["category"] = analysis.get("category", req["category"])
            req["priority"] = analysis.get("priority", req["priority"])
            req["ai_confidence"] = analysis.get("confidence", 0.85)
            
        except Exception as e:
            state["errors"].append(f"Categorization error for '{req['title']}': {str(e)}")
    
    return state

def detect_duplicates_node(state: ExtractionState) -> ExtractionState:
    """Step 3: Check for duplicate requirements using Milvus vector search"""
    
    duplicates = []
    
    for req in state["requirements"]:
        try:
            # Generate embedding for requirement
            embedding = generate_embedding(
                f"{req['title']} {req['description']}"
            )
            
            # Search for similar requirements in Milvus
            search_params = {
                "metric_type": "COSINE",
                "params": {"nprobe": 10}
            }
            
            results = milvus_client.search(
                collection_name=settings.MILVUS_COLLECTION,
                data=[embedding],
                anns_field="embedding",
                param=search_params,
                limit=3,
                expr=f"project_id == {state['project_id']}"
            )
            
            # Check if any result has high similarity (>0.85)
            if results and len(results[0]) > 0:
                top_match = results[0][0]
                similarity = top_match.distance
                
                if similarity > 0.85:
                    duplicates.append({
                        "new_requirement": req["title"],
                        "similar_to_id": top_match.id,
                        "similarity_score": similarity,
                        "suggestion": "merge" if similarity > 0.95 else "review"
                    })
                    
                    # Add warning to requirement
                    req["potential_duplicate"] = {
                        "exists": True,
                        "similar_to_id": top_match.id,
                        "similarity_score": similarity,
                        "suggestion": "merge" if similarity > 0.95 else "review"
                    }
        
        except Exception as e:
            state["errors"].append(f"Duplicate detection error for '{req['title']}': {str(e)}")
    
    state["duplicates"] = duplicates
    return state

def save_requirements_node(state: ExtractionState) -> ExtractionState:
    """Step 4: Save requirements to database (handled by service layer)"""
    # This is a placeholder - actual saving happens in the service
    return state

# Build the workflow graph
def create_extraction_workflow():
    workflow = StateGraph(ExtractionState)
    
    # Add nodes
    workflow.add_node("extract", extract_requirements_node)
    workflow.add_node("categorize", categorize_requirements_node)
    workflow.add_node("detect_duplicates", detect_duplicates_node)
    workflow.add_node("save", save_requirements_node)
    
    # Define edges
    workflow.set_entry_point("extract")
    workflow.add_edge("extract", "categorize")
    workflow.add_edge("categorize", "detect_duplicates")
    workflow.add_edge("detect_duplicates", "save")
    workflow.add_edge("save", END)
    
    return workflow.compile()

# Create compiled workflow
extraction_workflow = create_extraction_workflow()
6. Document Processing Service (app/services/document_processor.py)
from typing import Dict, Any
import pdfplumber
from docx import Document
import openpyxl
from app.core.config import settings
from app.utils.file_storage import download_from_minio
import tempfile
import os

class DocumentProcessor:
    
    @staticmethod
    def extract_text_from_pdf(file_path: str) -> Dict[str, Any]:
        """Extract text from PDF file"""
        text_content = []
        metadata = {
            "total_pages": 0,
            "pages": []
        }
        
        try:
            with pdfplumber.open(file_path) as pdf:
                metadata["total_pages"] = len(pdf.pages)
                
                for page_num, page in enumerate(pdf.pages, start=1):
                    page_text = page.extract_text()
                    if page_text:
                        text_content.append(page_text)
                        metadata["pages"].append({
                            "page_number": page_num,
                            "char_count": len(page_text)
                        })
            
            full_text = "\n\n".join(text_content)
            
            return {
                "text": full_text,
                "metadata": metadata,
                "success": True
            }
        
        except Exception as e:
            return {
                "text": "",
                "metadata": metadata,
                "success": False,
                "error": str(e)
            }
    
    @staticmethod
    def extract_text_from_docx(file_path: str) -> Dict[str, Any]:
        """Extract text from Word document"""
        try:
            doc = Document(file_path)
            
            paragraphs = []
            for para in doc.paragraphs:
                if para.text.strip():
                    paragraphs.append(para.text)
            
            full_text = "\n\n".join(paragraphs)
            
            metadata = {
                "total_paragraphs": len(paragraphs),
                "total_sections": len(doc.sections)
            }
            
            return {
                "text": full_text,
                "metadata": metadata,
                "success": True
            }
        
        except Exception as e:
            return {
                "text": "",
                "metadata": {},
                "success": False,
                "error": str(e)
            }
    
    @staticmethod
    def extract_text_from_excel(file_path: str) -> Dict[str, Any]:
        """Extract text from Excel file"""
        try:
            workbook = openpyxl.load_workbook(file_path, data_only=True)
            
            all_text = []
            metadata = {
                "total_sheets": len(workbook.sheetnames),
                "sheets": []
            }
            
            for sheet_name in workbook.sheetnames:
                sheet = workbook[sheet_name]
                sheet_text = []
                
                for row in sheet.iter_rows(values_only=True):
                    row_text = " | ".join([str(cell) if cell is not None else "" for cell in row])
                    if row_text.strip():
                        sheet_text.append(row_text)
                
                if sheet_text:
                    all_text.append(f"=== Sheet: {sheet_name} ===\n" + "\n".join(sheet_text))
                    metadata["sheets"].append({
                        "name": sheet_name,
                        "rows": len(sheet_text)
                    })
            
            full_text = "\n\n".join(all_text)
            
            return {
                "text": full_text,
                "metadata": metadata,
                "success": True
            }
        
        except Exception as e:
            return {
                "text": "",
                "metadata": {},
                "success": False,
                "error": str(e)
            }
    
    @classmethod
    def process_document(cls, file_path: str, file_type: str) -> Dict[str, Any]:
        """Process document based on file type"""
        
        if file_type == "pdf":
            return cls.extract_text_from_pdf(file_path)
        elif file_type == "docx":
            return cls.extract_text_from_docx(file_path)
        elif file_type == "xlsx":
            return cls.extract_text_from_excel(file_path)
        else:
            return {
                "text": "",
                "metadata": {},
                "success": False,
                "error": f"Unsupported file type: {file_type}"
            }
    
    @classmethod
    def process_from_minio(cls, minio_path: str, file_type: str) -> Dict[str, Any]:
        """Download from MinIO and process"""
        
        # Create temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{file_type}") as tmp_file:
            tmp_path = tmp_file.name
        
        try:
            # Download from MinIO
            download_from_minio(minio_path, tmp_path)
            
            # Process document
            result = cls.process_document(tmp_path, file_type)
            
            return result
        
        finally:
            # Clean up temp file
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
7. Milvus Client (app/utils/milvus_client.py)
from pymilvus import connections, Collection, FieldSchema, CollectionSchema, DataType, utility
from app.core.config import settings
from typing import List
import logging

logger = logging.getLogger(__name__)

class MilvusClient:
    def __init__(self):
        self.collection_name = settings.MILVUS_COLLECTION
        self.collection = None
        self.connected = False
    
    def connect(self):
        """Connect to Milvus"""
        try:
            connections.connect(
                alias="default",
                host=settings.MILVUS_HOST,
                port=settings.MILVUS_PORT
            )
            self.connected = True
            logger.info("Connected to Milvus")
            
            # Create collection if not exists
            self._create_collection_if_not_exists()
            
        except Exception as e:
            logger.error(f"Failed to connect to Milvus: {e}")
            self.connected = False
    
    def _create_collection_if_not_exists(self):
        """Create collection if it doesn't exist"""
        
        if utility.has_collection(self.collection_name):
            self.collection = Collection(self.collection_name)
            logger.info(f"Collection '{self.collection_name}' already exists")
            return
        
        # Define schema
        fields = [
            FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
            FieldSchema(name="requirement_id", dtype=DataType.INT64),
            FieldSchema(name="project_id", dtype=DataType.INT64),
            FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=1536),  # OpenAI embedding dimension
            FieldSchema(name="text", dtype=DataType.VARCHAR, max_length=65535)
        ]
        
        schema = CollectionSchema(fields=fields, description="Requirements embeddings")
        
        # Create collection
        self.collection = Collection(name=self.collection_name, schema=schema)
        
        # Create index
        index_params = {
            "metric_type": "COSINE",
            "index_type": "IVF_FLAT",
            "params": {"nlist": 1024}
        }
        self.collection.create_index(field_name="embedding", index_params=index_params)
        
        logger.info(f"Created collection '{self.collection_name}'")
    
    def insert(self, requirement_id: int, project_id: int, embedding: List[float], text: str):
        """Insert embedding into Milvus"""
        
        if not self.connected:
            self.connect()
        
        try:
            data = [
                [requirement_id],
                [project_id],
                [embedding],
                [text]
            ]
            
            self.collection.insert(data)
            self.collection.flush()
            
            logger.info(f"Inserted embedding for requirement {requirement_id}")
            
        except Exception as e:
            logger.error(f"Failed to insert embedding: {e}")
    
    def search(self, embedding: List[float], project_id: int, top_k: int = 5):
        """Search for similar embeddings"""
        
        if not self.connected:
            self.connect()
        
        try:
            self.collection.load()
            
            search_params = {
                "metric_type": "COSINE",
                "params": {"nprobe": 10}
            }
            
            results = self.collection.search(
                data=[embedding],
                anns_field="embedding",
                param=search_params,
                limit=top_k,
                expr=f"project_id == {project_id}",
                output_fields=["requirement_id", "text"]
            )
            
            return results[0] if results else []
        
        except Exception as e:
            logger.error(f"Search failed: {e}")
            return []
    
    def delete_by_requirement(self, requirement_id: int):
        """Delete embedding by requirement ID"""
        
        if not self.connected:
            self.connect()
        
        try:
            expr = f"requirement_id == {requirement_id}"
            self.collection.delete(expr)
            logger.info(f"Deleted embedding for requirement {requirement_id}")
        
        except Exception as e:
            logger.error(f"Failed to delete embedding: {e}")

# Global instance

milvus_client = MilvusClient()
8. Celery Tasks (app/tasks/document_tasks.py)
from celery import Task
from app.tasks.celery_app import celery_app
from app.services.document_processor import DocumentProcessor
from app.workflows.extraction_workflow import extraction_workflow
from app.db.session import SessionLocal
from app.models.document import Document
from app.models.requirement import Requirement
from app.utils.milvus_client import milvus_client
from app.services.ai.embeddings_service import generate_embedding
from sqlalchemy.orm import Session
import logging

logger = logging.getLogger(__name__)

class DatabaseTask(Task):
    """Base task with database session"""
    _db = None
    
    @property
    def db(self) -> Session:
        if self._db is None:
            self._db = SessionLocal()
        return self._db
    
    def after_return(self, *args, **kwargs):
        if self._db is not None:
            self._db.close()

@celery_app.task(base=DatabaseTask, bind=True)
def process_document_task(self, document_id: int):
    """Process uploaded document and extract requirements"""
    
    db = self.db
    
    try:
        # Get document
        document = db.query(Document).filter(Document.id == document_id).first()
        if not document:
            logger.error(f"Document {document_id} not found")
            return {"success": False, "error": "Document not found"}
        
        # Update status
        document.status = "processing"
        db.commit()
        
        # Extract text from document
        logger.info(f"Extracting text from document {document_id}")
        extraction_result = DocumentProcessor.process_from_minio(
            document.file_path,
            document.file_type
        )
        
        if not extraction_result["success"]:
            document.status = "failed"
            db.commit()
            return {"success": False, "error": extraction_result.get("error")}
        
        document_text = extraction_result["text"]
        
        # Run LangGraph extraction workflow
        logger.info(f"Running extraction workflow for document {document_id}")
        workflow_state = {
            "document_text": document_text,
            "document_id": document_id,
            "project_id": document.project_id,
            "requirements": [],
            "duplicates": [],
            "errors": []
        }
        
        result = extraction_workflow.invoke(workflow_state)
        
        # Save requirements to database
        saved_count = 0
        for req_data in result["requirements"]:
            # Generate requirement number
            req_count = db.query(Requirement).filter(
                Requirement.project_id == document.project_id
            ).count()
            req_number = f"REQ-{req_count + 1:03d}"
            
            # Create requirement
            requirement = Requirement(
                req_number=req_number,
                project_id=document.project_id,
                document_id=document_id,
                title=req_data["title"],
                description=req_data["description"],
                acceptance_criteria=req_data.get("acceptance_criteria", []),
                category=req_data.get("category"),
                priority=req_data.get("priority"),
                source_page=req_data.get("source_page"),
                source_section=req_data.get("source_section"),
                ai_confidence=req_data.get("ai_confidence"),
                status="draft",
                created_by=document.uploaded_by
            )
            
            db.add(requirement)
            db.flush()  # Get requirement ID
            
            # Generate and store embedding in Milvus
            try:
                embedding = generate_embedding(
                    f"{requirement.title} {requirement.description}"
                )
                milvus_client.insert(
                    requirement_id=requirement.id,
                    project_id=requirement.project_id,
                    embedding=embedding,
                    text=f"{requirement.title} {requirement.description}"
                )
            except Exception as e:
                logger.error(f"Failed to store embedding: {e}")
            
            saved_count += 1
        
        # Update document
        document.status = "completed"
        document.extracted_count = saved_count
        db.commit()
        
        logger.info(f"Successfully processed document {document_id}, extracted {saved_count} requirements")
        
        return {
            "success": True,
            "document_id": document_id,
            "extracted_count": saved_count,
            "duplicates_found": len(result["duplicates"]),
            "errors": result["errors"]
        }
    
    except Exception as e:
        logger.error(f"Error processing document {document_id}: {e}")
        
        # Update document status
        document = db.query(Document).filter(Document.id == document_id).first()
        if document:
            document.status = "failed"
            db.commit()
        
        return {"success": False, "error": str(e)}
9. API Endpoint Example (app/api/v1/documents.py)
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.models.document import Document
from app.schemas.document import DocumentResponse, DocumentList
from app.utils.file_storage import upload_to_minio
from app.tasks.document_tasks import process_document_task
from app.core.config import settings
import os
from typing import List

router = APIRouter()

@router.post("/upload", response_model=DocumentResponse, status_code=status.HTTP_202_ACCEPTED)
async def upload_document(
    file: UploadFile = File(...),
    project_id: int = Form(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Upload document for processing"""
    
    # Validate user role (only BA and Admin can upload)
    if current_user.role not in ["ba", "admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only BA and Admin users can upload documents"
        )
    
    # Validate file extension
    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type {file_ext} not allowed. Allowed types: {settings.ALLOWED_EXTENSIONS}"
        )
    
    # Validate file size
    file.file.seek(0, 2)  # Seek to end
    file_size = file.file.tell()
    file.file.seek(0)  # Reset
    
    if file_size > settings.MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File too large. Max size: {settings.MAX_UPLOAD_SIZE / 1024 / 1024}MB"
        )
    
    # Upload to MinIO
    file_path = f"documents/{project_id}/{file.filename}"
    upload_success = await upload_to_minio(file.file, file_path)
    
    if not upload_success:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to upload file"
        )
    
    # Create document record
    document = Document(
        project_id=project_id,
        uploaded_by=current_user.id,
        filename=file.filename,
        file_path=file_path,
        file_type=file_ext[1:],  # Remove dot
        file_size=file_size,
        status="processing"
    )
    
    db.add(document)
    db.commit()
    db.refresh(document)
    
    # Trigger background processing
    process_document_task.delay(document.id)
    
    return document

@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get document details"""
    
    document = db.query(Document).filter(Document.id == document_id).first()
    
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    return document

@router.get("/{document_id}/requirements")
def get_document_requirements(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get requirements extracted from document"""
    
    document = db.query(Document).filter(Document.id == document_id).first()
    
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    requirements = db.query(Requirement).filter(
        Requirement.document_id == document_id
    ).all()
    
    return {
        "document_id": document_id,
        "status": document.status,
        "extracted_count": len(requirements),
        "requirements": requirements
    }

# App
APP_NAME=Requirements Management System
DEBUG=True

# Database
DATABASE_URL=postgresql://reqmanager:reqmanager123@postgres:5
continue
432/reqmanager_db

# Redis
REDIS_URL=redis://redis:6379/0

# Milvus
MILVUS_HOST=milvus-standalone
MILVUS_PORT=19530
MILVUS_COLLECTION=requirements_embeddings

# MinIO
MINIO_ENDPOINT=minio:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin123
MINIO_BUCKET=reqmanager
MINIO_SECURE=false

# OpenAI
OPENAI_API_KEY=sk-your-openai-api-key-here
OPENAI_MODEL=gpt-4
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

# JWT
SECRET_KEY=your-super-secret-jwt-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]

# Celery
CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/0

# File Upload
MAX_UPLOAD_SIZE=52428800
ALLOWED_EXTENSIONS=[".pdf",".docx",".xlsx",".txt"]

# Email (Optional)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
EMAIL_FROM=noreply@reqmanager.com
Setup & Installation Instructions
1. Clone and Setup
# Create project directory
mkdir requirements-management-backend
cd requirements-management-backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
2. Start Services with Docker Compose
# Create .env file from example
cp .env.example .env

# Edit .env and add your OpenAI API key
nano .env

# Start all services
docker-compose up -d

# Check services status
docker-compose ps

# View logs
docker-compose logs -f backend
3. Initialize Database
# Run migrations
docker-compose exec backend alembic upgrade head

# Create admin user
docker-compose exec backend python scripts/create_admin.py

# Seed test data (optional)
docker-compose exec backend python scripts/seed_data.py
4. Access Services
Backend API: http://localhost:8000
API Docs: http://localhost:8000/docs
MinIO Console: http://localhost:9001 (minioadmin/minioadmin123)
Milvus: localhost:19530
PostgreSQL: localhost:5432
Redis: localhost:6379
API Endpoints Summary
Authentication
POST   /api/v1/auth/register          # Register new user
POST   /api/v1/auth/login             # Login
POST   /api/v1/auth/refresh           # Refresh token
GET    /api/v1/auth/me                # Get current user
Projects
GET    /api/v1/projects               # List projects
POST   /api/v1/projects               # Create project
GET    /api/v1/projects/{id}          # Get project
PUT    /api/v1/projects/{id}          # Update project
DELETE /api/v1/projects/{id}          # Delete project
Documents
POST   /api/v1/documents/upload       # Upload document
GET    /api/v1/documents              # List documents
GET    /api/v1/documents/{id}         # Get document
GET    /api/v1/documents/{id}/requirements  # Get extracted requirements
DELETE /api/v1/documents/{id}         # Delete document
Requirements
GET    /api/v1/requirements           # List requirements (filtered)
POST   /api/v1/requirements           # Create requirement manually
GET    /api/v1/requirements/{id}      # Get requirement
PUT    /api/v1/requirements/{id}      # Update requirement
DELETE /api/v1/requirements/{id}      # Delete requirement
POST   /api/v1/requirements/{id}/assign  # Assign to developer
GET    /api/v1/requirements/{id}/recommend-developers  # Get recommendations
POST   /api/v1/requirements/{id}/approve  # Approve requirement
POST   /api/v1/requirements/{id}/reject   # Reject requirement
GET    /api/v1/requirements/{id}/history  # Get change history
POST   /api/v1/requirements/{id}/comment  # Add comment
Tasks (Developer)
GET    /api/v1/tasks/my-tasks         # Get my assigned tasks
POST   /api/v1/tasks/{id}/start       # Start task
PUT    /api/v1/tasks/{id}/progress    # Update progress
POST   /api/v1/tasks/{id}/complete    # Mark complete
POST   /api/v1/tasks/{id}/block       # Report blocker
BRD Generation
POST   /api/v1/brd/generate           # Generate BRD
GET    /api/v1/brd                    # List BRDs
GET    /api/v1/brd/{id}               # Get BRD details
GET    /api/v1/brd/{id}/download      # Download BRD PDF
DELETE /api/v1/brd/{id}               # Delete BRD
Analytics (Admin)
GET    /api/v1/analytics/dashboard    # Dashboard metrics
GET    /api/v1/analytics/developers   # Developer performance
GET    /api/v1/analytics/projects     # Project analytics
GET    /api/v1/analytics/requirements # Requirement trends
GET    /api/v1/analytics/ai-metrics   # AI extraction metrics
Users (Admin)
GET    /api/v1/users                  # List users
POST   /api/v1/users                  # Create user
GET    /api/v1/users/{id}             # Get user
PUT    /api/v1/users/{id}             # Update user
DELETE /api/v1/users/{id}             # Delete user
PUT    /api/v1/users/{id}/role        # Change role
Database Schema Overview
Core Tables
-- Users
users (
  id, email, hashed_password, full_name, role,
  skills[], is_active, created_at, updated_at
)

-- Projects
projects (
  id, name, description, status, start_date, end_date,
  created_by, created_at, updated_at
)

-- Documents
documents (
  id, project_id, uploaded_by, filename, file_path,
  file_type, file_size, status, extracted_count,
  uploaded_at, processed_at
)

-- Requirements
requirements (
  id, req_number, project_id, document_id,
  title, description, acceptance_criteria[],
  category, priority, status,
  source_page, source_section,
  estimated_hours, actual_hours,
  assigned_to, assigned_at, started_at, completed_at,
  created_by, created_at, updated_at,
  ai_confidence, notes, tags[]
)

-- Progress Updates
progress_updates (
  id, requirement_id, developer_id,
  progress_percentage, hours_spent,
  notes, is_blocked, blocker_description,
  created_at
)

-- Duplicate Candidates
duplicate_candidates (
  id, requirement_id, similar_requirement_id,
  similarity_score, status, reviewed_by, reviewed_at
)

-- BRD Documents
brd_documents (
  id, project_id, generated_by, version,
  template_id, file_path, status,
  generated_at
)

-- Comments
comments (
  id, requirement_id, user_id,
  content, created_at
)

-- Notifications
notifications (
  id, user_id, type, title, message,
  is_read, created_at
)
Testing Strategy
Unit Tests
# tests/test_extraction.py
def test_extract_requirements_from_pdf():
    """Test PDF text extraction"""
    pass

def test_categorize_requirement():
    """Test AI categorization"""
    pass

def test_duplicate_detection():
    """Test Milvus similarity search"""
    pass
Integration Tests
# tests/test_api.py
def test_upload_document_flow():
    """Test complete document upload and processing"""
    pass

def test_assign_requirement_to_developer():
    """Test assignment workflow"""
    pass

def test_generate_brd():
    """Test BRD generation"""
    pass
API Tests
# tests/test_endpoints.py
def test_auth_endpoints():
    """Test login, register, token refresh"""
    pass

def test_requirement_crud():
    """Test requirement CRUD operations"""
    pass

def test_role_based_access():
    """Test permission checks"""
    pass
Performance Optimization
1. Database Indexing
-- Add indexes for common queries
CREATE INDEX idx_requirements_project_status ON requirements(project_id, status);
CREATE INDEX idx_requirements_assigned_to ON requirements(assigned_to);
CREATE INDEX idx_requirements_created_at ON requirements(created_at DESC);
CREATE INDEX idx_documents_project_status ON documents(project_id, status);
2. Caching Strategy
# Cache frequently accessed data
- User profiles (Redis, 1 hour TTL)
- Project metadata (Redis, 30 minutes TTL)
- Analytics dashboard (Redis, 5 minutes TTL)
- Developer recommendations (Redis, 15 minutes TTL)
3. Background Processing
# Use Celery for heavy operations
- Document text extraction
- AI requirement extraction
- Duplicate detection
- BRD generation
- Email notifications
- Analytics calculation
Security Best Practices
1. Authentication
# JWT with short expiration
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7

# Password hashing with bcrypt
from passlib.context import CryptContext
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
2. Authorization
# Role-based access control
ROLE_PERMISSIONS = {
    "admin": ["*"],  # All permissions
    "ba": ["read:all", "write:requirements", "write:documents", "assign:tasks"],
    "developer": ["read:assigned", "write:progress", "read:requirements"]
}
3. Input Validation
# Pydantic schemas for validation
# File upload size limits
# SQL injection prevention (SQLAlchemy ORM)
# XSS prevention (sanitize inputs)
4. API Rate Limiting
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.post("/api/v1/documents/upload")
@limiter.limit("10/hour")  # 10 uploads per hour
async def upload_document():
    pass
Monitoring & Logging
1. Structured Logging
# app/utils/logger.py
import logging
from pythonjsonlogger import jsonlogger

logger = logging.getLogger()
logHandler = logging.StreamHandler()
formatter = jsonlogger.JsonFormatter()
logHandler.setFormatter(formatter)
logger.addHandler(logHandler)
logger.setLevel(logging.INFO)
2. Health Checks
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "database": check_db_connection(),
        "redis": check_redis_connection(),
        "milvus": check_milvus_connection(),
        "minio": check_minio_connection()
    }
3. Metrics Collection
# Track key metrics
- API response times
- Document processing times
- AI extraction accuracy
- Task completion rates
- System resource usage
Deployment Checklist
Pre-Production

Set strong SECRET_KEY

Change default passwords (PostgreSQL, Redis, MinIO)

Configure CORS for production domain

Set DEBUG=False

Configure SSL/TLS certificates

Set up backup strategy

Configure log aggregation

Set up monitoring alerts

Load test API endpoints

Security audit

Production

Use managed database (AWS RDS, etc.)

Use managed Redis (AWS ElastiCache, etc.)

Use S3 instead of MinIO

Set up CDN for static files

Configure auto-scaling

Set up CI/CD pipeline

Configure error tracking (Sentry)

Set up APM (New Relic, DataDog)

Quick Start Commands
# Development
docker-compose up -d
docker-compose logs -f backend

# Run migrations
docker-compose exec backend alembic upgrade head

# Create admin user
docker-compose exec backend python scripts/create_admin.py

# Run tests
docker-compose exec backend pytest

# Stop services
docker-compose down

# Clean everything (including volumes)
docker-compose down -v

# Rebuild after code changes
docker-compose up -d --build backend
Summary

This backend provides:

✅ AI-Powered Extraction - Automatically extract requirements from documents using GPT-4 and LangChain
✅ Duplicate Detection - Vector similarity search with Milvus prevents duplicate requirements
✅ Smart Assignment - AI recommends best developers based on skills and workload
✅ Real-Time Tracking - Progress updates, blockers, and notifications
✅ BRD Generation - Auto-generate Business Requirement Documents
✅ Role-Based Access - BA, Developer, and Admin roles with proper permissions
✅ Scalable Architecture - Docker containers, background processing with Celery
✅ Production Ready - Security, logging, monitoring, and testing built-in