<script setup>
defineProps({
  active: Boolean,
  label: { type: String, default: '✓' },
  size: { type: String, default: 'md' },
})
</script>

<template>
  <span
    class="inline-flex items-center justify-center flex-shrink-0 border transition-colors duration-300 select-none"
    :class="[
      size === 'sm' ? 'w-5 h-5 text-[10px] border-ink-light' : 'w-6 h-6 text-xs border-ink-light',
      active
        ? 'bg-seal-red border-seal-red text-rice'
        : 'text-transparent hover:border-seal-red/50',
    ]"
    :style="{ borderRadius: '3px' }"
  >
    {{ active ? label : '' }}
  </span>
</template>
