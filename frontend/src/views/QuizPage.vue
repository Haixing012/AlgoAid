<template>
  <div class="quiz-page">
    <header class="page-header">
      <button class="back-btn" @click="$router.push('/')">‹ 返回</button>
      <h2 class="page-title">{{ topicName }} - 答题</h2>
    </header>

    <SseProgress :visible="generating" :text="'🧠 ' + topicName + ' 题目生成中...'" />

    <div v-if="error" class="error-banner">
      <p>{{ error }}</p>
      <button class="retry-btn" @click="startQuiz">重试</button>
    </div>

    <!-- 恢复提示 -->
    <div v-if="showResumePrompt" class="resume-overlay">
      <div class="resume-card">
        <h3>📝 检测到未完成的答题</h3>
        <p>是否继续上次的答题？</p>
        <div class="resume-actions">
          <button class="cartoon-btn cartoon-btn-primary" @click="resumeQuiz">继续答题</button>
          <button class="cartoon-btn cartoon-btn-secondary" @click="discardAndRestart">重新开始</button>
        </div>
      </div>
    </div>

    <div v-if="!generating && questions.length > 0 && !showResumePrompt" class="quiz-content">
      <QuestionCard
        v-for="(q, i) in questions"
        :key="q.id"
        :question="q"
        :index="i"
        :selected="selectedAnswers[q.id]"
        @select="(opt) => selectAnswer(q.id, opt)"
      />

      <button
        class="submit-btn cartoon-btn cartoon-btn-primary"
        @click="submitQuiz"
        :disabled="Object.keys(selectedAnswers).length < 5 || submitting"
      >
        {{ submitting ? '提交中...' : '提交答案' }}
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useTopicsStore } from '../stores/topics'
import { useQuizStore } from '../stores/quiz'
import { useSse } from '../composables/useSse'
import { useQuizCache } from '../composables/useQuizCache'
import { useAuthStore } from '../stores/auth'
import QuestionCard from '../components/QuestionCard.vue'
import SseProgress from '../components/SseProgress.vue'

const route = useRoute()
const router = useRouter()
const topicsStore = useTopicsStore()
const quizStore = useQuizStore()
const authStore = useAuthStore()
const { isConnecting: generating, error, connect } = useSse()
const { save: cacheSave, load: cacheLoad, remove: cacheRemove } = useQuizCache()

const topicName = ref('')
const topicId = ref(null)
const questions = ref([])
const selectedAnswers = ref({})
const submitting = ref(false)
const showResumePrompt = ref(false)

function getDifficulty() {
  return authStore.user?.knowledge_level || 'beginner'
}

function startQuiz() {
  generating.value = true
  error.value = null
  selectedAnswers.value = {}
  questions.value = []
  showResumePrompt.value = false

  const url = `/api/quiz/generate/${route.params.topic}?difficulty=${getDifficulty()}`

  connect(url, {
    onMessage: () => {},
    onComplete: (data) => {
      if (data.questions && data.questions.length > 0) {
        questions.value = data.questions
        quizStore.setQuestions(data.session_id, data.questions)
        // 缓存当前会话
        cacheSave(route.params.topic, {
          session_id: data.session_id,
          questions: data.questions,
          selectedAnswers: {},
          topicId: topicId.value,
          topicName: topicName.value,
        })
      }
    },
    onError: (err) => {
      error.value = err
    },
  })
}

function resumeQuiz() {
  showResumePrompt.value = false
  // 从缓存恢复，generating 已是 false
}

function discardAndRestart() {
  cacheRemove(route.params.topic)
  showResumePrompt.value = false
  startQuiz()
}

function selectAnswer(qid, option) {
  selectedAnswers.value[qid] = option
  // 实时更新缓存的已选答案
  cacheSave(route.params.topic, {
    session_id: quizStore.sessionId,
    questions: questions.value,
    selectedAnswers: { ...selectedAnswers.value },
    topicId: topicId.value,
    topicName: topicName.value,
  })
}

async function submitQuiz() {
  submitting.value = true
  try {
    await quizStore.submitWithAssessment(quizStore.sessionId, topicId.value, selectedAnswers.value)
    cacheRemove(route.params.topic)
    router.push({
      path: '/result',
      query: { from: route.params.topic },
    })
  } catch (e) {
    error.value = e.message
  } finally {
    submitting.value = false
  }
}

onMounted(async () => {
  if (topicsStore.topics.length === 0) {
    await topicsStore.fetchTopics()
  }
  const topic = topicsStore.topics.find(t => t.slug === route.params.topic)
  topicName.value = topic?.name || route.params.topic
  topicId.value = topic?.id || null

  // 检查是否有缓存的未完成会话
  const cached = cacheLoad(route.params.topic)
  if (cached && cached.questions && cached.questions.length > 0) {
    questions.value = cached.questions
    selectedAnswers.value = cached.selectedAnswers || {}
    topicId.value = cached.topicId || topicId.value
    topicName.value = cached.topicName || topicName.value
    if (cached.session_id) {
      quizStore.setQuestions(cached.session_id, cached.questions)
    }
    showResumePrompt.value = true
    return
  }

  // 没有缓存，正常生成
  startQuiz()
})
</script>

<style scoped>
.quiz-page {
  padding: 0 16px 20px;
}
.page-header {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px 16px;
  margin: 0 -16px;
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
.error-banner {
  background: #FFF0F0;
  border-radius: 12px;
  padding: 16px;
  text-align: center;
  color: #FF6B6B;
  margin: 16px 0;
}
.retry-btn {
  margin-top: 8px;
  padding: 8px 20px;
  border: none;
  background: #FF6B6B;
  color: white;
  border-radius: 20px;
  cursor: pointer;
  font-family: inherit;
}
.quiz-content {
  padding-top: 12px;
}
.submit-btn {
  width: 100%;
  margin-top: 12px;
  padding: 16px;
  font-size: 17px;
}
.submit-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* Resume overlay */
.resume-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 300;
  padding: 24px;
}
.resume-card {
  background: white;
  border-radius: 20px;
  padding: 36px 32px 28px;
  text-align: center;
  max-width: 360px;
  width: 100%;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
}
.resume-card h3 {
  font-family: 'ZCOOL KuaiLe', cursive;
  font-size: 20px;
  color: #2D3436;
  margin: 0 0 8px;
}
.resume-card p {
  color: #636E72;
  font-size: 15px;
  margin: 0 0 24px;
}
.resume-actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.cartoon-btn {
  padding: 14px 24px;
  border: none;
  border-radius: 14px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.15s;
  font-family: inherit;
}
.cartoon-btn:active {
  transform: scale(0.97);
}
.cartoon-btn-primary {
  background: linear-gradient(135deg, #FF6B9D, #C44AFF);
  color: white;
}
.cartoon-btn-secondary {
  background: #f5f5f5;
  color: #636E72;
}
</style>
