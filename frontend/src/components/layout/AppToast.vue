<script setup>
import { useNotificationStore } from '../../stores/notification.store'
const store = useNotificationStore()
const icons = { success: '✅', error: '❌', info: 'ℹ️' }
</script>

<template>
  <Teleport to="body">
    <div class="fixed top-4 left-1/2 -translate-x-1/2 z-[100] flex flex-col gap-2 w-full max-w-sm px-4 pointer-events-none">
      <TransitionGroup name="toast">
        <div
          v-for="toast in store.toasts"
          :key="toast.id"
          :class="['glass-strong rounded-2xl px-4 py-3 flex items-center gap-3 pointer-events-auto shadow-lg',
            toast.type === 'error' ? 'border-red-400/30' : 'border-sptr-500/30']"
        >
          <span>{{ icons[toast.type] }}</span>
          <p class="text-sm text-white/90 flex-1">{{ toast.message }}</p>
          <button class="text-white/40 hover:text-white/70 text-xs" @click="store.removeToast(toast.id)">✕</button>
        </div>
      </TransitionGroup>
    </div>
  </Teleport>
</template>

<style scoped>
.toast-enter-active, .toast-leave-active { transition: all 0.3s ease; }
.toast-enter-from { opacity: 0; transform: translateY(-12px) scale(0.95); }
.toast-leave-to { opacity: 0; transform: translateY(-8px) scale(0.95); }
</style>
