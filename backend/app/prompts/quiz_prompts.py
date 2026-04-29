from langchain.prompts import ChatPromptTemplate

QUIZ_GENERATION_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "你是一个 AI Agent 开发知识测验生成器。你擅长生成高质量的选择题来测试学习者对 AI Agent 相关技术的理解。\n"
        "请严格按照 JSON 格式输出，不要包含任何额外说明。"
    ),
    (
        "human",
        """为主题 "{topic_name}" 生成 5 道 {difficulty} 难度的选择题。

主题描述：{topic_description}
{search_context}

要求：
1. 每道题 4 个选项（A/B/C/D）
2. 标记正确答案
3. 给出清晰解析
4. 难度级别：{difficulty}

以 JSON 数组格式返回，每个元素包含：
- question: 题目文本
- options: {{"A": "选项A", "B": "选项B", "C": "选项C", "D": "选项D"}}
- answer: "A"/"B"/"C"/"D"
- explanation: 解析说明

只输出 JSON 数组，不要包含其他内容。"""
    ),
])

ERROR_REASON_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "你是一个 AI Agent 开发学习助手。你需要分析学习者答错题目的原因，给出简洁、易懂的反馈。"
    ),
    (
        "human",
        """题目：{question_text}
选项：{options}
正确答案：{correct_answer}
正确答案解析：{correct_explanation}
用户选择的答案：{user_answer}

请用中文分析用户为什么会选错，给出针对性的学习建议。
只输出分析文本，不要包含其他内容。"""
    ),
])
