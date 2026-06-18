import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authService } from '../services/auth.service'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const session = ref(localStorage.getItem('sptr_token'))
  const isLoading = ref(false)

  const isLoggedIn = computed(() => !!session.value && !!user.value)

  async function login(phone, password) {
    isLoading.value = true
    try {
      const res = await authService.login(phone, password)
      session.value = res.data.access_token
      user.value = res.data.user
      localStorage.setItem('sptr_token', res.data.access_token)
      return res
    } finally {
      isLoading.value = false
    }
  }

  async function register(payload) {
    isLoading.value = true
    try {
      return await authService.register(payload)
    } finally {
      isLoading.value = false
    }
  }

  async function fetchUser() {
    try {
      const res = await authService.getMe()
      user.value = res.data
    } catch {
      logout()
    }
  }

  function logout() {
    user.value = null
    session.value = null
    localStorage.removeItem('sptr_token')
  }

  // Init — fetch user if token exists
  if (session.value) fetchUser()

  return { user, session, isLoading, isLoggedIn, login, register, fetchUser, logout }
})
