import json
import time
from typing import AsyncGenerator
from langchain_openai import ChatOpenAI
from app.config import settings
from loguru import logger

llm = ChatOpenAI(
    base_url=settings.deepseek_base_url,
    api_key=settings.deepseek_api_key,
    model=settings.deepseek_model,
    temperature=0.7,
    max_tokens=4096,
)

_original_ainvoke = llm.ainvoke


async def _logged_ainvoke(prompt):
    prompt_text = str(prompt)
    logger.info("AI 调用开始 | 模型: {} | prompt 长度: {} 字符", settings.deepseek_model, len(prompt_text))
    start = time.time()
    try:
        response = await _original_ainvoke(prompt)
        duration = time.time() - start
        response_text = response.content.strip() if response.content else ""
        logger.info("AI 调用完成 | 耗时: {:.2f}s | 响应长度: {} 字符", duration, len(response_text))
        return response
    except Exception as e:
        duration = time.time() - start
        logger.error("AI 调用失败 | 耗时: {:.2f}s | 错误: {}", duration, str(e))
        raise


object.__setattr__(llm, 'ainvoke', _logged_ainvoke)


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
        logger.error("llm_generate 失败 | step: {} | 错误: {}", step, str(e))
        yield f"data: {json.dumps({'step': step, 'status': 'error', 'error': str(e)})}\n\n"
