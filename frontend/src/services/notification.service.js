import api from './api'

export const notificationService = {
  async subscribe(subscription) {
    const { data } = await api.post('/notifications/subscribe', subscription)
    return data
  },

  async sendToHouse(houseId) {
    const { data } = await api.post(`/notifications/${houseId}`)
    return data
  },
}
