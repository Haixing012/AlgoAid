import { defineStore } from 'pinia'
import { ref } from 'vue'
import { getErrors, getErrorReview, deleteError } from '../api/errors'

export const useErrorsStore = defineStore('errors', () => {
  const errors = ref([])
  const reviewErrors = ref([])
  const loading = ref(false)

  async function fetchErrors(topicId = null) {
    loading.value = true
    try {
      const res = await getErrors(topicId)
      errors.value = res.data
    } finally {
      loading.value = false
    }
  }

  async function fetchReview(limit = 5) {
    loading.value = true
    try {
      const res = await getErrorReview(limit)
      reviewErrors.value = res.data
    } finally {
      loading.value = false
    }
  }

  async function removeError(id) {
    await deleteError(id)
    errors.value = errors.value.filter(e => e.id !== id)
  }

  function addError(errorItem) {
    const idx = errors.value.findIndex(e => e.question_text === errorItem.question_text)
    if (idx >= 0) {
      errors.value[idx].error_count += 1
    } else {
      errors.value.unshift(errorItem)
    }
  }

  return { errors, reviewErrors, loading, fetchErrors, fetchReview, removeError, addError }
})
