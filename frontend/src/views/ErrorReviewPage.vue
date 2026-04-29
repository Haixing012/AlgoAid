<template>
  <div class="error-review-page">
    <header class="page-header">
      <button class="back-btn" @click="$router.push('/errors')">‹ 返回</button>
      <h2 class="page-title">错题练习</h2>
    </header>

    <div v-if="errorsStore.loading" class="loading-state">
      <p>加载错题中...</p>
    </div>

    <div v-else-if="errorsStore.reviewErrors.length === 0" class="empty-state">
      <div class="empty-icon">🎉</div>
      <p class="empty-text">没有错题需要复习！</p>
      <button class="cartoon-btn cartoon-btn-primary" @click="$router.push('/')">去刷题</button>
    </div>

    <template v-else>
      <div class="review-info">
        <p>共 {{ errorsStore.reviewErrors.length }} 道高频错题</p>
      </div>

      <div v-for="(error, i) in errorsStore.reviewErrors" :key="error.id" class="review-item cartoon-card">
        <div class="review-header">
          <span class="review-number">第 {{ i + 1 }} 题</span>
          <span class="error-badge">已错 {{ error.error_count }} 次</span>
        </div>

        <p class="review-question">{{ error.question_text }}</p>

        <div class="review-options">
          <button
            v-for="(optText, optKey) in error.options"
            :key="optKey"
            class="option-btn"
            :class="{
              selected: selectedAnswers[error.id] === optKey,
              correct: showResult && optKey === error.correct_answer,
              wrong: showResult && selectedAnswers[error.id] === optKey && optKey !== error.correct_answer,
            }"
            @click="selectAnswer(error.id, optKey)"
            :disabled="showResult"
          >
            <span class="option-key">{{ optKey }}</span>
            <span class="option-text">{{ optText }}</span>
          </button>
        </div>

        <div v-if="showResult && selectedAnswers[error.id]" class="review-result">
          <div class="result-badge" :class="selectedAnswers[error.id] === error.correct_answer ? 'correct' : 'wrong'">
            {{ selectedAnswers[error.id] === error.correct_answer ? '✓ 正确！' : '✗ 错误' }}
          </div>
          <div class="review-explanation">
            <p class="reason-title">💡 错误原因回顾</p>
            <p>{{ error.error_reason }}</p>
          </div>
        </div>
      </div>

      <button
        v-if="!showResult"
        class="submit-btn cartoon-btn cartoon-btn-primary"
        @click="submitReview"
        :disabled="Object.keys(selectedAnswers).length === 0"
      >
        提交检查
      </button>

      <button
        v-else
        class="submit-btn cartoon-btn cartoon-btn-primary"
        @click="refreshReview"
      >
        再来一组
      </button>
    </template>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useErrorsStore } from '../stores/errors'

const errorsStore = useErrorsStore()
const selectedAnswers = ref({})
const showResult = ref(false)

function selectAnswer(id, opt) {
  if (showResult.value) return
  selectedAnswers.value[id] = opt
}

function submitReview() {
  showResult.value = true
}

function refreshReview() {
  selectedAnswers.value = {}
  showResult.value = false
  errorsStore.fetchReview()
}

onMounted(() => {
  errorsStore.fetchReview()
})
</script>

<style scoped>
.error-review-page {
  padding: 0 16px 20px;
}
.page-header {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px 0;
  position: sticky;
  top: 0;
  background: linear-gradient(135deg, #FFF8F0 0%, #FFE8E8 50%, #F0E8FF 100%);
  z-index: 10;
}
.back-btn {
  background: none;
  border: none;
  font-size: 20px;
  color: #C44AFF;
  cursor: pointer;
  padding: 4px 8px;
  font-family: inherit;
}
.page-title {
  font-family: 'ZCOOL KuaiLe', cursive;
  font-size: 20px;
  color: #2D3436;
}
.loading-state, .empty-state {
  text-align: center;
  padding: 60px 20px;
}
.empty-icon { font-size: 48px; margin-bottom: 12px; }
.empty-text { color: #636E72; margin-bottom: 16px; }
.review-info {
  text-align: center;
  color: #636E72;
  font-size: 14px;
  margin-bottom: 16px;
}
.review-item {
  padding: 16px;
  margin-bottom: 12px;
}
.review-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}
.review-number {
  font-weight: 600;
  color: #2D3436;
}
.error-badge {
  font-size: 12px;
  padding: 2px 10px;
  border-radius: 10px;
  background: #FFF0F0;
  color: #FF6B6B;
}
.review-question {
  font-size: 15px;
  line-height: 1.5;
  color: #2D3436;
  margin-bottom: 12px;
}
.review-options {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.option-btn {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 14px;
  border: 2px solid #eee;
  border-radius: 12px;
  background: white;
  cursor: pointer;
  text-align: left;
  font-size: 14px;
  font-family: inherit;
  transition: all 0.2s;
}
.option-btn.selected { border-color: #C44AFF; background: #F8F0FF; }
.option-btn.correct { border-color: #4ADE80; background: #F0FFF4; }
.option-btn.wrong { border-color: #FF6B6B; background: #FFF0F0; }
.option-btn:disabled { cursor: default; }
.option-key {
  width: 26px; height: 26px;
  display: flex; align-items: center; justify-content: center;
  border-radius: 8px; background: #f5f5f5;
  font-weight: 700; font-size: 13px; color: #636E72;
  flex-shrink: 0;
}
.option-btn.selected .option-key { background: #C44AFF; color: white; }
.option-btn.correct .option-key { background: #4ADE80; color: white; }
.option-btn.wrong .option-key { background: #FF6B6B; color: white; }
.option-text { flex: 1; color: #2D3436; }
.review-result { margin-top: 12px; }
.result-badge {
  text-align: center;
  padding: 8px;
  border-radius: 10px;
  font-weight: 600;
  margin-bottom: 10px;
}
.result-badge.correct { background: #F0FFF4; color: #4ADE80; }
.result-badge.wrong { background: #FFF0F0; color: #FF6B6B; }
.review-explanation {
  padding: 12px;
  background: #FFF8F0;
  border-radius: 10px;
  font-size: 14px;
  color: #636E72;
  line-height: 1.6;
}
.reason-title { font-weight: 600; color: #FB923C; margin-bottom: 4px; }
.submit-btn {
  width: 100%;
  margin-top: 8px;
  padding: 16px;
  font-size: 17px;
}
.submit-btn:disabled { opacity: 0.5; cursor: not-allowed; }
</style>
