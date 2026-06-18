import { ref } from 'vue'

export function useGeolocation() {
  const lat = ref(null)
  const lng = ref(null)
  const error = ref(null)
  const isLoading = ref(false)

  async function getCurrentPosition() {
    if (!navigator.geolocation) {
      error.value = 'Geolocation tidak disokong / Geolocation not supported'
      return false
    }

    isLoading.value = true
    error.value = null

    return new Promise((resolve) => {
      navigator.geolocation.getCurrentPosition(
        (pos) => {
          lat.value = pos.coords.latitude
          lng.value = pos.coords.longitude
          isLoading.value = false
          resolve(true)
        },
        (err) => {
          error.value = 'Gagal dapat lokasi / Failed to get location'
          isLoading.value = false
          resolve(false)
        },
        { enableHighAccuracy: true, timeout: 10000, maximumAge: 5000 }
      )
    })
  }

  function watchPosition(callback) {
    if (!navigator.geolocation) return null
    return navigator.geolocation.watchPosition(
      (pos) => {
        lat.value = pos.coords.latitude
        lng.value = pos.coords.longitude
        callback({ lat: lat.value, lng: lng.value })
      },
      () => {},
      { enableHighAccuracy: true, maximumAge: 10000 }
    )
  }

  function clearWatch(watchId) {
    if (watchId) navigator.geolocation.clearWatch(watchId)
  }

  return { lat, lng, error, isLoading, getCurrentPosition, watchPosition, clearWatch }
}
