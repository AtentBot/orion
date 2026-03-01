"""Gerador de models SQLAlchemy + database config."""
from orion.models import GeneratedFile, ProjectPlan

def generate_database_files(plan: ProjectPlan) -> list[GeneratedFile]:
    return [
        GeneratedFile(path="backend/src/database.py", content=_database()),
        GeneratedFile(path="backend/src/models.py", content=_models(plan)),
        GeneratedFile(path="backend/scripts/seed.py", content=_seed(plan)),
    ]

def _database() -> str:
    return '''"""SQLAlchemy 2.0 async config."""
import os
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./app.db")
engine = create_async_engine(DATABASE_URL, echo=False)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

async def get_db():
    async with async_session() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise

async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
'''

def _models(plan: ProjectPlan) -> str:
    lines = [
        '"""SQLAlchemy 2.0 Models — gerado pelo ORION."""',
        'from datetime import datetime', 'from uuid import uuid4',
        'from sqlalchemy import String, Integer, Float, Boolean, Text, ForeignKey, DateTime, func',
        'from sqlalchemy.orm import Mapped, mapped_column, relationship',
        'from src.database import Base', '',
    ]
    type_map = {"string":"String(255)","text":"Text","integer":"Integer","float":"Float","boolean":"Boolean","email":"String(255)","date":"DateTime"}
    for e in plan.entities:
        cn = e.name.replace(" ",""); tn = e.name.lower().replace(" ","_")+"s"
        lines += [f'class {cn}(Base):', f'    """Model {e.name}."""', f'    __tablename__ = "{tn}"', '',
                  f'    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))']
        for f in e.fields:
            st = type_map.get(f.field_type, "String(255)")
            lines.append(f'    {f.name}: Mapped[str] = mapped_column({st}, nullable={not f.required})')
        for r in e.relationships:
            tt = r.target.lower().replace(" ","_")+"s"
            lines.append(f'    {r.field_name or r.target.lower()+"_id"}: Mapped[str|None] = mapped_column(ForeignKey("{tt}.id"), nullable=True)')
        lines += ['    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())',
                  '    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())', '', '']
    lines += ['class User(Base):', '    """Usuário com auth JWT."""', '    __tablename__ = "users"', '',
              '    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))',
              '    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)',
              '    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)',
              '    full_name: Mapped[str] = mapped_column(String(200), nullable=False)',
              '    role: Mapped[str] = mapped_column(String(50), default="user")',
              '    is_active: Mapped[bool] = mapped_column(Boolean, default=True)',
              '    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())',
              '    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())', '']
    return "\n".join(lines)

def _seed(plan: ProjectPlan) -> str:
    return f'"""Seed dados iniciais."""\nimport asyncio\nfrom src.database import async_session, init_db\nfrom src.models import User\n\nasync def seed():\n    await init_db()\n    async with async_session() as s:\n        s.add(User(email="admin@{plan.project_name}.com", hashed_password="$2b$12$hash", full_name="Admin", role="admin"))\n        await s.commit()\n        print("Seed OK")\n\nif __name__=="__main__": asyncio.run(seed())\n'
