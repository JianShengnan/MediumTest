import { createApp } from 'vue'
import App from './App.vue'
import { router } from './router'
import './style.css'

createApp(App).use(router).mount('#app')

// PWA：仅生产环境且根路径部署时注册 Service Worker
// （sw.js 的缓存清单以 '/' 为根，子路径部署下不注册，避免缓存错位）
if (import.meta.env.PROD && import.meta.env.BASE_URL === '/' && 'serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('/sw.js').catch((err) => {
      console.warn('Service Worker 注册失败（不影响使用）:', err)
    })
  })
}
