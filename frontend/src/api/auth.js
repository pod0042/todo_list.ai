import request from './request'

export const register = (username) =>
  request.post('/auth/register', { username })

export const rotateKey = () =>
  request.post('/auth/rotate-key')
