import { defineStore } from 'pinia'
import { ref } from 'vue'
import { notificationService } from '../services/notification.service'

export const useNotificationStore = defineStore('notification', () => {
  const subscription = ref(null)
  const history = ref([])
  const toasts = ref([])

  async function subscribePush() {
    if (!('serviceWorker' in navigator) || !('PushManager' in window)) {
      console.warn('Web Push not supported')
      return false
    }

    const permission = await Notification.requestPermission()
    if (permission !== 'granted') return false

    const reg = await navigator.serviceWorker.ready
    const vapidKey = import.meta.env.VITE_VAPID_PUBLIC_KEY

    const sub = await reg.pushManager.subscribe({
      userVisibleOnly: true,
      applicationServerKey: vapidKey,
    })

    const subJson = sub.toJSON()
    await notificationService.subscribe({
      endpoint: subJson.endpoint,
      keys: { p256dh: subJson.keys.p256dh, auth: subJson.keys.auth },
    })

    subscription.value = subJson
    return true
  }

  function addToast(message, type = 'info') {
    const id = Date.now()
    toasts.value.push({ id, message, type })
    setTimeout(() => removeToast(id), 4000)
  }

  function removeToast(id) {
    toasts.value = toasts.value.filter((t) => t.id !== id)
  }

  return { subscription, history, toasts, subscribePush, addToast, removeToast }
})
