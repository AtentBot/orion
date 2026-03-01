"""Gerador README.md."""
from orion.models import GeneratedFile, ProjectPlan

def generate_readme(plan: ProjectPlan) -> GeneratedFile:
    n = plan.display_name or plan.project_name
    et = "\n".join(f"| {e.name} | {e.description} | {len(e.fields)} |" for e in plan.entities)
    ep = "\n".join(f"| GET/POST/PUT/DELETE | /api/{e.name.lower().replace(' ','_')}s | CRUD {e.name} |" for e in plan.entities)
    return GeneratedFile(path="README.md", language="markdown", content=f"""# {n}

> {plan.description}

## Quick Start
```bash
cp .env.example .env  # Edite com suas credenciais
docker compose up --build -d
```

## Endpoints
| Método | Rota | Descrição |
|--------|------|-----------|
| POST | /api/auth/register | Registro |
| POST | /api/auth/login | Login JWT |
| GET | /api/auth/me | Perfil |
{ep}

## Entidades
| Nome | Descrição | Campos |
|------|-----------|--------|
{et}

## Stack
- **Backend:** Python 3.12, FastAPI, SQLAlchemy 2.0, Pydantic v2, JWT+bcrypt
- **Frontend:** React 18, TypeScript strict, Tailwind CSS, Vite 5
- **Database:** PostgreSQL 16
- **Deploy:** Docker Compose

---
🤖 **Gerado pelo ORION AI Voice Agent v2.0**
""")
