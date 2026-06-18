import { useNotificationStore } from '../stores/notification.store'

export function useNotification() {
  const store = useNotificationStore()

  function success(message) { store.addToast(message, 'success') }
  function error(message) { store.addToast(message, 'error') }
  function info(message) { store.addToast(message, 'info') }

  return { success, error, info }
}
