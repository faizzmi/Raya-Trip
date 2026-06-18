import api from './api'

export const authService = {
  async register(payload) {
    const { data } = await api.post('/auth/register', payload)
    return data
  },

  async login(phone, password) {
    const { data } = await api.post('/auth/login', { phone, password })
    return data
  },

  async getMe() {
    const { data } = await api.get('/auth/me')
    return data
  },
}
