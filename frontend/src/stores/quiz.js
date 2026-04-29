import { defineStore } from 'pinia'
import { ref } from 'vue'
import { submitQuiz, submitAndEvaluate } from '../api/quiz'

export const useQuizStore = defineStore('quiz', () => {
  const sessionId = ref(null)
  const questions = ref([])
  const results = ref(null)
  const assessment = ref(null)
  const loading = ref(false)

  function setQuestions(sid, qs) {
    sessionId.value = sid
    questions.value = qs
  }

  async function submit(sid, answers) {
    loading.value = true
    try {
      const res = await submitQuiz(sid, answers)
      results.value = res.data
    } finally {
      loading.value = false
    }
  }

  async function submitWithAssessment(sid, topicId, answers) {
    loading.value = true
    try {
      const res = await submitAndEvaluate(sid, topicId, answers)
      results.value = res.data
      assessment.value = res.data.assessment
    } finally {
      loading.value = false
    }
  }

  function reset() {
    sessionId.value = null
    questions.value = []
    results.value = null
    assessment.value = null
  }

  return { sessionId, questions, results, assessment, loading, setQuestions, submit, submitWithAssessment, reset }
})
