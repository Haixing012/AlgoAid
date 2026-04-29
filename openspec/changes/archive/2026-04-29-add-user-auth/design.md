## Context

AlgoAid 目前完全匿名，所有答题、错题本、评估数据仅通过 session_id 关联。用户登录功能将为每个用户建立独立身份，使个人数据持久化、可跨设备同步，并为后续个性化学习推荐铺路。

现有数据模型 (`quiz_questions`, `user_answers`, `error_notebook`, `assessment_records`) 均无 `user_id` 字段，需要迁移。

## Goals / Non-Goals

**Goals:**
- 用户邮箱注册 + 密码登录（JWT 鉴权）
- 后端接口增加鉴权中间件，保护用户数据
- 现有答题、错题本、评估接口关联到当前登录用户
- 前端登录 / 注册页面，登录状态管理，路由守卫
- API 请求自动附带 token

**Non-Goals:**
- 第三方 OAuth 登录（Google / GitHub）
- 邮箱验证 / 密码重置流程
- 用户权限角色体系（admin 等）
- 用户头像 / 昵称修改

## Decisions

### JWT 而非 Session
- **选择**: JWT (python-jose, HS256)
- **理由**: 无状态，前端存储方便，适合手机端 Web 场景；无需 Redis 存储 session
- **备选**: FastAPI sessions — 需要服务端存储，增加复杂度

### 密码哈希：passlib + bcrypt
- **选择**: passlib 封装 bcrypt
- **理由**: 行业标准，passlib 提供 future-proof 的哈希抽象
- **备选**: 手动 hashlib — 安全风险高

### Token 存储：前端 localStorage
- **选择**: localStorage + Axios 拦截器自动附加
- **理由**: 实现简单，页面刷新不丢失登录态
- **备选**: httpOnly cookie — 更安全但需要服务端配合，对手机端 Web 不友好

### user_id 关联策略
- 登录用户答题时，`user_answers`、`error_notebook`、`assessment_records` 写入 `user_id`
- 未登录用户继续使用 `session_id`（可浏览但不持久化个人数据）
- 查询时优先按 `user_id` 过滤，降级到 `session_id`

## Risks / Trade-offs

- **[迁移风险]** 现有 `error_notebook` 和 `assessment_records` 没有 `user_id`，需要添加可为空的外键
- **[兼容性]** 前端已有 session_id 为基础的答题流程，需改造部分 store 和 API 调用逻辑
- **[安全]** JWT token 存储在 localStorage 存在 XSS 泄露风险，但本应用为学习工具，风险可控
