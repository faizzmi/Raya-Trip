<script setup>
import { onMounted, watch } from 'vue'
import { useMap } from '../../composables/useMap'

const props = defineProps({
  groupLat: { type: Number, default: null },
  groupLng: { type: Number, default: null },
  houses: { type: Array, default: () => [] },
})

const { initMap, updateGroupPin, setHouseMarkers } = useMap()

onMounted(async () => {
  await initMap('map-container', {
    center: [props.groupLat || 3.8077, props.groupLng || 103.326],
    zoom: 14,
  })
  if (props.groupLat && props.groupLng) {
    await updateGroupPin(props.groupLat, props.groupLng)
  }
  if (props.houses.length) await setHouseMarkers(props.houses)
})

watch(() => [props.groupLat, props.groupLng], async ([lat, lng]) => {
  if (lat && lng) await updateGroupPin(lat, lng)
})

watch(() => props.houses, async (houses) => {
  if (houses.length) await setHouseMarkers(houses)
}, { deep: true })
</script>

<template>
  <div id="map-container" class="w-full h-full rounded-2xl overflow-hidden" />
</template>
