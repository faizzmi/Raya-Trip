<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../../stores/auth.store'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()

const navItems = computed(() => {
  const base = [
    { name: 'Dashboard', path: '/dashboard', icon: '🗺️', label: 'Peta' },
    { name: 'Notifications', path: '/notifications', icon: '🔔', label: 'Notif' },
    { name: 'Profile', path: '/profile', icon: '👤', label: 'Profil' },
  ]
  if (auth.user?.role === 'organiser') {
    base.splice(1, 0, { name: 'Organiser', path: '/organiser', icon: '🧭', label: 'Urus' })
  }
  if (auth.user?.role === 'host') {
    base.splice(1, 0, { name: 'HostRegister', path: '/host/register', icon: '🏠', label: 'Rumah' })
  }
  return base
})

const isActive = (path) => route.path === path
</script>

<template>
  <!-- Mobile: bottom nav -->
  <nav class="lg:hidden fixed bottom-0 left-0 right-0 z-40 nav-glass" style="height: var(--nav-height)">
    <div class="flex items-center justify-around h-full px-2 pb-safe">
      <button
        v-for="item in navItems"
        :key="item.path"
        class="flex flex-col items-center justify-center gap-1 min-w-[56px] py-1 px-3 rounded-2xl transition-all duration-300 relative"
        :class="isActive(item.path) ? 'bg-sptr-700/30 nav-active-glow' : 'hover:bg-white/5'"
        @click="router.push(item.path)"
      >
        <!-- Active pill indicator -->
        <span
          v-if="isActive(item.path)"
          class="absolute -top-0.5 left-1/2 -translate-x-1/2 w-8 h-1 bg-sptr-500 rounded-full"
          style="box-shadow: 0 0 8px rgba(162,203,139,0.8)"
        />
        <span
          class="text-xl transition-transform duration-300"
          :class="isActive(item.path) ? 'scale-110' : 'opacity-50'"
        >{{ item.icon }}</span>
        <span
          class="text-[10px] font-medium transition-all duration-300"
          :class="isActive(item.path) ? 'text-sptr-300' : 'text-white/40'"
        >{{ item.label }}</span>
      </button>
    </div>
  </nav>

  <!-- Desktop: left sidebar -->
  <aside class="hidden lg:flex flex-col fixed left-0 top-0 bottom-0 z-40 sidebar-glass"
         :style="{ width: 'var(--sidebar-width)' }">

    <!-- Logo -->
    <div class="px-6 py-7 border-b border-white/8">
      <div class="flex items-center gap-3">
        <span class="text-3xl">🕌</span>
        <div>
          <p class="font-display font-bold text-sptr-300 text-lg leading-tight">SPTR</p>
          <p class="text-xs text-white/40">Tahlil Raya</p>
        </div>
      </div>
    </div>

    <!-- User info -->
    <div class="px-6 py-4 border-b border-white/8">
      <div class="flex items-center gap-3">
        <div class="w-9 h-9 rounded-full bg-sptr-700/40 border border-sptr-500/30 flex items-center justify-center text-base">
          {{ auth.user?.name?.[0] || '?' }}
        </div>
        <div class="overflow-hidden">
          <p class="text-sm font-medium text-white truncate">{{ auth.user?.name }}</p>
          <p class="text-xs text-sptr-500/70 capitalize">{{ auth.user?.role }}</p>
        </div>
      </div>
    </div>

    <!-- Nav links -->
    <nav class="flex-1 px-3 py-4 flex flex-col gap-1">
      <button
        v-for="item in navItems"
        :key="item.path"
        class="flex items-center gap-3 px-4 py-3 rounded-xl text-left transition-all duration-200 w-full"
        :class="isActive(item.path)
          ? 'bg-sptr-700/30 text-sptr-300 border border-sptr-700/30'
          : 'text-white/50 hover:bg-white/5 hover:text-white/80'"
        @click="router.push(item.path)"
      >
        <span class="text-lg">{{ item.icon }}</span>
        <span class="text-sm font-medium">{{ item.label }}</span>
        <span v-if="isActive(item.path)" class="ml-auto w-1.5 h-1.5 rounded-full bg-sptr-500"
              style="box-shadow: 0 0 6px rgba(162,203,139,0.8)" />
      </button>
    </nav>

    <!-- Logout -->
    <div class="px-3 py-4 border-t border-white/8">
      <button
        class="flex items-center gap-3 px-4 py-3 rounded-xl text-white/40 hover:text-red-400 hover:bg-red-500/10 transition-all w-full text-sm"
        @click="auth.logout(); router.push('/login')"
      >
        <span class="text-lg">🚪</span>
        <span class="font-medium">Log Keluar</span>
      </button>
    </div>
  </aside>
</template>
