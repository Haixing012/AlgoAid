import { defineStore } from 'pinia'
import { ref } from 'vue'
import { getAssessmentHistory } from '../api/assessment'

export const useAssessmentStore = defineStore('assessment', () => {
  const records = ref([])
  const loading = ref(false)

  async function fetchHistory(topicId = null) {
    loading.value = true
    try {
      const res = await getAssessmentHistory(topicId)
      records.value = res.data.records || []
    } finally {
      loading.value = false
    }
  }

  return { records, loading, fetchHistory }
})
