import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/auth', name: 'auth', component: () => import('@/views/AuthView.vue') },
  { path: '/', name: 'dashboard', component: () => import('@/views/DashboardView.vue') },
  { path: '/todos', name: 'todos', component: () => import('@/views/TodosView.vue') },
  { path: '/calendar', name: 'calendar', component: () => import('@/views/CalendarView.vue') },
  { path: '/countdowns', name: 'countdowns', component: () => import('@/views/CountdownsView.vue') },
  { path: '/reminders', name: 'reminders', component: () => import('@/views/RemindersView.vue') },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, _from, next) => {
  const key = localStorage.getItem('api_key')
  if (to.name !== 'auth' && !key) next({ name: 'auth' })
  else if (to.name === 'auth' && key) next({ name: 'dashboard' })
  else next()
})

export default router
