<script setup>
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth.store'

const router = useRouter()
const auth = useAuthStore()

if (auth.isLoggedIn) router.replace('/dashboard')
</script>

<template>
  <div class="min-h-dvh flex flex-col items-center justify-center px-6 py-12 relative overflow-hidden">
    <!-- Decorative glows -->
    <div class="absolute top-1/4 left-1/2 -translate-x-1/2 w-96 h-96 bg-sptr-700/20 rounded-full blur-3xl pointer-events-none" />

    <div class="relative z-10 text-center max-w-sm w-full flex flex-col items-center gap-8">
      <!-- Logo -->
      <div class="flex flex-col items-center gap-4">
        <div class="w-24 h-24 glass-strong rounded-3xl flex items-center justify-center text-5xl shadow-2xl">🕌</div>
        <div>
          <h1 class="font-display text-4xl font-bold text-sptr-300 text-glow">SPTR</h1>
          <p class="text-white/50 text-sm mt-1">Sistem Pengurusan Tahlil Raya</p>
        </div>
      </div>

      <!-- Feature pills -->
      <div class="flex flex-wrap justify-center gap-2">
        <span v-for="f in ['🗺️ Peta Langsung', '📍 GPS Auto', '🔔 Notifikasi', '🧭 Laluan Pintar']"
              :key="f" class="glass px-3 py-1.5 rounded-full text-xs text-sptr-300/80">{{ f }}</span>
      </div>

      <!-- CTA -->
      <div class="flex flex-col gap-3 w-full">
        <BaseButton size="lg" variant="primary" class="w-full" @click="router.push('/login')">
          Log Masuk
        </BaseButton>
        <BaseButton size="lg" variant="glass" class="w-full" @click="router.push('/register')">
          Daftar Akaun
        </BaseButton>
      </div>

      <p class="text-white/25 text-xs">Dibina untuk komuniti Muslim Malaysia 🌙</p>
    </div>
  </div>
</template>
