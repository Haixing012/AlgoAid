## 1. 后端：用户模型与数据库迁移

- [x] 1.1 创建 `User` 模型（id, email, hashed_password, created_at, updated_at），email 加唯一索引
- [x] 1.2 为 `error_notebook` 表添加可为空的 `user_id` 外键
- [x] 1.3 为 `assessment_records` 表添加可为空的 `user_id` 外键
- [x] 1.4 为 `user_answers` 表添加可为空的 `user_id` 外键
- [x] 1.5 安装依赖：`python-jose[cryptography]`, `passlib[bcrypt]`

## 2. 后端：认证路由

- [x] 2.1 创建 `POST /api/auth/register` — 邮箱密码注册，返回 JWT
- [x] 2.2 创建 `POST /api/auth/login` — 邮箱密码登录，返回 JWT
- [x] 2.3 创建 `GET /api/auth/me` — 获取当前用户信息
- [x] 2.4 实现 JWT 创建和验证工具函数

## 3. 后端：鉴权中间件

- [x] 3.1 创建 `get_current_user` 依赖项，从 Authorization header 解析 JWT
- [x] 3.2 在答题提交、错题本、评估接口上添加可选的 user 依赖，写入 user_id

## 4. 前端：认证页面与状态管理

- [x] 4.1 创建 auth store (Pinia)：管理 token、用户信息、登录状态
- [x] 4.2 创建登录页面 `LoginPage.vue`
- [x] 4.3 创建注册页面 `RegisterPage.vue`
- [x] 4.4 在路由中添加登录/注册页面，添加路由守卫（未登录跳转登录页时保留目标路径）

## 5. 前端：API 集成

- [x] 5.1 Axios 拦截器自动在请求头附加 JWT token
- [x] 5.2 Axios 拦截器处理 401 响应，自动跳转登录页
- [x] 5.3 改造 API 调用：答题提交、错题本、评估接口传递当前用户上下文

## 6. 数据回填

- [x] 6.1 清理测试数据并重建种子数据（关联到默认用户或保持兼容）
