import bcrypt as _bcrypt
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.user import User
from app.schemas.auth import RegisterRequest, LoginRequest, AuthResponse, UserInfo
from app.auth.jwt import create_access_token
from app.auth.deps import get_current_user
from loguru import logger

router = APIRouter(prefix="/api/auth", tags=["认证"])


def _hash_password(password: str) -> str:
    return _bcrypt.hashpw(password.encode(), _bcrypt.gensalt()).decode()


def _verify_password(password: str, hashed: str) -> bool:
    return _bcrypt.checkpw(password.encode(), hashed.encode())


@router.post("/register", response_model=AuthResponse)
async def register(body: RegisterRequest, db: AsyncSession = Depends(get_db)):
    existing = await db.execute(select(User).where(User.email == body.email))
    if existing.scalar_one_or_none():
        logger.warning("注册失败: 邮箱已存在 | email: {}", body.email)
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="邮箱已被注册")

    user = User(
        email=body.email,
        hashed_password=_hash_password(body.password),
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    token = create_access_token({"sub": str(user.id)})
    logger.info("注册成功 | user_id: {} | email: {}", user.id, user.email)
    return AuthResponse(token=token, user=UserInfo.model_validate(user))


@router.post("/login", response_model=AuthResponse)
async def login(body: LoginRequest, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == body.email))
    user = result.scalar_one_or_none()

    if not user or not _verify_password(body.password, user.hashed_password):
        logger.warning("登录失败: 邮箱或密码错误 | email: {}", body.email)
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="邮箱或密码错误")

    token = create_access_token({"sub": str(user.id)})
    logger.info("登录成功 | user_id: {} | email: {}", user.id, user.email)
    return AuthResponse(token=token, user=UserInfo.model_validate(user))


@router.get("/me", response_model=UserInfo)
async def get_me(user: User = Depends(get_current_user)):
    logger.debug("获取用户信息 | user_id: {} | email: {}", user.id, user.email)
    return UserInfo.model_validate(user)
