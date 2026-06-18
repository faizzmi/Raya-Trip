<script setup>
defineProps({
  status: { type: String, default: 'waiting' },
})

const config = {
  waiting:  { label: 'Menunggu', cls: 'bg-white/10 text-white/60 border-white/15' },
  current:  { label: 'Sedang Dilawati', cls: 'bg-sptr-500/20 text-sptr-300 border-sptr-500/40 animate-pulse' },
  done:     { label: 'Selesai', cls: 'bg-green-500/20 text-green-400 border-green-500/40' },
  skipped:  { label: 'Dilangkau', cls: 'bg-gray-500/20 text-gray-400 border-gray-500/40' },
}
</script>

<template>
  <span :class="['inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium border', config[status]?.cls]">
    {{ config[status]?.label || status }}
  </span>
</template>
