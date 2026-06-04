<script setup>
import { ref, computed } from 'vue'
import dayjs from 'dayjs'

const today = dayjs()
const currentMonth = ref(dayjs().startOf('month'))

const days = computed(() => {
  const start = currentMonth.value.startOf('month').startOf('week')
  const end = currentMonth.value.endOf('month').endOf('week')
  const result = []
  let d = start
  while (d.isBefore(end)) {
    result.push(d)
    d = d.add(1, 'day')
  }
  return result
})

function prev() { currentMonth.value = currentMonth.value.subtract(1, 'month') }
function next() { currentMonth.value = currentMonth.value.add(1, 'month') }
</script>

<template>
  <div class="max-w-ink mx-auto px-6 py-12">
    <div class="flex items-center justify-between mb-8">
      <button class="text-ink-gray hover:text-ink-black" @click="prev">‹</button>
      <h1 class="text-2xl font-serif">{{ currentMonth.format('YYYY 年 M 月') }}</h1>
      <button class="text-ink-gray hover:text-ink-black" @click="next">›</button>
    </div>

    <div class="grid grid-cols-7 gap-px bg-ink-light rounded overflow-hidden">
      <div v-for="d in ['日','一','二','三','四','五','六']" :key="d"
        class="bg-rice text-ink-gray text-xs text-center py-2">
        {{ d }}
      </div>
      <div v-for="(d, i) in days" :key="i"
        class="bg-rice-light p-2 min-h-[72px] text-sm transition-colors hover:bg-rice-dark/50 cursor-pointer"
        :class="{ 'opacity-40': d.month() !== currentMonth.month(), 'ring-1 ring-seal-red/30': d.isSame(today, 'day') }">
        <span class="text-xs" :class="{ 'text-seal-red font-bold': d.isSame(today, 'day') }">
          {{ d.date() }}
        </span>
      </div>
    </div>
  </div>
</template>
