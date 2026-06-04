<script setup>
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const route = useRoute()
const auth = useAuthStore()

const links = [
  { name: 'dashboard', icon: 'house', label: '控制台' },
  { name: 'todos', icon: 'check-square', label: '待办' },
  { name: 'calendar', icon: 'calendar-blank', label: '日历' },
  { name: 'countdowns', icon: 'timer', label: '倒计时' },
  { name: 'reminders', icon: 'bell', label: '提醒' },
]

function go(name) {
  router.push({ name })
}

const active = computed(() => route.name)
</script>

<template>
  <aside class="fixed left-0 top-0 h-dvh w-[56px] bg-rice-dark border-r border-ink-light/50 flex flex-col items-center py-4 z-50">
    <div class="w-6 h-6 rounded-full bg-ink-black mb-8 flex items-center justify-center">
      <span class="text-rice text-xs font-serif">T</span>
    </div>

    <nav class="flex-1 flex flex-col gap-1">
      <button
        v-for="link in links"
        :key="link.name"
        class="w-9 h-9 rounded-lg flex items-center justify-center transition-all duration-300 hover:bg-ink-wash1 group relative"
        :class="{ 'bg-ink-wash1': active === link.name }"
        @click="go(link.name)"
      >
        <i :class="[`ph-${link.icon}`, 'text-lg', active === link.name ? 'text-ink-black' : 'text-ink-gray']" />
        <span class="absolute left-full ml-2 px-2 py-0.5 bg-ink-black text-rice text-xs rounded whitespace-nowrap opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none">
          {{ link.label }}
        </span>
      </button>
    </nav>

    <button class="w-9 h-9 rounded-lg flex items-center justify-center text-ink-gray hover:text-seal-red transition-colors" @click="auth.logout(); router.push('/auth')">
      <i class="ph-sign-out text-lg" />
    </button>
  </aside>
</template>
