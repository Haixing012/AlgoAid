import api from './index'

export const submitQuiz = (sessionId, answers) =>
  api.post('/api/quiz/submit', { session_id: sessionId, answers })

export const submitAndEvaluate = (sessionId, topicId, answers) =>
  api.post('/api/quiz/submit-and-evaluate', { session_id: sessionId, topic_id: topicId, answers })

export const getSession = (sessionId) =>
  api.get(`/api/quiz/session/${sessionId}`)
