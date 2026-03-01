"""Gerador backend FastAPI: auth + CRUD por entidade."""
from orion.models import GeneratedFile, ProjectPlan, EntityDefinition

def generate_backend_files(plan: ProjectPlan) -> list[GeneratedFile]:
    files = [
        GeneratedFile(path="backend/src/__init__.py", content=""),
        GeneratedFile(path="backend/src/config.py", content='"""Config."""\nimport os\nSECRET_KEY=os.getenv("SECRET_KEY","orion-dev-secret")\nALGORITHM="HS256"\nACCESS_TOKEN_EXPIRE=1440\n'),
        GeneratedFile(path="backend/src/auth.py", content=_auth()),
        GeneratedFile(path="backend/src/main.py", content=_main(plan)),
        GeneratedFile(path="backend/requirements.txt", content="fastapi>=0.110.0\nuvicorn[standard]>=0.27.0\nhttpx>=0.27.0\npydantic>=2.6.0\nsqlalchemy[asyncio]>=2.0.25\naiosqlite>=0.20.0\npython-jose[cryptography]>=3.3.0\npasslib[bcrypt]>=1.7.4\npython-multipart>=0.0.9\nemail-validator>=2.1.0\n"),
        GeneratedFile(path="backend/src/schemas/__init__.py", content=""),
        GeneratedFile(path="backend/src/routers/__init__.py", content=""),
        GeneratedFile(path="backend/src/routers/auth.py", content=_auth_router()),
    ]
    for e in plan.entities:
        files.extend(_entity_files(e, plan))
    return files

def _auth() -> str:
    return '''"""Auth JWT + bcrypt."""
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE
from src.database import get_db
from src.models import User

pwd_ctx = CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__rounds=12)
oauth2 = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

def hash_pw(pw: str) -> str: return pwd_ctx.hash(pw)
def verify_pw(plain: str, hashed: str) -> bool: return pwd_ctx.verify(plain, hashed)

def create_token(data: dict, expires: timedelta|None=None) -> str:
    d = data.copy()
    d["exp"] = datetime.now(timezone.utc) + (expires or timedelta(minutes=ACCESS_TOKEN_EXPIRE))
    return jwt.encode(d, SECRET_KEY, algorithm=ALGORITHM)

async def get_current_user(token: str=Depends(oauth2), db: AsyncSession=Depends(get_db)) -> User:
    exc = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token inválido")
    try:
        uid = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM]).get("sub")
        if not uid: raise exc
    except JWTError: raise exc
    r = await db.execute(select(User).where(User.id==uid))
    u = r.scalar_one_or_none()
    if not u: raise exc
    return u
'''

def _auth_router() -> str:
    return '''"""Endpoints de autenticação."""
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel
from src.database import get_db
from src.models import User
from src.auth import hash_pw, verify_pw, create_token, get_current_user

router = APIRouter()

class RegisterReq(BaseModel):
    email: str; password: str; full_name: str
class TokenResp(BaseModel):
    access_token: str; token_type: str="bearer"
class UserResp(BaseModel):
    id: str; email: str; full_name: str; role: str

@router.post("/register", response_model=UserResp, status_code=201)
async def register(data: RegisterReq, db: AsyncSession=Depends(get_db)):
    if (await db.execute(select(User).where(User.email==data.email))).scalar_one_or_none():
        raise HTTPException(400, "Email já cadastrado")
    u = User(email=data.email, hashed_password=hash_pw(data.password), full_name=data.full_name)
    db.add(u); await db.commit(); await db.refresh(u)
    return UserResp(id=u.id, email=u.email, full_name=u.full_name, role=u.role)

@router.post("/login", response_model=TokenResp)
async def login(form: OAuth2PasswordRequestForm=Depends(), db: AsyncSession=Depends(get_db)):
    r = await db.execute(select(User).where(User.email==form.username))
    u = r.scalar_one_or_none()
    if not u or not verify_pw(form.password, u.hashed_password):
        raise HTTPException(401, "Credenciais inválidas")
    return TokenResp(access_token=create_token({"sub": u.id}))

@router.get("/me", response_model=UserResp)
async def me(user: User=Depends(get_current_user)):
    return UserResp(id=user.id, email=user.email, full_name=user.full_name, role=user.role)
'''

def _main(plan: ProjectPlan) -> str:
    ri = "\n".join(f"from src.routers.{e.name.lower().replace(' ','_')} import router as {e.name.lower().replace(' ','_')}_r" for e in plan.entities)
    inc = "\n    ".join(f'app.include_router({e.name.lower().replace(" ","_")}_r, prefix="/api/{e.name.lower().replace(" ","_")}s", tags=["{e.name}"])' for e in plan.entities)
    n = plan.display_name or plan.project_name
    return f'"""FastAPI — {n}."""\nfrom contextlib import asynccontextmanager\nfrom fastapi import FastAPI\nfrom fastapi.middleware.cors import CORSMiddleware\nfrom src.database import init_db\nfrom src.routers.auth import router as auth_r\n{ri}\n\n@asynccontextmanager\nasync def lifespan(app: FastAPI):\n    await init_db()\n    yield\n\ndef create_app() -> FastAPI:\n    app = FastAPI(title="{n}", version="1.0.0", lifespan=lifespan)\n    app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])\n    app.include_router(auth_r, prefix="/api/auth", tags=["Auth"])\n    {inc}\n    @app.get("/health")\n    async def health(): return {{"status":"ok"}}\n    return app\n\napp = create_app()\n'

def _entity_files(entity: EntityDefinition, plan: ProjectPlan) -> list[GeneratedFile]:
    n = entity.name; slug = n.lower().replace(" ","_"); cn = n.replace(" ","")
    fc = "\n".join(f"    {f.name}: str" + ("" if f.required else " | None = None") for f in entity.fields) or "    pass"
    fu = "\n".join(f"    {f.name}: str | None = None" for f in entity.fields) or "    pass"
    return [
        GeneratedFile(path=f"backend/src/schemas/{slug}.py", content=f'"""Schemas {n}."""\nfrom pydantic import BaseModel, ConfigDict\nfrom datetime import datetime\n\nclass {cn}Create(BaseModel):\n{fc}\n\nclass {cn}Update(BaseModel):\n{fu}\n\nclass {cn}Response(BaseModel):\n    model_config = ConfigDict(from_attributes=True)\n    id: str\n{fc}\n    created_at: datetime\n    updated_at: datetime\n\nclass {cn}ListResponse(BaseModel):\n    items: list[{cn}Response]\n    total: int; page: int; per_page: int\n'),
        GeneratedFile(path=f"backend/src/routers/{slug}.py", content=f'"""CRUD {n}."""\nfrom fastapi import APIRouter, Depends, HTTPException, Query\nfrom sqlalchemy.ext.asyncio import AsyncSession\nfrom sqlalchemy import select, func\nfrom src.database import get_db\nfrom src.models import {cn}, User\nfrom src.schemas.{slug} import {cn}Create, {cn}Update, {cn}Response, {cn}ListResponse\nfrom src.auth import get_current_user\n\nrouter = APIRouter()\n\n@router.get("/", response_model={cn}ListResponse)\nasync def listar(page: int=Query(1,ge=1), per_page: int=Query(20,ge=1,le=100), db: AsyncSession=Depends(get_db), user: User=Depends(get_current_user)):\n    offset=(page-1)*per_page\n    r=await db.execute(select({cn}).offset(offset).limit(per_page))\n    items=r.scalars().all()\n    c=await db.execute(select(func.count({cn}.id))); total=c.scalar() or 0\n    return {cn}ListResponse(items=items, total=total, page=page, per_page=per_page)\n\n@router.post("/", response_model={cn}Response, status_code=201)\nasync def criar(data: {cn}Create, db: AsyncSession=Depends(get_db), user: User=Depends(get_current_user)):\n    obj={cn}(**data.model_dump()); db.add(obj); await db.commit(); await db.refresh(obj); return obj\n\n@router.get("/{{item_id}}", response_model={cn}Response)\nasync def buscar(item_id: str, db: AsyncSession=Depends(get_db), user: User=Depends(get_current_user)):\n    r=await db.execute(select({cn}).where({cn}.id==item_id)); obj=r.scalar_one_or_none()\n    if not obj: raise HTTPException(404, "{n} não encontrado")\n    return obj\n\n@router.put("/{{item_id}}", response_model={cn}Response)\nasync def atualizar(item_id: str, data: {cn}Update, db: AsyncSession=Depends(get_db), user: User=Depends(get_current_user)):\n    r=await db.execute(select({cn}).where({cn}.id==item_id)); obj=r.scalar_one_or_none()\n    if not obj: raise HTTPException(404, "{n} não encontrado")\n    for k,v in data.model_dump(exclude_unset=True).items(): setattr(obj,k,v)\n    await db.commit(); await db.refresh(obj); return obj\n\n@router.delete("/{{item_id}}", status_code=204)\nasync def excluir(item_id: str, db: AsyncSession=Depends(get_db), user: User=Depends(get_current_user)):\n    r=await db.execute(select({cn}).where({cn}.id==item_id)); obj=r.scalar_one_or_none()\n    if not obj: raise HTTPException(404, "{n} não encontrado")\n    await db.delete(obj); await db.commit()\n'),
    ]
