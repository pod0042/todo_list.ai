<script setup>
defineProps({ show: Boolean, title: String })
const emit = defineEmits(['close'])
</script>

<template>
  <Teleport to="body">
    <Transition name="ink-modal">
      <div v-if="show" class="fixed inset-0 z-50 flex items-center justify-center p-4" @click.self="emit('close')">
        <div class="absolute inset-0 bg-ink-black/20 backdrop-blur-sm" />
        <div class="relative bg-rice-light rounded-xl max-w-lg w-full p-6 shadow-xl">
          <h3 v-if="title" class="font-serif text-lg mb-4">{{ title }}</h3>
          <button class="absolute top-4 right-4 text-ink-gray hover:text-ink-black text-lg" @click="emit('close')">×</button>
          <slot />
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<style scoped>
.ink-modal-enter-active, .ink-modal-leave-active {
  transition: opacity 0.3s ease, transform 0.3s ease;
}
.ink-modal-enter-from, .ink-modal-leave-to {
  opacity: 0;
  transform: scale(0.95);
}
</style>
