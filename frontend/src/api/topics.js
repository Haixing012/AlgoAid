import api from './index'

export const getTopics = () => api.get('/api/topics')
export const getTopic = (id) => api.get(`/api/topics/${id}`)
export const createTopic = (data) => api.post('/api/topics', data)
