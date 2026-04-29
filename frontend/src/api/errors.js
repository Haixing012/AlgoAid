import api from './index'

export const getErrors = (topicId = null, limit = 50) => {
  const params = { limit }
  if (topicId) params.topic_id = topicId
  return api.get('/api/errors', { params })
}

export const getErrorReview = (limit = 5) =>
  api.get('/api/errors/review', { params: { limit } })

export const deleteError = (id) => api.delete(`/api/errors/${id}`)
