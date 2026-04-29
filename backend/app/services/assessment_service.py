import json
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.models.assessment import AssessmentRecord
from app.models.topic import Topic
from app.services.llm_service import llm
from app.prompts.assessment_prompts import ASSESSMENT_PROMPT
from loguru import logger


async def evaluate_knowledge(
    topic_id: int,
    session_id: str,
    correct_count: int,
    total: int,
    results: List[dict],
    db: AsyncSession,
    user_id: Optional[int] = None,
) -> dict:
    """评估用户知识水平"""
    logger.info("评估开始 | session: {} | 正确: {}/{}", session_id, correct_count, total)
    topic_result = await db.execute(select(Topic).where(Topic.id == topic_id))
    topic = topic_result.scalar_one_or_none()
    topic_name = topic.name if topic else "未知主题"

    # 构建题目详情
    details_lines = []
    for r in results:
        mark = "✓" if r["is_correct"] else "✗"
        details_lines.append(f"{mark} {r['question_text']} - 用户选: {r['selected_answer']}, 正确: {r['correct_answer']}")

    percentage = round(correct_count / total * 100, 1) if total > 0 else 0

    prompt = ASSESSMENT_PROMPT.format_messages(
        topic_name=topic_name,
        total=total,
        correct_count=correct_count,
        percentage=percentage,
        details="\n".join(details_lines),
    )

    try:
        response = await llm.ainvoke(prompt)
        content = response.content.strip()
        if content.startswith("```"):
            lines = content.split("\n")
            content = "\n".join(lines[1:-1]) if lines[-1].strip() == "```" else "\n".join(lines[1:])
            content = content.strip()

        assessment_data = json.loads(content)

        # 确定推荐难度
        level = assessment_data.get("knowledge_level", "beginner")
        difficulty_map = {"beginner": "beginner", "intermediate": "intermediate", "advanced": "advanced"}
        recommended_difficulty = difficulty_map.get(level, "beginner")

        # 保存评估记录
        record = AssessmentRecord(
            topic_id=topic_id,
            session_id=session_id,
            user_id=user_id,
            overall_score=percentage,
            weakness_areas=assessment_data.get("weakness_areas", []),
            knowledge_level=level,
            difficulty=recommended_difficulty,
            assessment_text=assessment_data.get("assessment_text", ""),
        )
        db.add(record)
        await db.commit()
        await db.refresh(record)

        logger.info("评估完成 | session: {} | 得分: {}% | 知识等级: {} | 推荐难度: {}",
                     session_id, percentage, level, recommended_difficulty)

        return {
            "id": record.id,
            "topic_id": record.topic_id,
            "session_id": record.session_id,
            "overall_score": record.overall_score,
            "weakness_areas": record.weakness_areas,
            "knowledge_level": record.knowledge_level,
            "difficulty": record.difficulty,
            "assessment_text": record.assessment_text,
            "created_at": record.created_at.isoformat() if record.created_at else None,
        }

    except Exception as e:
        logger.error("评估失败 | session: {} | 错误: {}", session_id, str(e))
        raise Exception(f"评估失败: {str(e)}")


async def get_assessment_history(topic_id: Optional[int] = None, db: Optional[AsyncSession] = None, user_id: Optional[int] = None):
    """获取评估历史"""
    query = select(AssessmentRecord).order_by(desc(AssessmentRecord.created_at))
    if user_id:
        query = query.where(AssessmentRecord.user_id == user_id)
    elif topic_id:
        query = query.where(AssessmentRecord.topic_id == topic_id)
    result = await db.execute(query)
    records = result.scalars().all()
    return [
        {
            "id": r.id,
            "topic_id": r.topic_id,
            "session_id": r.session_id,
            "overall_score": r.overall_score,
            "weakness_areas": r.weakness_areas,
            "knowledge_level": r.knowledge_level,
            "difficulty": r.difficulty,
            "assessment_text": r.assessment_text,
            "created_at": r.created_at.isoformat() if r.created_at else None,
        }
        for r in records
    ]
