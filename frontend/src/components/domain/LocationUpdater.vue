<script setup>
import { ref } from 'vue'
import { useGeolocation } from '../../composables/useGeolocation'

const emit = defineEmits(['update'])
const { lat, lng, error, isLoading, getCurrentPosition } = useGeolocation()
const manualLat = ref('')
const manualLng = ref('')
const mode = ref('gps')

async function handleGps() {
  const ok = await getCurrentPosition()
  if (ok) emit('update', { lat: lat.value, lng: lng.value, method: 'gps' })
}

function handleManual() {
  if (!manualLat.value || !manualLng.value) return
  emit('update', { lat: parseFloat(manualLat.value), lng: parseFloat(manualLng.value), method: 'manual' })
}
</script>

<template>
  <div class="glass rounded-2xl p-4 flex flex-col gap-4">
    <div class="flex gap-2">
      <button
        class="flex-1 py-2 rounded-xl text-sm font-medium transition-all"
        :class="mode === 'gps' ? 'bg-sptr-700/40 text-sptr-300 border border-sptr-700/40' : 'text-white/40 hover:bg-white/5'"
        @click="mode = 'gps'"
      >📡 GPS Auto</button>
      <button
        class="flex-1 py-2 rounded-xl text-sm font-medium transition-all"
        :class="mode === 'manual' ? 'bg-sptr-700/40 text-sptr-300 border border-sptr-700/40' : 'text-white/40 hover:bg-white/5'"
        @click="mode = 'manual'"
      >✍️ Manual</button>
    </div>

    <div v-if="mode === 'gps'">
      <p v-if="lat" class="text-xs text-sptr-500/70 mb-2">📍 {{ lat?.toFixed(5) }}, {{ lng?.toFixed(5) }}</p>
      <p v-if="error" class="text-xs text-red-400 mb-2">{{ error }}</p>
      <BaseButton variant="primary" class="w-full" :loading="isLoading" @click="handleGps">
        Kemaskini Lokasi GPS
      </BaseButton>
    </div>

    <div v-else class="flex flex-col gap-3">
      <BaseInput v-model="manualLat" label="Latitud" placeholder="e.g. 3.8077" type="number" />
      <BaseInput v-model="manualLng" label="Longitud" placeholder="e.g. 103.326" type="number" />
      <BaseButton variant="primary" class="w-full" @click="handleManual">Kemaskini Manual</BaseButton>
    </div>
  </div>
</template>
