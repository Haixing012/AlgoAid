## Context

当前每次刷题都通过 AI 生成新题，使用 `session_id` 隔离。`QuizQuestion` 表已有所有生成的题目但按 session 隔离，没有复用机制。需要建立题库体系，让题目可复用、可追踪用户刷题状态。

## Goals / Non-Goals

**Goals:**
- 建立 `question_bank` 表，AI 生成的题目入库（按文本去重）
- 建立 `user_question_record` 表，记录每个用户对每道题的作答状态
- 修改刷题流程：先查题库按主题+难度获取，不足时 AI 补充
- 新增"已做题目"查看页面

**Non-Goals:**
- 题库编辑/管理后台
- 题目标签/分类体系
- 题库批量导入导出

## Decisions

### 去重策略：按题目文本 hash
- **选择**: 对 `topic_id + question_text` 做 SHA256 hash 作为唯一键
- **理由**: 同一知识点可能生成语义相同但选项不同的题目，按文本精确去重最可靠
- **备选**: 语义去重 — 复杂度高，收益不明显

### 题库与 session 分离
- `question_bank` 独立表，不从 `quiz_questions` 迁移旧数据
- 新生成的题目同时写入 `quiz_questions`（兼容现有答题记录）和 `question_bank`
- 刷题时先从 `question_bank` 按主题+难度+用户未做过 的条件检索

### 刷题流程
1. 前端请求 `/api/quiz/generate/{topic}`（有 `user_id` 时）
2. 后端先从 `question_bank` 查该主题该用户未做过的题目
3. 如果够 5 道则直接返回
4. 如果不足，查已做过的题目补位（或 AI 补充）
5. 如果题库为空，走 AI 生成流程，生成后同时入库

### 用户答题记录
- `user_question_record` 记录 `user_id`、`question_id`、首次作答时间、最近作答时间、总作答次数、正确次数

## Risks / Trade-offs

- **[冷启动]** 新主题首次刷题时题库为空，仍需 AI 生成，体验不变
- **[数据膨胀]** 长期使用后题库题量增大会影响检索性能 → 加索引、分页
- **[去重误判]** 相同知识点不同角度的题目可能因文本不同被重复存入 → 可接受，都是有效题目
