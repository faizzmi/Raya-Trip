<script setup>
defineProps({
  houses: { type: Array, default: () => [] },
  showActions: { type: Boolean, default: false },
})

defineEmits(['mark-done', 'mark-skipped', 'send-notif'])
</script>

<template>
  <div class="flex flex-col gap-3">
    <div v-if="!houses.length" class="text-center py-8 text-white/40 text-sm">
      Tiada rumah dalam laluan / No houses in route
    </div>
    <TransitionGroup name="list" tag="div" class="flex flex-col gap-3">
      <div
        v-for="house in houses"
        :key="house.house_id"
        class="glass rounded-2xl p-4 flex items-start gap-3"
        :class="house.status === 'current' ? 'border-sptr-500/50' : ''"
      >
        <div class="w-10 h-10 rounded-xl flex items-center justify-center text-lg flex-shrink-0"
             :class="house.status === 'done' ? 'bg-green-500/20' : house.status === 'current' ? 'bg-sptr-500/20 animate-pulse' : 'bg-white/8'">
          {{ house.status === 'done' ? '✅' : house.status === 'current' ? '📍' : house.status === 'skipped' ? '⏭️' : '🏠' }}
        </div>
        <div class="flex-1 min-w-0">
          <p class="text-sm font-medium text-white truncate">{{ house.address }}</p>
          <div class="flex items-center gap-2 mt-1 flex-wrap">
            <BaseBadge :status="house.status" />
            <span v-if="house.distance_km" class="text-xs text-white/40">{{ house.distance_km }} km</span>
            <span v-if="house.eta_minutes" class="text-xs text-sptr-500/70">~{{ house.eta_minutes }} min</span>
          </div>
        </div>
        <div v-if="showActions && house.status === 'waiting'" class="flex flex-col gap-1.5">
          <BaseButton size="sm" variant="primary" @click="$emit('mark-done', house.house_id)">✓</BaseButton>
          <BaseButton size="sm" variant="ghost" @click="$emit('mark-skipped', house.house_id)">⏭</BaseButton>
          <BaseButton size="sm" variant="glass" @click="$emit('send-notif', house.house_id)">🔔</BaseButton>
        </div>
      </div>
    </TransitionGroup>
  </div>
</template>

<style scoped>
.list-enter-active, .list-leave-active { transition: all 0.3s ease; }
.list-enter-from, .list-leave-to { opacity: 0; transform: translateX(-16px); }
</style>
