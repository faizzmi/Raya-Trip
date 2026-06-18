<script setup>
import { ref } from 'vue'
import { useHouseStore } from '../stores/house.store'
import { useAuthStore } from '../stores/auth.store'
import { useGeolocation } from '../composables/useGeolocation'
import { useNotification } from '../composables/useNotification'

const houseStore = useHouseStore()
const auth = useAuthStore()
const { lat, lng, isLoading: gpsLoading, getCurrentPosition } = useGeolocation()
const notify = useNotification()

const form = ref({ group_id: '', address: '', lat: '', lng: '' })
const registered = ref(false)

async function useGps() {
  const ok = await getCurrentPosition()
  if (ok) {
    form.value.lat = lat.value
    form.value.lng = lng.value
  }
}

async function handleRegister() {
  try {
    await houseStore.registerHouse({
      group_id: form.value.group_id,
      address: form.value.address,
      lat: parseFloat(form.value.lat),
      lng: parseFloat(form.value.lng),
    })
    registered.value = true
    notify.success('Rumah berjaya didaftarkan! 🏠')
  } catch (e) {
    notify.error(e?.response?.data?.detail || 'Gagal daftar rumah')
  }
}
</script>

<template>
  <div class="lg:pl-[var(--sidebar-width)] page-content">
    <div class="px-5 pt-6 pb-4">
      <h1 class="font-display text-xl font-bold text-sptr-300">Daftar Rumah</h1>
      <p class="text-xs text-white/40 mt-0.5">Daftarkan rumah anda untuk dilawati</p>
    </div>

    <div class="px-5">
      <!-- Success state -->
      <div v-if="registered" class="glass-strong rounded-3xl p-8 text-center">
        <p class="text-5xl mb-4">🏠✅</p>
        <h2 class="font-display text-xl font-bold text-sptr-300 mb-2">Rumah Berjaya Didaftar!</h2>
        <p class="text-white/50 text-sm">Kumpulan tahlil akan melawat rumah anda. Anda akan menerima notifikasi apabila mereka dalam perjalanan.</p>
      </div>

      <!-- Form -->
      <div v-else class="glass-strong rounded-3xl p-6 flex flex-col gap-5">
        <BaseInput v-model="form.group_id" label="ID Kumpulan" placeholder="Dapatkan dari penganjur" icon="🔑" />
        <BaseInput v-model="form.address" label="Alamat Rumah" placeholder="No 12, Jalan Maju, Kuantan" icon="🏠" />

        <div>
          <p class="text-sm font-medium text-sptr-300/80 mb-2">Koordinat GPS</p>
          <div class="flex gap-2 mb-3">
            <BaseButton variant="glass" size="sm" class="flex-1" :loading="gpsLoading" @click="useGps">
              📡 Guna GPS
            </BaseButton>
          </div>
          <div class="flex gap-3">
            <BaseInput v-model="form.lat" placeholder="Latitud" type="number" class="flex-1" />
            <BaseInput v-model="form.lng" placeholder="Longitud" type="number" class="flex-1" />
          </div>
          <p v-if="lat" class="text-xs text-sptr-500/70 mt-1">📍 {{ lat?.toFixed(5) }}, {{ lng?.toFixed(5) }}</p>
        </div>

        <BaseButton variant="primary" size="lg" class="w-full" :loading="houseStore.isLoading" @click="handleRegister">
          Daftar Rumah
        </BaseButton>
      </div>
    </div>
  </div>
</template>
