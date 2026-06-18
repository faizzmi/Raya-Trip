import { ref, onUnmounted } from 'vue'

export function useMap() {
  let map = null
  let groupMarker = null
  const houseMarkers = ref(new Map())

  async function initMap(elementId, options = {}) {
    const L = await import('leaflet')
    await import('leaflet/dist/leaflet.css')

    map = L.map(elementId, {
      center: options.center || [3.8077, 103.326],
      zoom: options.zoom || 14,
      zoomControl: false,
      attributionControl: false,
    })

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
    }).addTo(map)

    return map
  }

  function createGroupIcon(L) {
    return L.divIcon({
      html: '<div style="width:42px;height:42px;border-radius:50%;background:linear-gradient(135deg,#84B179,#A2CB8B);border:3px solid #C7EABB;display:flex;align-items:center;justify-content:center;font-size:20px;box-shadow:0 0 0 8px rgba(162,203,139,0.25);">🕌</div>',
      className: '',
      iconSize: [42, 42],
      iconAnchor: [21, 21],
    })
  }

  function createHouseIcon(L, status) {
    const colors = {
      waiting: '#84B179',
      current: '#A2CB8B',
      done: '#4ade80',
      skipped: '#6b7280',
    }
    const color = colors[status] || colors.waiting
    return L.divIcon({
      html: `<div style="width:32px;height:32px;border-radius:50%;background:${color};border:2px solid rgba(255,255,255,0.4);display:flex;align-items:center;justify-content:center;font-size:14px;box-shadow:0 2px 8px rgba(0,0,0,0.3);">🏠</div>`,
      className: '',
      iconSize: [32, 32],
      iconAnchor: [16, 16],
    })
  }

  async function updateGroupPin(lat, lng) {
    const L = await import('leaflet')
    if (!map) return
    if (groupMarker) {
      groupMarker.setLatLng([lat, lng])
    } else {
      groupMarker = L.marker([lat, lng], { icon: createGroupIcon(L) }).addTo(map)
    }
    map.panTo([lat, lng])
  }

  async function setHouseMarkers(houses) {
    const L = await import('leaflet')
    if (!map) return

    houseMarkers.value.forEach((m) => m.remove())
    houseMarkers.value.clear()

    houses.forEach((house) => {
      const marker = L.marker([house.lat, house.lng], {
        icon: createHouseIcon(L, house.status),
      })
        .addTo(map)
        .bindPopup(`<b>${house.address}</b><br>Status: ${house.status}`)
      houseMarkers.value.set(house.house_id, marker)
    })
  }

  onUnmounted(() => { if (map) map.remove() })

  return { initMap, updateGroupPin, setHouseMarkers }
}
