<script setup>
import { useAuthStore } from '../stores/auth.store'
import { useNotificationStore } from '../stores/notification.store'
import { useNotification } from '../composables/useNotification'
import { useRouter } from 'vue-router'

const auth = useAuthStore()
const notifStore = useNotificationStore()
const notify = useNotification()
const router = useRouter()

const roleLabel = { organiser: '🧭 Penganjur', jemaah: '👥 Ahli Jemaah', host: '🏠 Tuan Rumah' }

async function handleSubscribePush() {
  const ok = await notifStore.subscribePush()
  if (ok) notify.success('Notifikasi push diaktifkan! 🔔')
  else notify.error('Gagal aktifkan notifikasi')
}

function handleLogout() {
  auth.logout()
  router.push('/login')
}
</script>

<template>
  <div class="lg:pl-[var(--sidebar-width)] page-content">
    <div class="px-5 pt-6 pb-4">
      <h1 class="font-display text-xl font-bold text-sptr-300">Profil</h1>
    </div>

    <div class="px-5 flex flex-col gap-5">
      <!-- Avatar card -->
      <div class="glass-strong rounded-3xl p-6 flex items-center gap-5">
        <div class="w-16 h-16 rounded-2xl bg-sptr-700/40 border border-sptr-500/30 flex items-center justify-center text-3xl font-bold text-sptr-300">
          {{ auth.user?.name?.[0]?.toUpperCase() }}
        </div>
        <div>
          <h2 class="font-display text-lg font-bold text-white">{{ auth.user?.name }}</h2>
          <p class="text-sm text-sptr-500/70">{{ roleLabel[auth.user?.role] }}</p>
          <p class="text-xs text-white/30 mt-1">📱 {{ auth.user?.phone }}</p>
        </div>
      </div>

      <!-- Info -->
      <BaseCard>
        <template #header><span class="text-sm font-semibold text-white/60">Maklumat Akaun</span></template>
        <div class="flex flex-col gap-3">
          <div v-for="(val, key) in { 'ID Pengguna': auth.user?.user_id?.slice(0, 8) + '...', 'Peranan': auth.user?.role, 'ID Kumpulan': auth.user?.group_id?.slice(0, 8) + '...' || 'Tiada' }"
               :key="key" class="flex justify-between items-center">
            <span class="text-xs text-white/40">{{ key }}</span>
            <span class="text-xs text-sptr-300 font-mono">{{ val }}</span>
          </div>
        </div>
      </BaseCard>

      <!-- Push notification -->
      <BaseCard>
        <template #header><span class="text-sm font-semibold text-white/60">🔔 Notifikasi Push</span></template>
        <p class="text-xs text-white/40 mb-4">Aktifkan notifikasi untuk menerima amaran apabila kumpulan tahlil dalam perjalanan ke rumah anda.</p>
        <BaseButton
          :variant="notifStore.subscription ? 'ghost' : 'primary'"
          class="w-full"
          @click="handleSubscribePush"
        >
          {{ notifStore.subscription ? '✅ Notifikasi Aktif' : '🔔 Aktifkan Notifikasi' }}
        </BaseButton>
      </BaseCard>

      <!-- Logout -->
      <BaseButton variant="danger" size="lg" class="w-full" @click="handleLogout">
        🚪 Log Keluar
      </BaseButton>
    </div>
  </div>
</template>
