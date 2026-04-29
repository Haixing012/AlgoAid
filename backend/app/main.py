from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine
from app.models.base import Base
from app.routers import topics, quiz, errors, assessment, auth


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时创建所有表
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(
    title="AlgoAid API",
    description="AI Agent 开发知识刷题助手",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(topics.router)
app.include_router(quiz.router)
app.include_router(errors.router)
app.include_router(assessment.router)
app.include_router(auth.router)


@app.get("/")
async def root():
    return {"message": "AlgoAid API is running"}
