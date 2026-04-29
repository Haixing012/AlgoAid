<template>
  <div class="result-page">
    <header class="page-header">
      <h2 class="page-title">答题结果</h2>
    </header>

    <div v-if="!quizStore.results" class="empty-state">
      <p>暂无答题数据</p>
      <button class="cartoon-btn cartoon-btn-primary" @click="$router.push('/')">返回首页</button>
    </div>

    <template v-else>
      <div class="score-card cartoon-card">
        <div class="score-circle" :class="scoreClass">
          <span class="score-value">{{ score }}</span>
          <span class="score-label">/ {{ quizStore.results.total }}</span>
        </div>
        <p class="score-text">{{ scoreText }}</p>
      </div>

      <div class="result-list">
        <div
          v-for="(r, i) in quizStore.results.results"
          :key="r.question_id"
          class="result-item cartoon-card"
        >
          <div class="result-header">
            <span class="result-number">第 {{ i + 1 }} 题</span>
            <span class="result-badge" :class="r.is_correct ? 'correct' : 'wrong'">
              {{ r.is_correct ? '✓ 正确' : '✗ 错误' }}
            </span>
          </div>
          <p class="result-question">{{ r.question_text }}</p>
          <div class="result-answer">
            <p v-if="!r.is_correct">
              <span class="label">你的答案：</span>
              <span class="wrong-text">{{ r.options[r.selected_answer] || r.selected_answer }}</span>
            </p>
            <p>
              <span class="label">正确答案：</span>
              <span class="correct-text">{{ r.options[r.correct_answer] || r.correct_answer }}</span>
            </p>
          </div>
          <div class="result-explanation">
            <p class="explanation-title">📖 解析</p>
            <p>{{ r.explanation }}</p>
          </div>
          <div v-if="r.error_reason" class="result-error-reason">
            <p class="error-reason-title">💡 为什么做错</p>
            <p>{{ r.error_reason }}</p>
          </div>
        </div>
      </div>

      <div v-if="quizStore.assessment" class="assessment-summary cartoon-card">
        <h3 class="assessment-title">🤖 AI 评估总结</h3>
        <div class="level-badge" :class="quizStore.assessment.knowledge_level">
          {{ levelText }}
        </div>
        <p class="assessment-text">{{ quizStore.assessment.assessment_text }}</p>
      </div>

      <div class="action-buttons">
        <button class="cartoon-btn cartoon-btn-primary" @click="$router.push('/')">
          返回首页
        </button>
        <button class="cartoon-btn cartoon-btn-secondary" @click="$router.push('/errors')">
          查看错题本
        </button>
      </div>
    </template>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { useQuizStore } from '../stores/quiz'

const route = useRoute()
const quizStore = useQuizStore()

const score = computed(() => quizStore.results?.correct_count || 0)
const scoreClass = computed(() => {
  const pct = (score.value / quizStore.results?.total || 1) * 100
  if (pct >= 80) return 'excellent'
  if (pct >= 60) return 'good'
  return 'try-again'
})
const scoreText = computed(() => {
  const pct = (score.value / quizStore.results?.total || 1) * 100
  if (pct >= 80) return '太棒了！掌握得很好！🌟'
  if (pct >= 60) return '还不错，继续加油！💪'
  return '错题已经记录，多多复习就能掌握！📚'
})
const levelText = computed(() => {
  const map = { beginner: '🌱 初级', intermediate: '🌿 中级', advanced: '🌳 高级' }
  return map[quizStore.assessment?.knowledge_level] || '未知'
})
</script>

<style scoped>
.result-page {
  padding: 0 16px 20px;
}
.page-header {
  padding: 16px 0;
  text-align: center;
}
.page-title {
  font-family: 'ZCOOL KuaiLe', cursive;
  font-size: 22px;
  color: #2D3436;
}
.empty-state {
  text-align: center;
  padding: 60px 20px;
  color: #999;
}
.empty-state button {
  margin-top: 16px;
}
.score-card {
  text-align: center;
  padding: 28px;
  margin-bottom: 16px;
}
.score-circle {
  display: inline-flex;
  align-items: baseline;
  justify-content: center;
  width: 100px;
  height: 100px;
  border-radius: 50%;
  margin-bottom: 12px;
}
.score-circle.excellent { background: #F0FFF4; }
.score-circle.good { background: #FFF8F0; }
.score-circle.try-again { background: #FFF0F0; }
.score-value {
  font-size: 36px;
  font-weight: 700;
  font-family: 'ZCOOL KuaiLe', cursive;
}
.score-circle.excellent .score-value { color: #4ADE80; }
.score-circle.good .score-value { color: #FBBF24; }
.score-circle.try-again .score-value { color: #FF6B6B; }
.score-label {
  font-size: 16px;
  color: #999;
}
.score-text {
  color: #636E72;
  font-size: 14px;
}
.result-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 16px;
}
.result-item {
  padding: 16px;
}
.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}
.result-number {
  font-weight: 600;
  color: #2D3436;
}
.result-badge {
  padding: 2px 10px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 600;
}
.result-badge.correct { background: #F0FFF4; color: #4ADE80; }
.result-badge.wrong { background: #FFF0F0; color: #FF6B6B; }
.result-question {
  font-size: 15px;
  color: #2D3436;
  margin-bottom: 10px;
  line-height: 1.5;
}
.result-answer p {
  font-size: 14px;
  margin-bottom: 4px;
}
.result-answer .label { color: #999; }
.wrong-text { color: #FF6B6B; font-weight: 500; }
.correct-text { color: #4ADE80; font-weight: 500; }
.result-explanation, .result-error-reason {
  margin-top: 12px;
  padding: 12px;
  border-radius: 10px;
  font-size: 14px;
  line-height: 1.6;
  color: #636E72;
}
.result-explanation { background: #F8F9FA; }
.result-error-reason { background: #FFF8F0; }
.explanation-title, .error-reason-title {
  font-weight: 600;
  margin-bottom: 4px;
}
.explanation-title { color: #4A9EFF; }
.error-reason-title { color: #FB923C; }
.assessment-summary {
  margin-bottom: 16px;
}
.assessment-title {
  font-family: 'ZCOOL KuaiLe', cursive;
  font-size: 18px;
  margin-bottom: 12px;
  color: #2D3436;
}
.level-badge {
  display: inline-block;
  padding: 4px 14px;
  border-radius: 20px;
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 12px;
}
.level-badge.beginner { background: #FFF0F0; color: #FF6B6B; }
.level-badge.intermediate { background: #FFF8F0; color: #FB923C; }
.level-badge.advanced { background: #F0FFF4; color: #4ADE80; }
.assessment-text {
  font-size: 14px;
  line-height: 1.7;
  color: #636E72;
}
.action-buttons {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
</style>
