<script setup>
defineProps({
  groupName: { type: String, default: '' },
  eta: { type: Number, default: null },
})
defineEmits(['dismiss'])
</script>

<template>
  <div class="glass-strong border-sptr-500/40 rounded-2xl p-4 flex items-center gap-4 animate-pulse">
    <div class="w-12 h-12 rounded-2xl bg-sptr-500/20 flex items-center justify-center text-2xl flex-shrink-0">🕌</div>
    <div class="flex-1">
      <p class="font-semibold text-sptr-300 text-sm">{{ groupName }} dalam perjalanan!</p>
      <p v-if="eta" class="text-xs text-white/60 mt-0.5">Anggaran tiba: ~{{ eta }} minit</p>
    </div>
    <button class="text-white/30 hover:text-white/60 text-xl" @click="$emit('dismiss')">✕</button>
  </div>
</template>
