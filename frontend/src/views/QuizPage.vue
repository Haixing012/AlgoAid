<template>
  <div class="quiz-page">
    <header class="page-header">
      <button class="back-btn" @click="$router.push('/')">‹ 返回</button>
      <h2 class="page-title">{{ topicName }} - 答题</h2>
    </header>

    <SseProgress :visible="generating" :text="'🧠 '+topicName+' 题目生成中...'" />

    <div v-if="error" class="error-banner">
      <p>{{ error }}</p>
      <button class="retry-btn" @click="startQuiz">重试</button>
    </div>

    <div v-if="!generating && questions.length > 0" class="quiz-content">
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
import QuestionCard from '../components/QuestionCard.vue'
import SseProgress from '../components/SseProgress.vue'

const route = useRoute()
const router = useRouter()
const topicsStore = useTopicsStore()
const quizStore = useQuizStore()
const { isConnecting: generating, error, connect } = useSse()

const topicName = ref('')
const questions = ref([])
const selectedAnswers = ref({})
const submitting = ref(false)

function getDifficulty() {
  const last = topicsStore.topics.find(t => t.slug === route.params.topic)
  return 'beginner'
}

function startQuiz() {
  generating.value = true
  error.value = null
  selectedAnswers.value = {}
  questions.value = []

  const url = `/api/quiz/generate/${route.params.topic}?difficulty=${getDifficulty()}`

  connect(url, {
    onMessage: (data) => {},
    onComplete: (data) => {
      if (data.questions && data.questions.length > 0) {
        questions.value = data.questions
        quizStore.setQuestions(data.session_id, data.questions)
      }
    },
    onError: (err) => {
      error.value = err
    },
  })
}

function selectAnswer(qid, option) {
  selectedAnswers.value[qid] = option
}

async function submitQuiz() {
  submitting.value = true
  try {
    await quizStore.submit(quizStore.sessionId, selectedAnswers.value)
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
</style>
