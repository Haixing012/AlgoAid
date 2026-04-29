## 为什么

学习 AI Agent 开发（LangChain、MCP、RAG 等）缺少结构化的动手练习工具。大多数资源是被动的——阅读文档或观看教程。AlgoAid 填补了这一空白，提供一个移动端友好的刷题学习平台，通过测验主动检验知识、追踪错题，并使用 AI 调整难度。目标：让 AI Agent 开发对每个人都可理解，即使是初学者。

## 变更内容

- **知识主题卡片**：首页展示可配置的主题卡片（LangChain、MCP、Skill、RAG 等）
- **答题引擎**：每个主题通过 DeepSeek 随机生成 5 道选择题
- **答题反馈**：错题显示正确答案及错误原因说明
- **错题本**：错题持久化存储，包含主题、错误答案、正确答案、原因、时间戳、错误次数
- **错题练习模式**：专门页面只刷错题，统计每题做错次数
- **AI 评估助手**：总结用户知识点掌握情况，找出薄弱环节，根据等级调整题目难度
- **手机优先设计**：卡通风格 UI，代码语法高亮，针对移动端屏幕优化

## 能力

### 新增能力
- `knowledge-cards`：知识卡片管理——展示、配置和维护 AI Agent 知识点主题列表
- `quiz-engine`：答题引擎——每个主题随机生成 5 道选择题，提交评分，错题解析
- `error-notebook`：错题本——错题持久化存储与查询，错误次数追踪，专用复习界面
- `ai-assessment`：AI 评估——知识水平评估，薄弱点分析，自适应难度调整

### 修改能力

- 无（全新项目，无已有规范）

## 影响范围

- **新后端服务**：FastAPI 应用，集成 LangChain、MySQL、DeepSeek V4 API
- **新前端应用**：Vue 3 SPA，移动端优先自适应设计，卡通风格 UI
- **新数据库结构**：topics、quiz_questions、user_answers、error_notebook、assessment_records 表
- **依赖项**：Python（FastAPI、LangChain、SQLAlchemy、DeepSeek SDK）、Node.js（Vue 3、Pinia、语法高亮库）
- **部署**：Python 使用 Conda 环境（ollma），前端独立 Node.js 构建
