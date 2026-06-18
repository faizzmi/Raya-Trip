<script setup>
import { useNotificationStore } from '../stores/notification.store'
const store = useNotificationStore()
</script>

<template>
  <div class="lg:pl-[var(--sidebar-width)] page-content">
    <div class="px-5 pt-6 pb-4">
      <h1 class="font-display text-xl font-bold text-sptr-300">Notifikasi</h1>
      <p class="text-xs text-white/40 mt-0.5">Sejarah pemberitahuan anda</p>
    </div>

    <div class="px-5">
      <div v-if="!store.history.length" class="glass rounded-3xl p-12 text-center">
        <p class="text-4xl mb-3">🔔</p>
        <p class="text-white/50 font-medium">Tiada notifikasi lagi</p>
        <p class="text-white/30 text-sm mt-1">Notifikasi akan muncul di sini apabila kumpulan dalam perjalanan</p>
      </div>

      <div v-else class="flex flex-col gap-3">
        <div v-for="notif in store.history" :key="notif.id" class="glass rounded-2xl p-4 flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-sptr-500/15 flex items-center justify-center text-xl">🔔</div>
          <div class="flex-1">
            <p class="text-sm font-medium text-white">{{ notif.message }}</p>
            <p class="text-xs text-white/30 mt-0.5">{{ notif.time }}</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
