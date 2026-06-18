<script setup>
defineProps({
  padding: { type: String, default: 'p-5' },
  glass: { type: Boolean, default: true },
})
</script>

<template>
  <div :class="['rounded-2xl', padding, glass ? 'glass' : 'bg-white/5']">
    <div v-if="$slots.header" class="mb-4 pb-3 border-b border-white/10">
      <slot name="header" />
    </div>
    <slot />
    <div v-if="$slots.footer" class="mt-4 pt-3 border-t border-white/10">
      <slot name="footer" />
    </div>
  </div>
</template>
