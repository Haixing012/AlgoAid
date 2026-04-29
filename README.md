# AlgoAid - AI Agent 开发知识刷题助手

一个手机端 Web 应用，帮助用户通过刷题掌握 AI Agent 开发知识。

## 功能

- **知识点卡片**：首页展示 LangChain、MCP、Skill、RAG 等知识点
- **刷题模式**：每次随机生成 5 道选择题，支持自适应难度
- **错题本**：自动记录错题，标注错误原因，统计错误次数
- **错题练习**：针对高频错题专项复习
- **AI 评估**：AI 分析知识掌握情况，评定等级，推荐学习方向

## 技术栈

- **后端**：Python FastAPI + LangChain + SQLAlchemy + MySQL
- **前端**：Vue 3 + Pinia + Vue Router + Tailwind CSS
- **AI**：DeepSeek V4 API
- **环境**：Conda (ollma)

## 快速开始

### 1. 配置环境

```bash
# 激活 Conda 环境
conda activate ollma

# 安装前端依赖
cd frontend && npm install
```

### 2. 配置环境变量

编辑 `backend/.env`，填入你的 DeepSeek API Key：

```
DEEPSEEK_API_KEY=your_deepseek_api_key_here
```

### 3. 初始化数据库

```bash
cd backend
python -m app.seed
```

### 4. 启动服务

**方式一：分别启动**

```bash
# 终端 1 - 后端
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 终端 2 - 前端
cd frontend
npm run dev
```

**方式二：启动脚本**

```bash
bash start.sh
```

### 5. 访问

- 前端页面：http://localhost:5173
- 后端 API：http://localhost:8000
- API 文档：http://localhost:8000/docs

## 项目结构

```
AlgoAid/
├── backend/
│   ├── app/
│   │   ├── main.py              # 入口
│   │   ├── config.py            # 配置
│   │   ├── database.py          # 数据库
│   │   ├── models/              # ORM 模型
│   │   ├── schemas/             # Pydantic 模式
│   │   ├── routers/             # API 路由
│   │   ├── services/            # 业务逻辑
│   │   ├── prompts/             # LangChain 提示模板
│   │   └── seed.py              # 种子数据
│   └── .env                     # 环境变量
├── frontend/
│   ├── src/
│   │   ├── views/               # 页面
│   │   ├── components/          # 组件
│   │   ├── stores/              # Pinia 状态
│   │   ├── router/              # 路由
│   │   ├── composables/         # 组合式函数
│   │   └── api/                 # API 调用
│   └── ...
└── start.sh                     # 启动脚本
```
