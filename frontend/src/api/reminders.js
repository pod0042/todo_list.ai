import request from './request'

export const getReminders = (params) => request.get('/reminders', { params })
export const getReminder = (id) => request.get(`/reminders/${id}`)
export const createReminder = (data) => request.post('/reminders', data)
export const updateReminder = (id, data) => request.put(`/reminders/${id}`, data)
export const deleteReminder = (id) => request.delete(`/reminders/${id}`)
