<script setup>
import { computed } from 'vue'

const props = defineProps({
  countdown: Object,
})

const emit = defineEmits(['delete'])

const display = computed(() => {
  const s = props.countdown.remaining_seconds
  if (s <= 0) return { text: '已到期', expired: true }
  const d = Math.floor(s / 86400)
  const h = Math.floor((s % 86400) / 3600)
  const m = Math.floor((s % 3600) / 60)
  const sec = Math.floor(s % 60)
  if (d > 0) return { text: `${d} 天 ${h} 时`, expired: false }
  return { text: `${String(m).padStart(2, '0')}:${String(sec).padStart(2, '0')}`, expired: false }
})
</script>

<template>
  <div class="ink-card p-5 group transition-all duration-200" :class="{ 'opacity-50': display.expired }">
    <div class="flex items-center justify-between mb-2">
      <h3 class="font-serif text-lg">{{ countdown.title }}</h3>
      <button class="text-xs text-ink-gray hover:text-seal-red opacity-0 group-hover:opacity-100 transition-opacity" @click="emit('delete', countdown.id)">×</button>
    </div>
    <p class="font-mono text-2xl tracking-wider" :class="display.expired ? 'text-seal-red' : 'text-ink-black'">
      {{ display.text }}
    </p>
    <p v-if="countdown.note" class="text-xs text-ink-gray mt-1">{{ countdown.note }}</p>
  </div>
</template>
