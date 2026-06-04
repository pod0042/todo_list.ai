import { onMounted, onUnmounted } from 'vue'

export function useCountdown(callback) {
  let timer
  onMounted(() => {
    timer = setInterval(callback, 1000)
  })
  onUnmounted(() => {
    clearInterval(timer)
  })
}
