<template>
  <div class="error-book-page">
    <header class="page-header">
      <h2 class="page-title">📝 错题本</h2>
    </header>

    <div class="actions-row">
      <router-link to="/errors/review" class="review-link" v-if="errorsStore.errors.length > 0">
        🔄 错题练习（{{ errorsStore.errors.length }} 道）
      </router-link>
    </div>

    <div v-if="errorsStore.loading" class="loading-state">
      <p>加载中...</p>
    </div>

    <div v-else-if="errorsStore.errors.length === 0" class="empty-state">
      <div class="empty-icon">🎉</div>
      <p class="empty-text">暂无错题，继续保持！</p>
      <button class="cartoon-btn cartoon-btn-primary" @click="$router.push('/')">去刷题</button>
    </div>

    <div v-else class="error-list">
      <div
        v-for="(error, i) in errorsStore.errors"
        :key="error.id"
        class="error-item cartoon-card"
      >
        <div class="error-header">
          <span class="error-number">#{{ i + 1 }}</span>
          <span class="error-count" :class="{ high: error.error_count >= 3 }">
            🔴 错 {{ error.error_count }} 次
          </span>
        </div>
        <p class="error-question">{{ error.question_text }}</p>
        <div class="error-detail">
          <p><span class="label">你的答案：</span><span class="wrong-text">{{ error.options[error.user_answer] || error.user_answer }}</span></p>
          <p><span class="label">正确答案：</span><span class="correct-text">{{ error.options[error.correct_answer] || error.correct_answer }}</span></p>
        </div>
        <div class="error-reason">
          <p class="reason-label">💡 错误原因</p>
          <p>{{ error.error_reason }}</p>
        </div>
        <div class="error-time">
          最后出错：{{ formatTime(error.last_error_at) }}
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useErrorsStore } from '../stores/errors'

const errorsStore = useErrorsStore()

function formatTime(timeStr) {
  if (!timeStr) return ''
  const d = new Date(timeStr)
  return `${d.getMonth() + 1}/${d.getDate()} ${d.getHours().toString().padStart(2, '0')}:${d.getMinutes().toString().padStart(2, '0')}`
}

onMounted(() => {
  errorsStore.fetchErrors()
})
</script>

<style scoped>
.error-book-page {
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
.actions-row {
  margin-bottom: 16px;
}
.review-link {
  display: block;
  text-align: center;
  padding: 14px;
  background: linear-gradient(135deg, #FF6B9D, #C44AFF);
  color: white;
  border-radius: 12px;
  text-decoration: none;
  font-weight: 500;
  font-size: 15px;
  transition: transform 0.2s;
}
.review-link:active {
  transform: scale(0.97);
}
.loading-state {
  text-align: center;
  padding: 40px;
  color: #999;
}
.empty-state {
  text-align: center;
  padding: 60px 20px;
}
.empty-icon {
  font-size: 48px;
  margin-bottom: 12px;
}
.empty-text {
  color: #636E72;
  margin-bottom: 16px;
}
.error-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.error-item {
  padding: 16px;
}
.error-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}
.error-number {
  font-weight: 700;
  color: #C44AFF;
}
.error-count {
  font-size: 12px;
  padding: 2px 8px;
  border-radius: 10px;
  background: #FFF0F0;
  color: #FF6B6B;
}
.error-count.high {
  background: #FFE8E8;
  color: #FF4444;
  font-weight: 600;
}
.error-question {
  font-size: 15px;
  color: #2D3436;
  line-height: 1.5;
  margin-bottom: 10px;
}
.error-detail p {
  font-size: 14px;
  margin-bottom: 4px;
}
.label { color: #999; }
.wrong-text { color: #FF6B6B; font-weight: 500; }
.correct-text { color: #4ADE80; font-weight: 500; }
.error-reason {
  margin-top: 10px;
  padding: 12px;
  background: #FFF8F0;
  border-radius: 10px;
  font-size: 14px;
  color: #636E72;
  line-height: 1.6;
}
.reason-label {
  font-weight: 600;
  color: #FB923C;
  margin-bottom: 4px;
}
.error-time {
  margin-top: 8px;
  font-size: 12px;
  color: #BBB;
  text-align: right;
}
</style>
