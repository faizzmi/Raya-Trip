import api from './api'

export const houseService = {
  async register(payload) {
    const { data } = await api.post('/houses', payload)
    return data
  },

  async getNearest(groupId, lat, lng, limit = 5) {
    const { data } = await api.get('/houses/nearest', {
      params: { group_id: groupId, lat, lng, limit },
    })
    return data
  },

  async updateStatus(houseId, status) {
    const { data } = await api.patch(`/houses/${houseId}/status`, { status })
    return data
  },
}
