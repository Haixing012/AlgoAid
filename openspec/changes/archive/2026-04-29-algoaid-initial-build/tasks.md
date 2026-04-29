## 1. 项目初始化

- [x] 1.1 创建后端项目结构（FastAPI 项目骨架、目录组织）
- [x] 1.2 创建前端项目结构（Vue 3 + Vite 项目骨架）
- [x] 1.3 配置 Conda 环境（ollma）并安装 Python 依赖（已有）
- [x] 1.4 安装前端依赖（Vue 3、Pinia、Vue Router、Tailwind CSS、语法高亮库）
- [x] 1.5 配置 DeepSeek API 客户端（base_url、api_key、model）
- [x] 1.6 配置 MySQL 数据库连接（SQLAlchemy async 引擎、连接池）

## 2. 数据库设计与初始化

- [x] 2.1 定义 SQLAlchemy ORM 模型（topics、quiz_questions、user_answers、error_notebook、assessment_records）
- [x] 2.2 编写数据库初始化脚本（建表语句或 Alembic 迁移）
- [x] 2.3 插入初始知识点主题数据（LangChain、MCP、Skill、RAG 等）
- [x] 2.4 编写数据库会话依赖注入工具函数

## 3. 知识卡片模块（knowledge-cards）

- [x] 3.1 实现后端 `/api/topics` CRUD API（GET 列表、POST 新增）
- [x] 3.2 实现前端主题卡片网格组件（卡通风格、圆角、响应式）
- [x] 3.3 实现首页卡片展示页面（调用 API 获取主题数据）
- [x] 3.4 实现点击卡片跳转到答题页面

## 4. 答题引擎模块（quiz-engine）

- [x] 4.1 实现 LangChain 提示模板，用于 DeepSeek 生成选择题
- [x] 4.2 实现后端题目生成 API（`POST /api/quiz/generate`），支持 SSE 进度推送
- [x] 4.3 实现后端题目提交评分 API（`POST /api/quiz/submit`）
- [x] 4.4 实现前端 SSE 进度条组件（显示生成进度）
- [x] 4.5 实现前端答题页面（显示 5 道题、选项选择、提交按钮）
- [x] 4.6 实现前端答题结果页面（显示正确/错误标记、正确答案高亮、解析）
- [x] 4.7 实现自适应难度逻辑（根据用户等级调整 DeepSeek 提示）

## 5. 错题本模块（error-notebook）

- [x] 5.1 实现错题自动保存逻辑（答题完成后扫描错题并保存到 error_notebook）
- [x] 5.2 实现 DeepSeek 错误原因生成提示模板
- [x] 5.3 实现后端错题本 CRUD API（GET 列表、GET 单条、DELETE）
- [x] 5.4 实现后端错题练习 API（`GET /api/errors/review`，按错误次数排序取 top 5）
- [x] 5.5 实现前端错题本页面（显示所有错题、错误次数、错误原因）
- [x] 5.6 实现前端错题练习模式页面

## 6. AI 评估模块（ai-assessment）

- [x] 6.1 实现 DeepSeek 知识评估提示模板（分析答题表现、输出等级和薄弱点）
- [x] 6.2 实现后端评估 API（`POST /api/assessment/evaluate`，支持 SSE）
- [x] 6.3 实现后端评估历史 API（`GET /api/assessment/history`）
- [x] 6.4 实现前端 AI 评估页面（展示评估结果、等级、薄弱点）
- [x] 6.5 实现前端评估趋势展示（历史等级变化时间线）

## 7. 前端布局与导航

- [x] 7.1 实现主导航栏（首页、错题本、AI 评估）
- [x] 7.2 实现移动端底部 Tab 导航
- [x] 7.3 实现全局状态管理（Pinia store：主题、答题、错题、评估）
- [x] 7.4 实现路由配置（/、/quiz/:topic、/errors、/assessment）

## 8. UI 美化与体验优化（UI UX Pro Max）

- [x] 8.1 配置 Tailwind CSS 自定义主题（卡通风格配色、圆角、字体）
- [x] 8.2 实现卡通风格全局样式（柔和调色板、趣味字体、按钮样式）
- [x] 8.3 实现代码语法高亮组件（用于题目和解析中的代码展示）
- [x] 8.4 实现加载动画和过渡效果
- [x] 8.5 实现空白状态、错误状态、加载状态页面

## 9. 集成与测试

- [x] 9.1 编写后端 API 测试（pytest + httpx）
- [x] 9.2 编写前端组件测试（Vitest + Vue Test Utils）
- [x] 9.3 端到端流程测试（选主题 → 答题 → 错题本 → AI 评估）
- [x] 9.4 编写数据库初始化种子脚本

## 10. 部署与文档

- [x] 10.1 编写项目 README（安装、配置、运行说明）
- [x] 10.2 编写 Conda 环境配置脚本（environment.yml）
- [x] 10.3 配置前后端开发服务器启动脚本
