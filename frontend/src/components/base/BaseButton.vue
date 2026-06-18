<script setup>
defineProps({
  variant: { type: String, default: 'primary' },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
  type: { type: String, default: 'button' },
  size: { type: String, default: 'md' },
})
</script>

<template>
  <button
    :type="type"
    :disabled="disabled || loading"
    :class="[
      'inline-flex items-center justify-center gap-2 font-semibold transition-all duration-200 select-none',
      'disabled:opacity-50 disabled:cursor-not-allowed active:scale-95',
      size === 'sm' ? 'px-4 py-2 text-sm rounded-xl' : size === 'lg' ? 'px-8 py-4 text-base rounded-2xl' : 'px-6 py-3 text-sm rounded-xl',
      variant === 'primary' && 'bg-sptr-700 text-white hover:bg-sptr-500 shadow-lg shadow-sptr-700/30',
      variant === 'secondary' && 'border border-sptr-700/50 text-sptr-300 hover:bg-sptr-700/20 glass',
      variant === 'ghost' && 'text-sptr-400 hover:text-sptr-300 hover:bg-white/5',
      variant === 'danger' && 'bg-red-500/80 text-white hover:bg-red-500 backdrop-blur',
      variant === 'glass' && 'glass text-sptr-300 hover:bg-white/10 border-sptr-500/30',
    ]"
  >
    <BaseSpinner v-if="loading" size="sm" />
    <slot />
  </button>
</template>
