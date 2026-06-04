<script setup>
import InkSeal from './InkSeal.vue'

defineProps({
  todo: Object,
})

const emit = defineEmits(['toggle', 'edit', 'delete'])
</script>

<template>
  <div class="ink-card p-4 flex items-center gap-3 group transition-all duration-200 hover:bg-rice-dark/20">
    <InkSeal :active="todo.completed" size="sm" @click="emit('toggle', todo.id)" />
    <div class="flex-1 min-w-0">
      <p class="text-sm" :class="{ 'line-through text-ink-gray': todo.completed }">{{ todo.title }}</p>
      <div class="flex gap-2 mt-0.5">
        <span v-if="todo.category" class="text-[10px] text-ink-gray px-1.5 py-0.5 rounded-full bg-ink-wash1">{{ todo.category }}</span>
        <span v-if="todo.due_date" class="text-[10px] text-ink-gray">{{ new Date(todo.due_date).toLocaleDateString() }}</span>
      </div>
    </div>
    <div class="flex gap-1 opacity-0 group-hover:opacity-100 transition-opacity">
      <button class="text-xs text-ink-gray hover:text-ink-black" @click="emit('edit', todo)">Edit</button>
      <button class="text-xs text-ink-gray hover:text-seal-red" @click="emit('delete', todo.id)">Del</button>
    </div>
  </div>
</template>
