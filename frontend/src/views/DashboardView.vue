<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import dayjs from 'dayjs'

const time = ref(dayjs())

let timer
onMounted(() => { timer = setInterval(() => { time.value = dayjs() }, 1000) })
onUnmounted(() => clearInterval(timer))
</script>

<template>
  <div class="max-w-ink mx-auto px-6 py-12">
    <div class="text-center mb-16">
      <p class="text-ink-gray text-xs tracking-widest uppercase mb-2">
        {{ time.format('dddd · MMMM D, YYYY') }}
      </p>
      <h1 class="text-7xl md:text-8xl font-serif text-ink-black leading-none tracking-tight">
        {{ time.format('HH:mm') }}
      </h1>
      <p class="text-ink-gray text-sm mt-2">{{ time.format('ss') }} 秒</p>
    </div>

    <div class="grid grid-cols-3 gap-4 mb-16">
      <div class="ink-card p-5 text-center">
        <p class="text-ink-gray text-xs mb-1">待办</p>
        <p class="text-3xl font-serif text-ink-black">—</p>
      </div>
      <div class="ink-card p-5 text-center">
        <p class="text-ink-gray text-xs mb-1">已完成</p>
        <p class="text-3xl font-serif text-seal-red">—</p>
      </div>
      <div class="ink-card p-5 text-center">
        <p class="text-ink-gray text-xs mb-1">待提醒</p>
        <p class="text-3xl font-serif text-indigo">—</p>
      </div>
    </div>

    <div class="space-y-3">
      <h2 class="text-xs text-ink-gray tracking-widest uppercase mb-4">最近倒计时</h2>
      <div class="ink-card p-5 text-center text-ink-gray text-sm">
        暂无倒计时
      </div>
    </div>
  </div>
</template>
