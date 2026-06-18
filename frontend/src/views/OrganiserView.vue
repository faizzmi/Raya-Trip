<script setup>
import { ref, onMounted, computed } from 'vue'
import { useGroupStore } from '../stores/group.store'
import { useHouseStore } from '../stores/house.store'
import { useAuthStore } from '../stores/auth.store'
import { useNotification } from '../composables/useNotification'
import { notificationService } from '../services/notification.service'
import LocationUpdater from '../components/domain/LocationUpdater.vue'
import RouteList from '../components/domain/RouteList.vue'

const groupStore = useGroupStore()
const houseStore = useHouseStore()
const auth = useAuthStore()
const notify = useNotification()

const showCreateModal = ref(false)
const newGroup = ref({ name: '', event_date: '' })
const groupId = computed(() => auth.user?.group_id)

onMounted(async () => {
  if (groupId.value) {
    await groupStore.fetchGroup(groupId.value)
    await groupStore.fetchRoute(groupId.value)
  }
})

async function handleLocationUpdate({ lat, lng, method }) {
  try {
    await groupStore.updateLocation(groupId.value, lat, lng, method)
    await groupStore.fetchRoute(groupId.value)
    notify.success('Lokasi dikemaskini!')
  } catch {
    notify.error('Gagal kemaskini lokasi')
  }
}

async function handleMarkDone(houseId) {
  await houseStore.markDone(houseId)
  await groupStore.fetchRoute(groupId.value)
  notify.success('Rumah ditanda selesai ✅')
}

async function handleMarkSkipped(houseId) {
  await houseStore.markSkipped(houseId)
  await groupStore.fetchRoute(groupId.value)
  notify.info('Rumah dilangkau ⏭️')
}

async function handleSendNotif(houseId) {
  try {
    await notificationService.sendToHouse(houseId)
    notify.success('Notifikasi dihantar kepada tuan rumah 🔔')
  } catch {
    notify.error('Gagal hantar notifikasi')
  }
}

async function handleCreateGroup() {
  try {
    if (!newGroup.value.name || !newGroup.value.event_date) {
      notify.error('Sila isi semua maklumat')
      return
    }
    await groupStore.createGroup(newGroup.value.name, newGroup.value.event_date)
    await auth.fetchUser() 
    showCreateModal.value = false
    newGroup.value = { name: '', event_date: '' }
    notify.success('Kumpulan berjaya dicipta! 🎉')
  } catch (error) {
    notify.error(error.response?.data?.message || 'Gagal cipta kumpulan')
  }
}

</script>

<template>
  <div class="lg:pl-[var(--sidebar-width)] page-content">
    <div class="px-5 pt-6 pb-4">
      <h1 class="font-display text-xl font-bold text-sptr-300">Panel Penganjur</h1>
      <p class="text-xs text-white/40 mt-0.5">Urus perjalanan tahlil kumpulan anda</p>
    </div>

    <div class="px-5 flex flex-col gap-5">

      <!-- No group state -->
      <div v-if="!groupId" class="glass-strong rounded-3xl p-8 text-center">
        <p class="text-4xl mb-3">🌙</p>
        <p class="text-white/70 font-medium mb-1">Belum ada kumpulan</p>
        <p class="text-white/40 text-sm mb-5">Cipta kumpulan untuk mula perjalanan tahlil</p>
        <BaseButton variant="primary" @click="showCreateModal = true">Cipta Kumpulan</BaseButton>
      </div>

      <template v-else>
        <!-- Group info -->
        <BaseCard>
          <div class="mt-3 pt-3 border-t border-white/10">
            <p class="text-xs text-white/40 mb-1">ID Kumpulan (kongsi dengan tuan rumah)</p>
            <p class="text-xs font-mono text-sptr-300 break-all">{{ groupStore.currentGroup?.group_id }}</p>
          </div>
          <template #header>
            <div class="flex items-center justify-between">
              <span class="text-sm font-semibold text-sptr-300">{{ groupStore.currentGroup?.name }}</span>
              <BaseBadge status="current" />
            </div>
          </template>
          <div class="flex gap-4 text-center">
            <div class="flex-1">
              <p class="text-2xl font-bold text-sptr-300">{{ groupStore.route.filter(h => h.status === 'done').length }}</p>
              <p class="text-xs text-white/40 mt-0.5">Selesai</p>
            </div>
            <div class="flex-1">
              <p class="text-2xl font-bold text-white">{{ groupStore.route.filter(h => h.status === 'waiting').length }}</p>
              <p class="text-xs text-white/40 mt-0.5">Menunggu</p>
            </div>
            <div class="flex-1">
              <p class="text-2xl font-bold text-gray-400">{{ groupStore.route.filter(h => h.status === 'skipped').length }}</p>
              <p class="text-xs text-white/40 mt-0.5">Langkau</p>
            </div>
          </div>
        </BaseCard>

        <!-- Location updater -->
        <div>
          <p class="text-sm font-medium text-white/60 mb-2">📍 Kemaskini Lokasi</p>
          <LocationUpdater @update="handleLocationUpdate" />
        </div>

        <!-- Route list with actions -->
        <div>
          <p class="text-sm font-medium text-white/60 mb-2">🏠 Senarai Rumah</p>
          <RouteList
            :houses="groupStore.route"
            :show-actions="true"
            @mark-done="handleMarkDone"
            @mark-skipped="handleMarkSkipped"
            @send-notif="handleSendNotif"
          />
        </div>
      </template>
    </div>
  </div>

  <!-- Create group modal -->
  <BaseModal v-model="showCreateModal" title="Cipta Kumpulan Baharu">
    <div class="flex flex-col gap-4">
      <BaseInput v-model="newGroup.name" label="Nama Kumpulan" placeholder="Kumpulan Tahlil 2026" icon="🕌" />
      <BaseInput v-model="newGroup.event_date" label="Tarikh" type="date" icon="📅" />
    </div>
    <template #footer>
      <BaseButton variant="ghost" @click="showCreateModal = false">Batal</BaseButton>
      <BaseButton variant="primary" @click="handleCreateGroup">Cipta</BaseButton>
    </template>
  </BaseModal>
</template>
