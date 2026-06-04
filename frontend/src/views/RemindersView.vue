<script setup>
import { ref, onMounted } from 'vue'
import { getReminders, updateReminder, createReminder, deleteReminder } from '@/api/reminders'
import dayjs from 'dayjs'

const items = ref([])
const loading = ref(true)

async function load() {
  loading.value = true
  try {
    const res = await getReminders({ page: 1, page_size: 50 })
    items.value = res.data.items
  } finally {
    loading.value = false
  }
}

async function toggleComplete(r) {
  await updateReminder(r.id, { completed: !r.completed })
  load()
}

onMounted(load)
</script>

<template>
  <div class="max-w-ink mx-auto px-6 py-12">
    <div class="flex items-center justify-between mb-8">
      <h1 class="text-3xl font-serif">提醒</h1>
      <button class="ink-btn text-sm">新建</button>
    </div>

    <div v-if="loading" class="space-y-2">
      <div v-for="i in 3" :key="i" class="ink-card p-4 animate-pulse">
        <div class="h-4 bg-ink-wash3 rounded w-2/3" />
      </div>
    </div>

    <div v-else-if="items.length === 0" class="ink-card p-8 text-center">
      <p class="text-ink-gray text-sm">暂无提醒</p>
    </div>

    <div v-else class="space-y-2">
      <div v-for="r in items" :key="r.id"
        class="ink-card p-4 flex items-center gap-3 cursor-pointer hover:bg-rice-dark/30 transition-colors"
        @click="toggleComplete(r)">
        <span class="w-5 h-5 rounded-full border border-ink-light flex-shrink-0 transition-colors"
          :class="{ 'bg-seal-red border-seal-red': r.completed }" />
        <div class="flex-1 min-w-0">
          <p class="text-sm" :class="{ 'line-through text-ink-gray': r.completed }">{{ r.title }}</p>
          <p class="text-xs text-ink-gray mt-0.5">{{ dayjs(r.remind_at).format('M/D HH:mm') }}</p>
        </div>
      </div>
    </div>
  </div>
</template>
