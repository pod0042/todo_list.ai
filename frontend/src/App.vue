<script setup>
import { useAuthStore } from '@/stores/auth'
import AppSidebar from '@/components/AppSidebar.vue'

const auth = useAuthStore()
</script>

<template>
  <div class="flex min-h-dvh">
    <AppSidebar v-if="auth.isAuthenticated" />
    <main class="flex-1 ink-wash-bg" :class="{ 'ml-[56px]': auth.isAuthenticated }">
      <router-view />
    </main>
  </div>
</template>
