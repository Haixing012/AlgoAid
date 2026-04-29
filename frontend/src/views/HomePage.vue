<template>
  <div class="home-page">
    <header class="home-header">
      <div class="header-top">
        <h1 class="app-title cartoon-title">AlgoAid</h1>
        <div class="user-area">
          <template v-if="authStore.isLoggedIn">
            <span class="user-email">{{ authStore.user?.email }}</span>
            <button class="logout-btn" @click="handleLogout">退出</button>
          </template>
          <router-link v-else to="/login" class="login-link">登录</router-link>
        </div>
      </div>
      <p class="app-subtitle">AI Agent 开发知识刷题助手</p>
    </header>

    <div class="stats-bar">
      <div class="stat-item">
        <span class="stat-value">{{ topicsStore.topics.length }}</span>
        <span class="stat-label">知识点</span>
      </div>
      <div class="stat-item">
        <span class="stat-value">{{ errorsStore.errors.length }}</span>
        <span class="stat-label">错题</span>
      </div>
      <div class="stat-item">
        <span class="stat-value">{{ assessmentStore.records.length }}</span>
        <span class="stat-label">评估</span>
      </div>
    </div>

    <div class="section-header">
      <h2 class="section-title">选择知识点开始刷题</h2>
    </div>

    <div v-if="topicsStore.loading" class="loading-state">
      <p>加载中...</p>
    </div>

    <div v-else class="topics-grid">
      <TopicCard
        v-for="topic in topicsStore.topics"
        :key="topic.id"
        :topic="topic"
      />
    </div>

    <div v-if="errorsStore.errors.length > 0" class="error-reminder">
      <router-link to="/errors/review" class="reminder-btn">
        📝 有 {{ errorsStore.errors.length }} 道错题待复习，去刷错题 ›
      </router-link>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useTopicsStore } from '../stores/topics'
import { useErrorsStore } from '../stores/errors'
import { useAssessmentStore } from '../stores/assessment'
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'
import TopicCard from '../components/TopicCard.vue'

const router = useRouter()
const topicsStore = useTopicsStore()
const errorsStore = useErrorsStore()
const assessmentStore = useAssessmentStore()
const authStore = useAuthStore()

function handleLogout() {
  authStore.logout()
  router.push('/login')
}

onMounted(() => {
  topicsStore.fetchTopics()
  errorsStore.fetchErrors()
  assessmentStore.fetchHistory()
})
</script>

<style scoped>
.home-page {
  padding: 20px 16px;
}
.home-header {
  text-align: center;
  padding: 24px 0 20px;
}
.header-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.user-area {
  display: flex;
  align-items: center;
  gap: 8px;
}
.user-email {
  font-size: 12px;
  color: #636E72;
}
.logout-btn {
  background: none;
  border: 1px solid #ddd;
  border-radius: 14px;
  padding: 4px 12px;
  font-size: 12px;
  color: #999;
  cursor: pointer;
  font-family: inherit;
}
.login-link {
  font-size: 13px;
  color: #C44AFF;
  text-decoration: none;
  font-weight: 600;
}
.app-title {
  font-size: 36px;
  background: linear-gradient(135deg, #FF6B9D, #C44AFF);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 8px;
}
.app-subtitle {
  color: #636E72;
  font-size: 14px;
}
.stats-bar {
  display: flex;
  justify-content: center;
  gap: 24px;
  padding: 16px 0;
  margin-bottom: 8px;
}
.stat-item {
  text-align: center;
}
.stat-value {
  display: block;
  font-size: 24px;
  font-weight: 700;
  color: #C44AFF;
  font-family: 'ZCOOL KuaiLe', cursive;
}
.stat-label {
  font-size: 12px;
  color: #999;
}
.section-header {
  margin: 16px 0 12px;
}
.section-title {
  font-family: 'ZCOOL KuaiLe', cursive;
  font-size: 18px;
  color: #2D3436;
}
.topics-grid {
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.loading-state {
  text-align: center;
  padding: 40px;
  color: #999;
}
.error-reminder {
  margin-top: 20px;
}
.reminder-btn {
  display: block;
  text-align: center;
  padding: 14px;
  background: linear-gradient(135deg, #FFF0F0, #FFE8E8);
  border-radius: 12px;
  color: #FF6B6B;
  text-decoration: none;
  font-weight: 500;
  font-size: 14px;
  transition: transform 0.2s;
}
.reminder-btn:active {
  transform: scale(0.97);
}
</style>
