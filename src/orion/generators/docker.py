"""Gerador Dockerfile + docker-compose para projeto gerado."""
from orion.models import GeneratedFile, ProjectPlan

def generate_docker_files(plan: ProjectPlan) -> list[GeneratedFile]:
    db = plan.project_name.replace("-","_")+"_db"
    return [
        GeneratedFile(path="backend/Dockerfile", content=f"FROM python:3.12-slim AS builder\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install --no-cache-dir -r requirements.txt\nCOPY . .\n\nFROM python:3.12-slim\nWORKDIR /app\nRUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*\nCOPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages\nCOPY --from=builder /usr/local/bin /usr/local/bin\nCOPY --from=builder /app /app\nEXPOSE 8000\nHEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD curl -f http://localhost:8000/health || exit 1\nCMD [\"uvicorn\",\"src.main:app\",\"--host\",\"0.0.0.0\",\"--port\",\"8000\"]"),
        GeneratedFile(path="docker-compose.yml", language="yaml", content=f'version: "3.9"\nservices:\n  db:\n    image: postgres:16-alpine\n    environment:\n      POSTGRES_DB: {db}\n      POSTGRES_USER: orion\n      POSTGRES_PASSWORD: orion_secret\n    volumes: [pgdata:/var/lib/postgresql/data]\n    ports: ["5432:5432"]\n    healthcheck:\n      test: ["CMD-SHELL","pg_isready -U orion"]\n      interval: 5s\n      retries: 5\n  backend:\n    build: ./backend\n    env_file: .env\n    ports: ["8000:8000"]\n    depends_on:\n      db: {{condition: service_healthy}}\n  frontend:\n    build: ./frontend\n    ports: ["3000:80"]\n    depends_on: [backend]\nvolumes:\n  pgdata:'),
        GeneratedFile(path="backend/.dockerignore", content="__pycache__\n*.pyc\n.env\n.git\n"),
    ]
