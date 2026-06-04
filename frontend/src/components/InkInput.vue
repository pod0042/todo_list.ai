<script setup>
const model = defineModel()
defineProps({
  label: String,
  placeholder: { type: String, default: '' },
  type: { type: String, default: 'text' },
})
</script>

<template>
  <div>
    <label v-if="label" class="block text-xs text-ink-dark mb-1.5">{{ label }}</label>
    <input
      :type="type"
      :placeholder="placeholder"
      v-model="model"
      class="ink-input w-full"
    />
  </div>
</template>
