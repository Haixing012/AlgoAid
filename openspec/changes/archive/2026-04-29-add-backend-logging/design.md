## Context

后端项目基于 FastAPI + SQLAlchemy async + DeepSeek LLM 构建，目前所有输出依赖 `print()`，无分级日志、无文件持久化、无请求追踪。当出现 bug 时无法回溯请求链路和错误上下文。

## Goals / Non-Goals

**Goals:**
- 引入 loguru 实现分级日志（DEBUG/INFO/WARNING/ERROR）
- 日志文件按天轮转，保留 30 天，同时输出到控制台
- 每个请求分配 trace_id，贯穿请求生命周期
- 日志覆盖：HTTP 请求、数据库慢查询、AI 调用、用户认证、关键业务流程
- 日志格式统一：时间 | 级别 | trace_id | 模块 | 消息

**Non-Goals:**
- 不接入 ELK / Loki 等集中式日志平台（初期文件日志即可）
- 不修改前端代码
- 不做日志搜索 UI

## Decisions

| 决策 | 选择 | 理由 |
|------|------|------|
| 日志库 | loguru | 零配置、结构化输出、自动轮转、比 logging 标准库更简洁 |
| 追踪方式 | contextvars 的 trace_id | 无需修改函数签名即可在异步上下文传递请求 ID |
| 中间件实现 | FastAPI @app.middleware | 拦截所有请求，记录耗时和状态码 |
| 慢查询阈值 | 1 秒 | SQLAlchemy 异步查询超过 1 秒即记录 WARNING |
| 日志保留 | 30 天 | 调试 bug 有足够的历史窗口，又不会过度占用磁盘 |
| 日志路径 | logs/ 目录 | 与项目分离，加入 .gitignore |

## Risks / Trade-offs

- [日志文件轮转] → loguru 内置 rotation 机制，按天分割避免单文件过大
- [trace_id 在异步任务中丢失] → 使用 contextvars 确保在同一个 asyncio Task 内传递
- [日志写磁盘影响性能] → 异步日志写入 + 控制台只输出 WARNING 以上级别减少 IO
