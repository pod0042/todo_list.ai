import request from './request'

export const classify = (data) => request.post('/ai/classify', data)
export const suggest = (data) => request.post('/ai/suggest', data)
