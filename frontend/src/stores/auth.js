import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  const apiKey = ref(localStorage.getItem('api_key') || '')
  const username = ref(localStorage.getItem('username') || '')

  const isAuthenticated = computed(() => !!apiKey.value)

  function setAuth(key, name) {
    apiKey.value = key
    username.value = name
    localStorage.setItem('api_key', key)
    localStorage.setItem('username', name)
  }

  function logout() {
    apiKey.value = ''
    username.value = ''
    localStorage.removeItem('api_key')
    localStorage.removeItem('username')
  }

  return { apiKey, username, isAuthenticated, setAuth, logout }
})
