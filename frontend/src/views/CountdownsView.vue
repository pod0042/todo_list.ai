<script setup>
import { ref, onMounted } from 'vue'
import { getCountdowns, createCountdown, deleteCountdown } from '@/api/countdowns'
import { useCountdown } from '@/composables/useCountdown'

const items = ref([])
const loading = ref(true)

async function load() {
  loading.value = true
  try {
    const res = await getCountdowns({ page: 1, page_size: 50 })
    items.value = res.data.items
  } finally {
    loading.value = false
  }
}

function remaining(seconds) {
  if (seconds <= 0) return '已到期'
  const d = Math.floor(seconds / 86400)
  const h = Math.floor((seconds % 86400) / 3600)
  const m = Math.floor((seconds % 3600) / 60)
  const s = Math.floor(seconds % 60)
  if (d > 0) return `${d} 天 ${h} 时`
  if (h > 0) return `${h}:${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')}`
  return `${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')}`
}

useCountdown(load)

onMounted(load)
</script>

<template>
  <div class="max-w-ink mx-auto px-6 py-12">
    <div class="flex items-center justify-between mb-8">
      <h1 class="text-3xl font-serif">倒计时</h1>
      <button class="ink-btn text-sm">新建</button>
    </div>

    <div v-if="loading" class="space-y-3">
      <div v-for="i in 3" :key="i" class="ink-card p-5 animate-pulse">
        <div class="h-4 bg-ink-wash3 rounded w-1/2 mb-2" />
        <div class="h-6 bg-ink-wash3 rounded w-1/3" />
      </div>
    </div>

    <div v-else-if="items.length === 0" class="ink-card p-8 text-center">
      <p class="text-ink-gray text-sm">尚未设定目标</p>
    </div>

    <div v-else class="space-y-3">
      <div v-for="item in items" :key="item.id" class="ink-card p-5">
        <div class="flex items-center justify-between mb-2">
          <h3 class="font-serif text-lg">{{ item.title }}</h3>
          <button class="text-ink-gray hover:text-seal-red text-xs" @click="deleteCountdown(item.id); load()">×</button>
        </div>
        <p class="font-mono text-2xl tracking-wider" :class="item.remaining_seconds <= 0 ? 'text-seal-red' : 'text-ink-black'">
          {{ remaining(item.remaining_seconds) }}
        </p>
      </div>
    </div>
  </div>
</template>
