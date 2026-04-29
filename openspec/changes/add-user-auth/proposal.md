## Why

AlgoAid 目前所有用户共享同一份答题数据，无法区分个人学习进度、错题记录和答题历史。加入用户登录功能后，每个用户可拥有独立的答题记录、错题本和 AI 评估报告，为后续个性化学习推荐打下基础。

## What Changes

- 用户注册 / 登录（邮箱 + 密码）
- JWT token 鉴权，保护个人数据接口
- 用户相关的数据库模型（用户表）
- 后端添加认证中间件，对涉及用户数据的接口进行鉴权
- 前端添加登录 / 注册页面，以及基本的登录状态管理
- 现有的答题、错题本、评估等接口关联当前登录用户

## Capabilities

### New Capabilities
- `user-auth`: 用户注册、登录、JWT token 颁发与验证
- `user-profile`: 用户个人数据管理（关联答题记录、错题本、评估报告）

### Modified Capabilities
- `quiz-engine`: 答题生成和提交需要关联到当前登录用户，而非匿名 session
- `error-notebook`: 错题本按用户隔离
- `ai-assessment`: 评估报告关联到用户

## Impact

- **后端**: 新增 `User` 模型、认证路由、JWT 依赖；修改 `quiz_questions`、`user_answers`、`error_notebook` 等表增加 `user_id` 外键；现有接口增加登录鉴权
- **前端**: 新增登录/注册页面；添加路由守卫；添加 auth store 管理登录状态；API 请求自动附带 token
- **依赖**: 新增 `python-jose` (JWT)、`passlib` / `bcrypt` (密码哈希)
