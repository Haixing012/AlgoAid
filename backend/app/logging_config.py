"""日志配置模块"""

import uuid
import sys
from contextvars import ContextVar
from loguru import logger
from app.config import settings

trace_id_var: ContextVar[str] = ContextVar("trace_id", default="")


def get_trace_id() -> str:
    return trace_id_var.get()


def set_trace_id(tid: str = ""):
    trace_id_var.set(tid or uuid.uuid4().hex)


class TraceIdFilter:
    def __call__(self, record):
        tid = get_trace_id()
        record["trace_id"] = tid if tid else "-"
        return True


def setup_logging():
    """初始化日志配置：控制台 + 文件轮转"""
    logger.remove()

    # 控制台：INFO 级别
    logger.add(
        sys.stdout,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <7}</level> | <cyan>{trace_id}</cyan> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | <level>{message}</level>",
        level="INFO",
        filter=TraceIdFilter(),
        colorize=True,
    )

    # 文件：按天轮转，保留 30 天
    logger.add(
        "logs/algoaid_{time:YYYY-MM-DD}.log",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <7} | {trace_id} | {name}:{function}:{line} | {message}",
        level="DEBUG",
        filter=TraceIdFilter(),
        rotation="00:00",
        retention="30 days",
        encoding="utf-8",
        enqueue=True,
    )

    # 错误日志单独文件
    logger.add(
        "logs/error_{time:YYYY-MM-DD}.log",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <7} | {trace_id} | {name}:{function}:{line} | {message}",
        level="ERROR",
        filter=TraceIdFilter(),
        rotation="00:00",
        retention="30 days",
        encoding="utf-8",
        enqueue=True,
    )


class SlowQueryLogger:
    """监听 SQLAlchemy 慢查询"""
    def __init__(self):
        self._start = 0.0

    def before_execute(self, conn, clause, multiparams, params, execution_options):
        import time
        self._start = time.time()

    def after_execute(self, conn, clause, multiparams, params, result, execution_options):
        import time
        duration = time.time() - self._start
        if duration > 1.0:
            try:
                sql_str = str(clause).replace("\n", " ")
                logger.bind(trace_id=get_trace_id()).warning(
                    "慢查询 ({:.2f}s): {}", duration, sql_str[:500]
                )
            except Exception:
                pass
