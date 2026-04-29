import json
from typing import AsyncGenerator
from langchain_openai import ChatOpenAI
from app.config import settings

llm = ChatOpenAI(
    base_url=settings.deepseek_base_url,
    api_key=settings.deepseek_api_key,
    model=settings.deepseek_model,
    temperature=0.7,
    max_tokens=4096,
)


async def llm_generate(prompt_messages: list, step: str = "generating") -> AsyncGenerator[str, None]:
    """调用 LLM 并通过 SSE 流式返回进度"""
    yield f"data: {json.dumps({'step': step, 'status': 'started'})}\n\n"

    try:
        response = await llm.ainvoke(prompt_messages)
        content = response.content.strip()

        # 清理可能的 markdown 代码块标记
        if content.startswith("```"):
            lines = content.split("\n")
            content = "\n".join(lines[1:-1]) if lines[-1].strip() == "```" else "\n".join(lines[1:])
            content = content.strip()

        yield f"data: {json.dumps({'step': step, 'status': 'completed', 'content': content})}\n\n"
    except Exception as e:
        yield f"data: {json.dumps({'step': step, 'status': 'error', 'error': str(e)})}\n\n"
