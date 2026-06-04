<script setup>
import { ref, onMounted } from 'vue'
import { getTodos, createTodo, updateTodo, deleteTodo } from '@/api/todos'
import { classify, suggest } from '@/api/ai'
import TodoCard from '@/components/TodoCard.vue'
import InkModal from '@/components/InkModal.vue'

const todos = ref([])
const loading = ref(true)
const filter = ref('')
const showModal = ref(false)
const editing = ref(null)
const form = ref({ title: '', description: '', due_date: '' })
const saving = ref(false)
const classifying = ref(false)
const suggesting = ref(null)

async function load() {
  loading.value = true
  try {
    const params = { page: 1, page_size: 50 }
    if (filter.value) params.category = filter.value
    const res = await getTodos(params)
    todos.value = res.data.items
  } finally {
    loading.value = false
  }
}

function openCreate() {
  editing.value = null
  form.value = { title: '', description: '', due_date: '' }
  showModal.value = true
}

function openEdit(todo) {
  editing.value = todo
  form.value = {
    title: todo.title,
    description: todo.description || '',
    due_date: todo.due_date ? todo.due_date.slice(0, 16) : '',
  }
  showModal.value = true
}

async function save() {
  if (!form.value.title.trim()) return
  saving.value = true
  try {
    const payload = { title: form.value.title.trim(), description: form.value.description.trim() || null }
    if (form.value.due_date) payload.due_date = new Date(form.value.due_date).toISOString()
    if (editing.value) {
      await updateTodo(editing.value.id, payload)
    } else {
      await createTodo(payload)
    }
    showModal.value = false
    await load()
  } finally {
    saving.value = false
  }
}

async function toggleDone(id) {
  const todo = todos.value.find(t => t.id === id)
  if (!todo) return
  await updateTodo(id, { completed: !todo.completed })
  await load()
}

async function remove(id) {
  await deleteTodo(id)
  await load()
}

async function aiClassify() {
  const unchecked = todos.value.filter(t => !t.completed && !t.category)
  if (unchecked.length === 0) return
  classifying.value = true
  try {
    for (const todo of unchecked) {
      const res = await classify({ title: todo.title, description: todo.description })
      await updateTodo(todo.id, { category: res.data.category })
    }
    await load()
  } finally {
    classifying.value = false
  }
}

async function aiSuggest(todo) {
  suggesting.value = todo.id
  try {
    const res = await suggest({ title: todo.title, description: todo.description })
    alert(res.data.suggestion)
  } finally {
    suggesting.value = null
  }
}

onMounted(load)
</script>

<template>
  <div class="max-w-ink mx-auto px-6 py-12">
    <div class="flex items-center justify-between mb-6">
      <h1 class="text-3xl font-serif">待办</h1>
      <button class="ink-btn text-sm" @click="openCreate">新建</button>
    </div>

    <div class="flex items-center gap-2 mb-6 flex-wrap">
      <button
        class="text-xs px-3 py-1 rounded-full border transition-colors"
        :class="filter === '' ? 'border-ink-black text-ink-black' : 'border-ink-light text-ink-gray hover:border-ink-gray'"
        @click="filter = ''; load()"
      >全部</button>
      <button
        v-for="cat in ['Work', 'Personal', 'Study', 'Health', 'Finance', 'Other']"
        :key="cat"
        class="text-xs px-3 py-1 rounded-full border transition-colors"
        :class="filter === cat ? 'border-ink-black text-ink-black' : 'border-ink-light text-ink-gray hover:border-ink-gray'"
        @click="filter = cat; load()"
      >{{ cat }}</button>
      <button
        class="ink-btn text-xs ml-auto"
        :disabled="classifying"
        @click="aiClassify"
      >{{ classifying ? '分类中...' : 'AI 分类' }}</button>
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
      <TodoCard
        v-for="todo in todos"
        :key="todo.id"
        :todo="todo"
        :suggesting="suggesting === todo.id"
        @toggle="toggleDone"
        @edit="openEdit"
        @delete="remove"
        @suggest="aiSuggest"
      />
    </div>

    <InkModal :show="showModal" :title="editing ? '编辑待办' : '新建待办'" @close="showModal = false">
      <div class="space-y-4">
        <div>
          <label class="block text-xs text-ink-dark mb-1.5">标题</label>
          <input v-model="form.title" class="ink-input w-full" placeholder="写点什么" @keyup.enter="save" />
        </div>
        <div>
          <label class="block text-xs text-ink-dark mb-1.5">描述</label>
          <textarea v-model="form.description" class="ink-input w-full resize-none h-20" placeholder="详情（可选）" />
        </div>
        <div>
          <label class="block text-xs text-ink-dark mb-1.5">截止时间</label>
          <input v-model="form.due_date" type="datetime-local" class="ink-input w-full" />
        </div>
        <div class="flex justify-end gap-2 pt-2">
          <button class="text-sm text-ink-gray hover:text-ink-black px-4 py-2" @click="showModal = false">取消</button>
          <button class="ink-btn text-sm" :disabled="saving || !form.title.trim()" @click="save">
            {{ saving ? '保存中...' : '保存' }}
          </button>
        </div>
      </div>
    </InkModal>
  </div>
</template>
