<script setup>
import dayjs from 'dayjs'

defineProps({
  event: Object,
})

const emit = defineEmits(['edit', 'delete'])
</script>

<template>
  <div class="ink-card p-3 group transition-all duration-200 hover:bg-rice-dark/20 cursor-pointer" @click="emit('edit', event)">
    <div class="flex items-center justify-between mb-1">
      <span
        v-if="event.color"
        class="w-2 h-2 rounded-full flex-shrink-0"
        :style="{ backgroundColor: event.color }"
      />
      <h4 class="text-sm font-medium truncate flex-1 ml-2">{{ event.title }}</h4>
      <button class="text-xs text-ink-gray hover:text-seal-red opacity-0 group-hover:opacity-100 transition-opacity" @click.stop="emit('delete', event.id)">×</button>
    </div>
    <p class="text-xs text-ink-gray">
      {{ dayjs(event.start_time).format('HH:mm') }}
      <template v-if="event.end_time"> — {{ dayjs(event.end_time).format('HH:mm') }}</template>
    </p>
  </div>
</template>
