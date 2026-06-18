<script setup>
import { ref, onMounted, computed } from 'vue'
import { useGroupStore } from '../stores/group.store'
import { useAuthStore } from '../stores/auth.store'
import { useRealtime } from '../composables/useRealtime'
import MapView from '../components/domain/MapView.vue'
import RouteList from '../components/domain/RouteList.vue'

const groupStore = useGroupStore()
const auth = useAuthStore()
const { subscribeToGroup, subscribeToHouses } = useRealtime()

const activeTab = ref('map')

const groupId = computed(() => auth.user?.group_id)

onMounted(async () => {
  if (!groupId.value) return
  await groupStore.fetchGroup(groupId.value)
  await groupStore.fetchRoute(groupId.value)
  subscribeToGroup(groupId.value)
  subscribeToHouses(groupId.value, (updated) => {
    const house = groupStore.route.find(h => h.house_id === updated.house_id)
    if (house) Object.assign(house, updated)
  })
})
</script>

<template>
  <div class="lg:pl-[var(--sidebar-width)] min-h-dvh">
    <div class="flex flex-col h-dvh">

      <!-- Header -->
      <div class="px-5 pt-6 pb-4 flex items-center justify-between">
        <div>
          <h1 class="font-display text-xl font-bold text-sptr-300">Papan Pemuka</h1>
          <p class="text-xs text-white/40 mt-0.5">{{ groupStore.currentGroup?.name || 'Tiada kumpulan aktif' }}</p>
        </div>
        <div v-if="groupStore.currentGroup" class="glass px-3 py-1.5 rounded-full text-xs text-sptr-400 border border-sptr-700/30">
          🟢 Aktif
        </div>
      </div>

      <!-- Tab switcher (mobile) -->
      <div class="lg:hidden px-5 mb-4">
        <div class="glass rounded-2xl p-1 flex gap-1">
          <button
            v-for="tab in [{ id: 'map', label: '🗺️ Peta' }, { id: 'route', label: '📋 Laluan' }]"
            :key="tab.id"
            class="flex-1 py-2 rounded-xl text-sm font-medium transition-all"
            :class="activeTab === tab.id ? 'bg-sptr-700/40 text-sptr-300' : 'text-white/40'"
            @click="activeTab = tab.id"
          >{{ tab.label }}</button>
        </div>
      </div>

      <!-- Content -->
      <div class="flex-1 overflow-hidden lg:flex lg:gap-4 lg:px-5 lg:pb-5">

        <!-- Map -->
        <div
          class="h-64 mx-5 mb-4 lg:h-full lg:flex-1 lg:mx-0 lg:mb-0"
          :class="activeTab !== 'map' ? 'hidden lg:block' : ''"
        >
          <MapView
            :group-lat="groupStore.currentGroup?.current_lat"
            :group-lng="groupStore.currentGroup?.current_lng"
            :houses="groupStore.route"
          />
        </div>

        <!-- Route list -->
        <div
          class="flex-1 overflow-y-auto px-5 pb-4 lg:w-80 lg:flex-none lg:px-0 scrollbar-hide"
          :class="activeTab !== 'route' ? 'hidden lg:block' : ''"
        >
          <h2 class="text-sm font-semibold text-white/60 mb-3 lg:text-base">Senarai Rumah ({{ groupStore.route.length }})</h2>
          <RouteList :houses="groupStore.route" />
        </div>

      </div>
    </div>

    <!-- Bottom nav padding -->
    <div class="h-[var(--nav-height)] lg:hidden" />
  </div>
</template>
