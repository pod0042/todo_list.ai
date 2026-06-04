import request from './request'

export const getCountdowns = (params) => request.get('/countdowns', { params })
export const getCountdown = (id) => request.get(`/countdowns/${id}`)
export const createCountdown = (data) => request.post('/countdowns', data)
export const deleteCountdown = (id) => request.delete(`/countdowns/${id}`)
