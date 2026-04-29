import api from './index'

export const getDoneQuestions = (params) => api.get('/api/user/questions/done', { params })
