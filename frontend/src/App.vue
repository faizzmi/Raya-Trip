<script setup>
import { RouterView } from 'vue-router'
import AppNav from './components/layout/AppNav.vue'
import AppToast from './components/layout/AppToast.vue'
import { useAuthStore } from './stores/auth.store'

const auth = useAuthStore()
</script>

<template>
  <div class="min-h-dvh">
    <RouterView />
    <AppNav v-if="auth.isLoggedIn" />
    <AppToast />
  </div>
</template>
