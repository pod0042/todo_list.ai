<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import dayjs from 'dayjs'

const now = ref(dayjs())
let timer
onMounted(() => { timer = setInterval(() => { now.value = dayjs() }, 1000) })
onUnmounted(() => clearInterval(timer))
</script>

<template>
  <div class="text-center">
    <p class="text-xs text-ink-gray tracking-widest uppercase mb-1">{{ now.format('dddd') }}</p>
    <h2 class="text-6xl md:text-7xl font-serif text-ink-black leading-none tracking-tight font-[300]">
      {{ now.format('HH:mm') }}
    </h2>
    <p class="text-xs text-ink-gray mt-1 font-mono">{{ now.format('ss') }} · {{ now.format('MMM D, YYYY') }}</p>
  </div>
</template>
