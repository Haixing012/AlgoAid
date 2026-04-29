## 1. 后端：题库模型

- [x] 1.1 创建 `QuestionBank` 模型（id, topic_id, question_text, options, correct_answer, explanation, difficulty, text_hash, created_at），`topic_id + text_hash` 唯一索引
- [x] 1.2 创建 `UserQuestionRecord` 模型（id, user_id, question_id, attempt_count, correct_count, last_answer_correct, first_attempt_at, last_attempt_at）

## 2. 后端：题库 API

- [x] 2.1 创建 `GET /api/question-bank` 接口，支持按 topic_id、difficulty 筛选，排除用户已做过的题目
- [x] 2.2 创建 `POST /api/question-bank/save` 接口，保存题目到题库（含去重逻辑）

## 3. 后端：修改生成流程

- [x] 3.1 修改 `generate_questions`：有 user_id 时先查题库未做题目，够数则直接返回
- [x] 3.2 AI 生成后同时存入题库（去重）
- [x] 3.3 题库题目不足时，从已做题目中按正确率最低优先补充

## 4. 后端：已做题目接口

- [x] 4.1 创建 `GET /api/user/questions/done` 接口，分页返回用户做过的题目及答案
- [x] 4.2 支持 topic_id 和正确/错误筛选

## 5. 前端：已做题目页面

- [x] 5.1 创建 `DoneQuestionsPage.vue`，分页展示已做题目
- [x] 5.2 添加主题筛选和正确/错误筛选
- [x] 5.3 在导航栏添加"已做题目"入口
