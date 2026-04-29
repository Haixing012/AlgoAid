import time
import traceback
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from starlette.responses import Response
from app.database import engine
from app.models.base import Base
from app.routers import topics, quiz, errors, assessment, auth, question_bank, user_questions
from app.logging_config import setup_logging, set_trace_id, get_trace_id, SlowQueryLogger
from loguru import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    logger.info("应用启动")
    # 挂载慢查询监听
    from sqlalchemy import event as sa_event
    slow_logger = SlowQueryLogger()
    sa_event.listen(engine.sync_engine, "before_execute", slow_logger.before_execute)
    sa_event.listen(engine.sync_engine, "after_execute", slow_logger.after_execute)
    # 启动时创建所有表
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()
    logger.info("应用关闭")


app = FastAPI(
    title="AlgoAid API",
    description="AI Agent 开发知识刷题助手",
    version="1.0.0",
    lifespan=lifespan,
)

@app.middleware("http")
async def logging_middleware(request: Request, call_next):
    trace_id = request.headers.get("X-Trace-Id", "")
    set_trace_id(trace_id)
    request.state.trace_id = get_trace_id()
    start = time.time()
    try:
        response: Response = await call_next(request)
        duration = time.time() - start
        status_code = response.status_code
        log_msg = f"{request.method} {request.url.path} → {status_code} ({duration:.3f}s)"
        if duration > 3:
            logger.warning("慢请求: {}", log_msg)
        elif status_code >= 500:
            logger.error("服务端错误: {}", log_msg)
        else:
            logger.info(log_msg)
        response.headers["X-Trace-Id"] = get_trace_id()
        return response
    except Exception as e:
        duration = time.time() - start
        logger.error("请求异常: {} {} ({:.3f}s)\n{}", request.method, request.url.path, duration, traceback.format_exc())
        raise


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
app.include_router(question_bank.router)
app.include_router(user_questions.router)


@app.get("/")
async def root():
    return {"message": "AlgoAid API is running"}
