<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth.store'
import { useNotification } from '../composables/useNotification'

const router = useRouter()
const auth = useAuthStore()
const notify = useNotification()

const phone = ref('')
const password = ref('')
const errors = ref({})

async function handleLogin() {
  errors.value = {}
  if (!phone.value) errors.value.phone = 'Nombor telefon diperlukan'
  if (!password.value) errors.value.password = 'Kata laluan diperlukan'
  if (Object.keys(errors.value).length) return

  try {
    await auth.login(phone.value, password.value)
    router.push('/dashboard')
  } catch (e) {
    notify.error(e?.response?.data?.detail || 'Log masuk gagal')
  }
}
</script>

<template>
  <div class="min-h-dvh flex items-center justify-center px-6 py-12">
    <div class="w-full max-w-sm flex flex-col gap-8">
      <!-- Header -->
      <div class="text-center">
        <span class="text-4xl">🕌</span>
        <h2 class="font-display text-2xl font-bold text-sptr-300 mt-3">Selamat Kembali</h2>
        <p class="text-white/40 text-sm mt-1">Log masuk untuk meneruskan</p>
      </div>

      <!-- Form -->
      <div class="glass-strong rounded-3xl p-6 flex flex-col gap-5">
        <BaseInput v-model="phone" label="Nombor Telefon" placeholder="0123456789" type="tel" icon="📱" :error="errors.phone" />
        <BaseInput v-model="password" label="Kata Laluan" placeholder="••••••" type="password" icon="🔒" :error="errors.password" />
        <BaseButton variant="primary" size="lg" class="w-full mt-1" :loading="auth.isLoading" @click="handleLogin">
          Log Masuk
        </BaseButton>
      </div>

      <p class="text-center text-sm text-white/40">
        Belum ada akaun?
        <button class="text-sptr-400 hover:text-sptr-300 font-medium ml-1" @click="router.push('/register')">Daftar sekarang</button>
      </p>
    </div>
  </div>
</template>
