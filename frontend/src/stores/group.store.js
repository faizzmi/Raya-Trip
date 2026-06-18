import { defineStore } from 'pinia'
import { ref } from 'vue'
import { groupService } from '../services/group.service'

export const useGroupStore = defineStore('group', () => {
  const currentGroup = ref(null)
  const route = ref([])
  const isLoading = ref(false)

  async function fetchGroup(groupId) {
    isLoading.value = true
    try {
      const res = await groupService.getById(groupId)
      currentGroup.value = res.data
    } finally {
      isLoading.value = false
    }
  }

  async function fetchRoute(groupId) {
    const res = await groupService.getRoute(groupId)
    route.value = res.data
  }

  async function updateLocation(groupId, lat, lng, method = 'gps') {
    const res = await groupService.updateLocation(groupId, lat, lng, method)
    if (currentGroup.value) {
      currentGroup.value.current_lat = lat
      currentGroup.value.current_lng = lng
    }
    return res
  }

  async function createGroup(name, event_date) {
    const res = await groupService.create({ name, event_date })
    currentGroup.value = res.data
    return res
  }

  function updateLocationFromRealtime(payload) {
    if (currentGroup.value && currentGroup.value.group_id === payload.group_id) {
      currentGroup.value.current_lat = payload.current_lat
      currentGroup.value.current_lng = payload.current_lng
    }
  }

  return { currentGroup, route, isLoading, fetchGroup, fetchRoute, updateLocation, updateLocationFromRealtime, createGroup }
})
