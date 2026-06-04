<script setup>
defineProps({ thin: Boolean })
</script>

<template>
  <svg class="w-full h-6 -my-2" viewBox="0 0 200 24" fill="none" preserveAspectRatio="none">
    <path
      d="M0 12 Q 30 8, 60 13 T 120 11 T 180 14 T 200 12"
      stroke="currentColor"
      :stroke-width="thin ? 0.3 : 0.5"
      class="text-ink-light"
      fill="none"
      vector-effect="non-scaling-stroke"
    />
    <circle cx="35" cy="10.5" r="0.8" fill="currentColor" class="text-ink-wash3" />
    <circle cx="95" cy="13" r="0.5" fill="currentColor" class="text-ink-wash5" />
  </svg>
</template>
