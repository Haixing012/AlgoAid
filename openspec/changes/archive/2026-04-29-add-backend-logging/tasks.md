## 1. 日志基础设施

- [x] 1.1 安装 loguru 依赖
- [x] 1.2 创建 `app/logging_config.py`：配置 loguru，设置控制台输出和文件轮转（按天、保留 30 天），日志格式包含时间、级别、模块名、消息
- [x] 1.3 在 `app/main.py` 应用启动时初始化日志配置

## 2. 请求日志中间件

- [x] 2.1 在 `app/logging_config.py` 中添加 trace_id 生成函数（uuid4 hex），使用 contextvars 存储
- [x] 2.2 在 `app/main.py` 添加 `@app.middleware("http")` 中间件：记录方法、路径、状态码、耗时，分配 trace_id 注入 request.state
- [x] 2.3 中间件中：正常请求记录 INFO，慢请求（>3s）记录 WARNING，5xx 错误记录 ERROR 并输出 traceback

## 3. AI 服务日志

- [x] 3.1 在 `app/services/llm_service.py` 中包装 llm.ainvoke：调用前记录 prompt 长度和模型名，调用后记录耗时和响应长度，异常时记录 ERROR
- [x] 3.2 在 `app/services/quiz_service.py` 中：AI 生成题目开始/完成/失败时记录日志，注明题目数量和来源（bank/AI）
- [x] 3.3 在 `app/services/assessment_service.py` 中：评估生成开始/完成/失败时记录日志，包含 session_id、分数、知识等级

## 4. 数据库操作日志

- [x] 4.1 在 `app/logging_config.py` 中配置 SQLAlchemy echo 或监听事件，记录执行超过 1 秒的慢查询
- [x] 4.2 在 `app/main.py` 中挂载慢查询监听器到引擎

## 5. 认证日志

- [x] 5.1 在 `app/auth/jwt.py` 中：token 验证成功/失败时记录日志
- [x] 5.2 在 `app/routers/auth.py` 中：用户注册、登录成功、登录失败时记录日志

## 6. 业务服务日志

- [x] 6.1 在 `app/services/quiz_service.py` 中：submit_answers 记录答题提交的 session_id、总题数、正确数
- [x] 6.2 在 `app/services/quiz_service.py` 中：题库查询和补充逻辑记录日志

## 7. 收尾

- [x] 7.1 将 `logs/` 目录加入 `.gitignore`
- [x] 7.2 验证日志模块加载和基本写日志功能
