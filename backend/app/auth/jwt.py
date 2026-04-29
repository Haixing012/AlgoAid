from datetime import datetime, timedelta, timezone
from typing import Optional
from jose import JWTError, jwt
from app.config import settings
from loguru import logger

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_DAYS = 7


def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, settings.jwt_secret_key, algorithm=ALGORITHM)
    logger.debug("Token 已创建 | sub: {} | 过期: {}", data.get("sub"), expire.isoformat())
    return token


def verify_token(token: str) -> Optional[dict]:
    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[ALGORITHM])
        logger.debug("Token 验证成功 | sub: {}", payload.get("sub"))
        return payload
    except JWTError as e:
        logger.warning("Token 验证失败: {}", str(e))
        return None
