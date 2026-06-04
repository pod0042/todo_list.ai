<script setup>
defineProps({ loading: Boolean })
</script>

<template>
  <button
    class="ink-btn"
    :disabled="loading"
  >
    <slot />
  </button>
</template>
