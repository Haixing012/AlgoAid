import { defineStore } from 'pinia'
import { ref } from 'vue'
import { getTopics } from '../api/topics'

export const useTopicsStore = defineStore('topics', () => {
  const topics = ref([])
  const loading = ref(false)
  const error = ref(null)

  async function fetchTopics() {
    loading.value = true
    error.value = null
    try {
      const res = await getTopics()
      topics.value = res.data
    } catch (e) {
      error.value = e.message
    } finally {
      loading.value = false
    }
  }

  return { topics, loading, error, fetchTopics }
})
