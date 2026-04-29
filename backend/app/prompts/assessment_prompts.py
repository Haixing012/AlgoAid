from langchain.prompts import ChatPromptTemplate

ASSESSMENT_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "你是一个 AI Agent 开发学习评估专家。你需要根据学习者的答题表现，评估其知识水平并给出学习建议。"
    ),
    (
        "human",
        """主题：{topic_name}
答题情况：共 {total} 题，答对 {correct_count} 题
正确率：{percentage}%

题目详情：
{details}

请分析：
1. 知识水平评估（beginner / intermediate / advanced）
2. 薄弱知识点列表
3. 当前等级描述
4. 针对性学习建议

以 JSON 格式输出：
{{
  "knowledge_level": "beginner/intermediate/advanced",
  "weakness_areas": ["薄弱点1", "薄弱点2"],
  "assessment_text": "评估总结和学习建议"
}}

只输出 JSON，不要包含其他内容。"""
    ),
])
