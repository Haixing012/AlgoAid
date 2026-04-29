## 背景

AlgoAid 是一个全新的移动端优先 Web 应用。它帮助用户通过主题刷题来练习 AI Agent 开发知识。应用使用 DeepSeek V4 生成题目、评估答案并提供自适应难度。后端为 Python FastAPI + LangChain + MySQL；前端为 Vue 3 SPA，卡通风格 UI。无现有代码或部署基础设施——完全新建。

## 目标 / 非目标

**目标：**
- 移动端优先的自适应 SPA，包含知识卡片、答题流程、错题本和 AI 评估
- 后端 RESTful API，支持题目生成、评分、错题追踪和评估
- MySQL 数据库，包含主题、题目、用户答案、错题本和评估历史表
- 集成 DeepSeek V4 API 实现动态题目生成和知识评估
- 完整答题生命周期：选择主题 → 5 道题 → 答题 → 答案反馈 → 错题记录 → AI 评估
- 错题本持久化存储错误答案，统计错误次数，支持专属复习模式
- AI 助手总结用户知识水平，识别薄弱点，调整难度

**非目标：**
- 用户认证/授权（MVP 为单用户模式）
- 多用户或社交功能（排行榜、分享）
- 实时协作
- 原生移动应用（仅响应式 Web）
- 离线模式
- 集成外部 LMS 或分析平台

## 设计决策

1. **Python FastAPI + LangChain 后端**：FastAPI 提供异步支持、自动 API 文档和现代 Python 模式。LangChain 简化 LLM（DeepSeek）集成，提供提示模板和链管理。备选方案：Flask（缺少原生异步支持）、Node.js/Express（不同语言栈）。

2. **Vue 3 + Composition API + Pinia 前端**：Vue 3 Composition API 提供更好的 TypeScript 集成和可组合逻辑复用。Pinia 是 Vue 3 官方状态管理，API 比 Vuex 更简洁。备选方案：React（更重生态）、Svelte（社区较小）。

3. **MySQL 持久化**：已有可用数据库（host 47.119.20.247:3308）。使用 SQLAlchemy ORM 进行异步数据库访问。结构包含 topics、quiz_questions、user_answers、error_notebook、assessment_records 表。

4. **DeepSeek V4 驱动所有 AI 生成**：同一模型处理题目生成、答案评估和知识评估。行为一致，集成复杂度低。LangChain 作为抽象层。

5. **服务端题目生成**：题目通过 DeepSeek API 按需生成，不预存。提供多样性和自适应难度。生成题目按主题会话缓存。

6. **移动端优先卡通风格设计**：Tailwind CSS 实现自适应布局，自定义卡通设计系统（圆角、柔和调色板、趣味排版），Prism.js 或 highlight.js 实现代码语法高亮。

7. **SSE（Server-Sent Events）实现实时进度**：题目生成和 AI 评估使用 SSE 向前端推送进度（比 WebSocket 更简单的单向流方案）。

## 架构

```
┌─────────────────────────────────────────────────┐
│                  Vue 3 SPA                       │
│  (移动端优先、卡通 UI、语法高亮)                  │
│                                                   │
│  ┌──────────┐  ┌───────┐  ┌──────────────┐      │
│  │ 知识卡片  │  │ 答题   │  │ 错题本       │      │
│  └──────────┘  └───────┘  └──────────────┘      │
│  ┌──────────────────┐  ┌──────────────────┐      │
│  │ AI 评估          │  │ 仪表盘/统计      │      │
│  └──────────────────┘  └──────────────────┘      │
└──────────────────────┬──────────────────────────┘
                       │ HTTP / SSE
┌──────────────────────▼──────────────────────────┐
│              FastAPI 后端                         │
│                                                   │
│  ┌──────────┐  ┌──────────┐  ┌──────────────┐   │
│  │ 主题路由  │  │ 答题路由  │  │ 错题本路由   │   │
│  └──────────┘  └──────────┘  └──────────────┘   │
│  ┌──────────┐  ┌──────────┐  ┌──────────────┐   │
│  │ AI 路由  │  │ LangChain│  │ 评估路由     │   │
│  │          │  │ 服务     │  │              │   │
│  └──────────┘  └──────────┘  └──────────────┘   │
│                         │                        │
│              ┌──────────▼──────────┐             │
│              │   DeepSeek API      │             │
│              └─────────────────────┘             │
│                         │                        │
│              ┌──────────▼──────────┐             │
│              │  MySQL (SQLAlchemy) │             │
│              └─────────────────────┘             │
└─────────────────────────────────────────────────┘
```

## 数据模型（核心表）

```
topics: id, name, slug (kebab-case), description, icon, sort_order, is_active
quiz_questions: id, topic_id, session_id, question_text, options (JSON), correct_answer, explanation, difficulty, created_at
user_answers: id, question_id, selected_answer, is_correct, session_id, created_at
error_notebook: id, topic_id, question_text, options (JSON), correct_answer, user_answer, error_reason, error_count, last_error_at, created_at
assessment_records: id, topic_id, session_id, overall_score, weakness_areas (JSON), knowledge_level, difficulty, assessment_text, created_at
```

## 风险与权衡

- **DeepSeek API 依赖**：题目生成和评估都依赖外部 API 可用性 | 缓解：每会话缓存已生成题目；优雅错误处理带重试
- **动态题目质量**：LLM 生成题目质量可能不稳定 | 缓解：使用带 few-shot 示例的结构化提示模板；可选的审核标记
- **单用户 MVP**：无认证意味着无用户隔离 | 缓解：MVP 可接受；通过 localStorage + 后端会话 ID 进行会话级追踪
- **MySQL 连接开销**：外部 MySQL 主机可能有延迟 | 缓解：通过 SQLAlchemy 连接池；异步查询
