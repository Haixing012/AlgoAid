## Why

后端目前没有任何日志系统，请求处理、AI 调用、数据库操作、错误信息都无法追踪。当生产环境出现 bug 时，无法通过日志排查问题根源。需要补充完整的分级日志系统，覆盖请求链路、数据库操作、AI 调用、错误堆栈等关键环节，方便后续排错。

## What Changes

- 引入 `loguru` 作为日志库（替代 `print`，支持分级、轮转、格式化输出）
- 配置日志文件按天轮转，保留 30 天，分 INFO / WARNING / ERROR 级别输出
- 添加 FastAPI 中间件记录每个请求的方法、路径、状态码、耗时
- 在数据库操作层添加 SQL 执行慢查询日志（>1s 记录 WARNING）
- 在 AI 调用（DeepSeek）前后记录请求参数和响应耗时
- 在关键业务节点（用户注册/登录、答题提交、评估生成、题目生成）添加业务日志
- 日志格式包含时间、级别、模块、请求 ID（trace_id），方便链路追踪
- 添加日志配置模块，统一管理日志文件路径、轮转策略、格式

## Capabilities

### New Capabilities
- `request-logging`: HTTP 请求日志中间件，记录每次请求的方法、路径、状态码、耗时
- `service-logging`: 业务服务层日志，覆盖 AI 调用、数据库操作、关键业务流程

### Modified Capabilities
<!-- none -->

## Impact

- 新增依赖：`loguru`
- 新增文件：`app/logging_config.py` — 日志配置和初始化
- 修改文件：
  - `app/main.py` — 注册日志中间件
  - `app/services/quiz_service.py` — 添加业务日志
  - `app/services/assessment_service.py` — 添加业务日志
  - `app/services/llm_service.py` — 添加 AI 调用日志
  - `app/auth/jwt.py` — 添加认证日志
  - `app/routers/auth.py` — 添加登录注册日志
  - `app/routers/quiz.py` — 添加答题日志
- 新增 `logs/` 目录存放日志文件（加入 `.gitignore`）
