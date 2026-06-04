import request from './request'

export const getTodos = (params) => request.get('/todos', { params })
export const getTodo = (id) => request.get(`/todos/${id}`)
export const createTodo = (data) => request.post('/todos', data)
export const updateTodo = (id, data) => request.put(`/todos/${id}`, data)
export const deleteTodo = (id) => request.delete(`/todos/${id}`)
