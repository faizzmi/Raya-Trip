import { defineStore } from 'pinia'
import { ref } from 'vue'
import { houseService } from '../services/house.service'

export const useHouseStore = defineStore('house', () => {
  const houses = ref([])
  const nearest = ref([])
  const isLoading = ref(false)

  async function registerHouse(payload) {
    isLoading.value = true
    try {
      return await houseService.register(payload)
    } finally {
      isLoading.value = false
    }
  }

  async function fetchNearest(groupId, lat, lng) {
    const res = await houseService.getNearest(groupId, lat, lng)
    nearest.value = res.data
  }

  async function markDone(houseId) {
    await houseService.updateStatus(houseId, 'done')
    updateLocalStatus(houseId, 'done')
  }

  async function markSkipped(houseId) {
    await houseService.updateStatus(houseId, 'skipped')
    updateLocalStatus(houseId, 'skipped')
  }

  async function markCurrent(houseId) {
    await houseService.updateStatus(houseId, 'current')
    updateLocalStatus(houseId, 'current')
  }

  function updateLocalStatus(houseId, status) {
    const h = houses.value.find((h) => h.house_id === houseId)
    if (h) h.status = status
  }

  return { houses, nearest, isLoading, registerHouse, fetchNearest, markDone, markSkipped, markCurrent }
})
