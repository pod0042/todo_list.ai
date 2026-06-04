<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { register } from '@/api/auth'

const router = useRouter()
const auth = useAuthStore()
const username = ref('')
const apiKeyInput = ref('')
const mode = ref('register')
const resultKey = ref('')
const loading = ref(false)
const error = ref('')

async function handleRegister() {
  if (!username.value.trim()) return
  loading.value = true
  error.value = ''
  try {
    const res = await register(username.value.trim())
    resultKey.value = res.data.api_key
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}

function handleEnter() {
  if (!apiKeyInput.value.trim()) return
  auth.setAuth(apiKeyInput.value.trim(), '')
  router.push('/')
}
</script>

<template>
  <div class="min-h-dvh mountain-bg flex items-center justify-center px-4">
    <div class="w-full max-w-md">
      <div class="ink-card p-8">
        <h1 class="text-4xl mb-2 text-ink-black">待办清单</h1>
        <p class="text-ink-dark mb-8 text-sm">水墨 · 智能 · 从容</p>

        <div v-if="resultKey" class="space-y-4">
          <p class="text-ink-dark text-sm">你的 API Key（仅此一次）</p>
          <div class="bg-rice-dark rounded p-3 font-mono text-xs break-all select-all">
            {{ resultKey }}
          </div>
          <button class="ink-btn w-full" @click="auth.setAuth(resultKey, username); router.push('/')">
            进入
          </button>
        </div>

        <div v-else-if="mode === 'register'" class="space-y-4">
          <div>
            <label class="block text-xs text-ink-dark mb-1.5">用户名</label>
            <input
              v-model="username"
              class="ink-input w-full"
              placeholder="给自己取个名字"
              @keyup.enter="handleRegister"
            />
          </div>
          <button class="ink-btn w-full" :disabled="loading" @click="handleRegister">
            {{ loading ? '注册中...' : '注册' }}
          </button>
          <p class="text-xs text-ink-gray text-center">
            已有账号？
            <button class="underline hover:text-seal-red" @click="mode = 'login'">输入 API Key</button>
          </p>
        </div>

        <div v-else class="space-y-4">
          <div>
            <label class="block text-xs text-ink-dark mb-1.5">API Key</label>
            <input
              v-model="apiKeyInput"
              class="ink-input w-full"
              placeholder="粘贴你的 API Key"
              @keyup.enter="handleEnter"
            />
          </div>
          <button class="ink-btn w-full" @click="handleEnter">进入</button>
          <p class="text-xs text-ink-gray text-center">
            没有账号？
            <button class="underline hover:text-seal-red" @click="mode = 'register'">注册</button>
          </p>
        </div>

        <p v-if="error" class="text-seal-red text-xs mt-3">{{ error }}</p>
      </div>
    </div>
  </div>
</template>
