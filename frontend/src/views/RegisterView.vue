<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth.store'
import { useNotification } from '../composables/useNotification'

const router = useRouter()
const auth = useAuthStore()
const notify = useNotification()

const form = ref({ name: '', phone: '', password: '', role: 'jemaah' })
const errors = ref({})

const roles = [
  { value: 'jemaah', label: '👥 Ahli Jemaah', desc: 'Mengikut kumpulan tahlil' },
  { value: 'host', label: '🏠 Tuan Rumah', desc: 'Mendaftar rumah untuk dilawati' },
  { value: 'organiser', label: '🧭 Penganjur', desc: 'Menguruskan perjalanan kumpulan' },
]

async function handleRegister() {
  errors.value = {}
  if (!form.value.name) errors.value.name = 'Nama diperlukan'
  if (!form.value.phone) errors.value.phone = 'Nombor telefon diperlukan'
  if (!form.value.password || form.value.password.length < 6) errors.value.password = 'Minimum 6 aksara'
  if (Object.keys(errors.value).length) return

  try {
    await auth.register(form.value)
    notify.success('Akaun berjaya didaftar! Sila log masuk.')
    router.push('/login')
  } catch (e) {
    notify.error(e?.response?.data?.detail || 'Pendaftaran gagal')
  }
}
</script>

<template>
  <div class="min-h-dvh flex items-center justify-center px-6 py-12">
    <div class="w-full max-w-sm flex flex-col gap-6">
      <div class="text-center">
        <span class="text-4xl">✨</span>
        <h2 class="font-display text-2xl font-bold text-sptr-300 mt-3">Daftar Akaun</h2>
        <p class="text-white/40 text-sm mt-1">Sertai komuniti tahlil raya</p>
      </div>

      <div class="glass-strong rounded-3xl p-6 flex flex-col gap-5">
        <BaseInput v-model="form.name" label="Nama Penuh" placeholder="Ahmad bin Ali" icon="👤" :error="errors.name" />
        <BaseInput v-model="form.phone" label="Nombor Telefon" placeholder="0123456789" type="tel" icon="📱" :error="errors.phone" />
        <BaseInput v-model="form.password" label="Kata Laluan" placeholder="Minimum 6 aksara" type="password" icon="🔒" :error="errors.password" />

        <!-- Role selector -->
        <div>
          <p class="text-sm font-medium text-sptr-300/80 mb-2">Peranan</p>
          <div class="flex flex-col gap-2">
            <button
              v-for="r in roles" :key="r.value"
              class="flex items-center gap-3 p-3 rounded-xl border transition-all text-left"
              :class="form.role === r.value ? 'border-sptr-500/50 bg-sptr-700/20 text-white' : 'border-white/10 text-white/50 hover:border-white/20'"
              @click="form.role = r.value"
            >
              <span class="text-lg">{{ r.label.split(' ')[0] }}</span>
              <div>
                <p class="text-sm font-medium">{{ r.label.split(' ').slice(1).join(' ') }}</p>
                <p class="text-xs opacity-60">{{ r.desc }}</p>
              </div>
              <span v-if="form.role === r.value" class="ml-auto text-sptr-500">✓</span>
            </button>
          </div>
        </div>

        <BaseButton variant="primary" size="lg" class="w-full mt-1" :loading="auth.isLoading" @click="handleRegister">
          Daftar Sekarang
        </BaseButton>
      </div>

      <p class="text-center text-sm text-white/40">
        Sudah ada akaun?
        <button class="text-sptr-400 hover:text-sptr-300 font-medium ml-1" @click="router.push('/login')">Log masuk</button>
      </p>
    </div>
  </div>
</template>
