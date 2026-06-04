<script setup>
import InkSeal from './InkSeal.vue'

defineProps({
  todo: Object,
  suggesting: Boolean,
})

const emit = defineEmits(['toggle', 'edit', 'delete', 'suggest'])
</script>

<template>
  <div class="ink-card p-4 flex items-center gap-3 group transition-all duration-200 hover:bg-rice-dark/20">
    <InkSeal :active="todo.completed" size="sm" @click="emit('toggle', todo.id)" />
    <div class="flex-1 min-w-0">
      <p class="text-sm" :class="{ 'line-through text-ink-gray': todo.completed }">{{ todo.title }}</p>
      <div class="flex gap-2 mt-0.5 flex-wrap">
        <span v-if="todo.category" class="text-[10px] text-ink-gray px-1.5 py-0.5 rounded-full bg-ink-wash1">{{ todo.category }}</span>
        <span v-if="todo.due_date" class="text-[10px] text-ink-gray">{{ new Date(todo.due_date).toLocaleDateString() }}</span>
      </div>
    </div>
    <div class="flex gap-1 opacity-0 group-hover:opacity-100 transition-opacity items-center">
      <button
        v-if="!todo.completed"
        class="text-xs text-ink-gray hover:text-indigo"
        :disabled="suggesting"
        @click="emit('suggest', todo)"
        title="AI 建议"
      >AI</button>
      <button class="text-xs text-ink-gray hover:text-ink-black" @click="emit('edit', todo)">E</button>
      <button class="text-xs text-ink-gray hover:text-seal-red" @click="emit('delete', todo.id)">×</button>
    </div>
  </div>
</template>
