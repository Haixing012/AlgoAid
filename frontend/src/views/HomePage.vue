<template>
  <div class="home-page">
    <header class="home-header">
      <div class="header-top">
        <h1 class="app-title cartoon-title">AlgoAid</h1>
        <div class="user-area">
          <template v-if="authStore.isLoggedIn">
            <span class="user-email">{{ authStore.user?.email }}</span>
            <span class="user-level" :class="authStore.user?.knowledge_level">{{ levelText(authStore.user?.knowledge_level) }}</span>
            <button class="logout-btn" @click="handleLogout">退出</button>
          </template>
          <router-link v-else to="/login" class="login-link">登录</router-link>
        </div>
      </div>
      <p class="app-subtitle">AI Agent 开发知识刷题助手</p>
      <nav v-if="authStore.isLoggedIn" class="home-nav">
        <router-link to="/done-questions" class="nav-pill">
          <span class="nav-icon">📋</span> 已做题目
        </router-link>
        <router-link to="/errors" class="nav-pill">
          <span class="nav-icon">📕</span> 错题本
        </router-link>
      </nav>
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

function levelText(level) {
  const map = { beginner: '初级', intermediate: '中级', advanced: '高级' }
  return map[level] || '未知'
}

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
  padding: 20px 0 4px;
}
.header-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.user-area {
  display: flex;
  align-items: center;
  gap: 10px;
}
.user-email {
  font-size: 12px;
  color: #999;
  max-width: 120px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.user-level {
  font-size: 11px;
  padding: 2px 8px;
  border-radius: 10px;
  font-weight: 500;
}
.user-level.beginner { background: #FFF0F0; color: #FF6B6B; }
.user-level.intermediate { background: #FFF8F0; color: #FB923C; }
.user-level.advanced { background: #F0FFF4; color: #4ADE80; }
.logout-btn {
  background: none;
  border: 1px solid #e0e0e0;
  border-radius: 14px;
  padding: 4px 12px;
  font-size: 12px;
  color: #bbb;
  cursor: pointer;
  font-family: inherit;
  transition: all 0.2s;
}
.logout-btn:active {
  border-color: #FF6B6B;
  color: #FF6B6B;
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
  margin-bottom: 16px;
}
.home-nav {
  display: flex;
  gap: 10px;
  justify-content: center;
}
.nav-pill {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 8px 18px;
  border-radius: 20px;
  background: white;
  color: #2D3436;
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  box-shadow: 0 2px 8px rgba(0,0,0,0.06);
  transition: all 0.2s;
}
.nav-pill:active {
  transform: scale(0.95);
  box-shadow: 0 1px 4px rgba(0,0,0,0.04);
}
.nav-icon {
  font-size: 16px;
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
