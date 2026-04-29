"""Tavily 搜索服务，用于在生成题目时获取相关参考资料"""

from tavily import TavilyClient
from app.config import settings

_client = None


def _get_client() -> TavilyClient:
    global _client
    if _client is None:
        _client = TavilyClient(api_key=settings.tavily_api_key)
    return _client


async def search_topic_context(topic_name: str, topic_description: str = "", max_results: int = 5) -> str:
    """搜索主题相关资料，返回格式化后的上下文文本"""
    try:
        query = f"{topic_name} {' '.join(topic_description.split()[:10])}" if topic_description else topic_name
        client = _get_client()
        result = client.search(query=query, max_results=max_results)
        results = result.get("results", [])
        if not results:
            return ""
        lines = []
        for r in results:
            title = r.get("title", "")
            content = r.get("content", "")
            if title and content:
                lines.append(f"- {title}: {content}")
        return "\n".join(lines[:max_results])
    except Exception as e:
        print(f"Tavily search error: {e}")
        return ""
