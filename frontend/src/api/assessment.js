import api from './index'

export const evaluateKnowledge = (data) =>
  api.post('/api/assessment/evaluate', data)

export const getAssessmentHistory = (topicId = null) => {
  const params = {}
  if (topicId) params.topic_id = topicId
  return api.get('/api/assessment/history', { params })
}
