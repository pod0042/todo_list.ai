<script setup>
import { ref, onMounted } from 'vue'
import { getTodos, createTodo, updateTodo, deleteTodo } from '@/api/todos'

const todos = ref([])
const loading = ref(true)

async function load() {
  loading.value = true
  try {
    const res = await getTodos({ page: 1, page_size: 50 })
    todos.value = res.data.items
  } finally {
    loading.value = false
  }
}

onMounted(load)
</script>

<template>
  <div class="max-w-ink mx-auto px-6 py-12">
    <div class="flex items-center justify-between mb-8">
      <h1 class="text-3xl font-serif">待办</h1>
      <button class="ink-btn text-sm">新建</button>
    </div>

    <div v-if="loading" class="space-y-3">
      <div v-for="i in 3" :key="i" class="ink-card p-5 animate-pulse">
        <div class="h-4 bg-ink-wash3 rounded w-3/4" />
      </div>
    </div>

    <div v-else-if="todos.length === 0" class="ink-card p-8 text-center">
      <p class="text-ink-gray text-sm">空无一物 · 心自澄明</p>
    </div>

    <div v-else class="space-y-2">
      <div v-for="todo in todos" :key="todo.id" class="ink-card p-4 flex items-center gap-3">
        <span class="w-5 h-5 rounded-full border border-ink-light flex-shrink-0 cursor-pointer hover:border-seal-red transition-colors"
          :class="{ 'bg-seal-red border-seal-red': todo.completed }" />
        <div class="flex-1 min-w-0">
          <p class="text-sm truncate" :class="{ 'line-through text-ink-gray': todo.completed }">
            {{ todo.title }}
          </p>
          <p v-if="todo.category" class="text-xs text-ink-gray mt-0.5">{{ todo.category }}</p>
        </div>
      </div>
    </div>
  </div>
</template>
