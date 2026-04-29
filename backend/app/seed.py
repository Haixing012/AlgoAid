"""数据库初始化种子脚本 - 插入初始知识点主题"""
import asyncio
from app.database import async_session, engine
from app.models.base import Base
from app.models.topic import Topic


async def init_db():
    """创建表并插入初始数据"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as session:
        # 检查是否已有数据
        from sqlalchemy import select, func
        result = await session.execute(select(func.count(Topic.id)))
        count = result.scalar()
        if count > 0:
            print(f"数据库已有 {count} 个主题，跳过初始化")
            return

        topics = [
            Topic(
                name="LangChain",
                slug="langchain",
                description="学习 LangChain 框架的核心概念：Chain、Agent、Tool、Memory、Callback 等",
                icon="🔗",
                sort_order=1,
            ),
            Topic(
                name="MCP",
                slug="mcp",
                description="掌握 Model Context Protocol：AI 模型与外部工具/数据源的标准化通信协议",
                icon="📡",
                sort_order=2,
            ),
            Topic(
                name="Skill",
                slug="skill",
                description="理解 AI Agent 的技能系统：技能定义、注册、调用链和组合模式",
                icon="⚡",
                sort_order=3,
            ),
            Topic(
                name="RAG",
                slug="rag",
                description="深入 Retrieval-Augmented Generation：向量检索、文档分割、Embedding 与生成结合",
                icon="📚",
                sort_order=4,
            ),
            Topic(
                name="Prompt Engineering",
                slug="prompt-engineering",
                description="提示词工程：Few-shot、Chain-of-Thought、结构化输出等高级技巧",
                icon="💬",
                sort_order=5,
            ),
            Topic(
                name="Agent",
                slug="agent",
                description="AI Agent 核心概念：自主决策、工具调用、任务规划与执行循环",
                icon="🤖",
                sort_order=6,
            ),
            Topic(
                name="Tool Use",
                slug="tool-use",
                description="工具使用模式：Function Calling、工具定义、参数绑定与结果处理",
                icon="🛠️",
                sort_order=7,
            ),
            Topic(
                name="Memory",
                slug="memory",
                description="AI Agent 记忆系统：会话记忆、向量记忆、实体记忆与摘要记忆",
                icon="🧠",
                sort_order=8,
            ),
        ]

        session.add_all(topics)
        await session.commit()
        print(f"成功插入 {len(topics)} 个知识点主题")


if __name__ == "__main__":
    asyncio.run(init_db())
    print("数据库初始化完成！")
