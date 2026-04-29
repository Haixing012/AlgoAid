## Why

目前每次刷题都调用 AI 生成新题目，生成慢、成本高，且相同知识点反复生成同类题目造成浪费。将已生成的题目存入题库，下次优先从题库抽取，不足时再 AI 补充，可显著提升体验并降低成本。

## What Changes

- 新增 `question_bank` 表，AI 生成的题目同时存入题库（去重）
- 新增 `user_question_record` 表，记录每个用户对每道题的刷题状态（已刷/未刷/正确/错误）
- 新增查看已做题目的页面
- 修改刷题流程：先查题库获取可用题目，不足部分再 AI 生成

## Capabilities

### New Capabilities
- `question-bank`: 题目入库、去重、按主题和难度检索
- `user-question-record`: 用户题目记录、标记已刷/未刷、正确率统计
- `done-questions`: 查看已做过的题目及其答题结果

### Modified Capabilities
- `quiz-engine`: 刷题时优先从题库获取题目，不足时 AI 补充

## Impact

- **后端**: 新增 `QuestionBank` 和 `UserQuestionRecord` 模型；修改 `generate_questions` 逻辑，先查题库再 AI 生成；新增题库检索和用户记录接口
- **前端**: 新增"已做题目"页面（`DoneQuestionsPage.vue`）；修改刷题流程，区分题库题和 AI 题
- **数据**: 需要迁移现有 `quiz_questions` 数据到 `question_bank`（可选）
