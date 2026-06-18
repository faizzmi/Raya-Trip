import api from './api'

export const groupService = {
  async create(payload) {
    const { data } = await api.post('/groups', payload)
    return data
  },

  async getById(groupId) {
    const { data } = await api.get(`/groups/${groupId}`)
    return data
  },

  async updateLocation(groupId, lat, lng, method = 'gps') {
    const { data } = await api.patch(`/groups/${groupId}/location`, { lat, lng, method })
    return data
  },

  async getRoute(groupId) {
    const { data } = await api.get(`/groups/${groupId}/route`)
    return data
  },
}
