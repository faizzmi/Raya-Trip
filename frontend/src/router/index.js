import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth.store'

const routes = [
  { path: '/', name: 'Home', component: () => import('../views/HomeView.vue') },
  { path: '/login', name: 'Login', component: () => import('../views/LoginView.vue'), meta: { redirectIfAuth: true } },
  { path: '/register', name: 'Register', component: () => import('../views/RegisterView.vue'), meta: { redirectIfAuth: true } },
  { path: '/dashboard', name: 'Dashboard', component: () => import('../views/DashboardView.vue'), meta: { requireAuth: true } },
  { path: '/organiser', name: 'Organiser', component: () => import('../views/OrganiserView.vue'), meta: { requireAuth: true, requireRole: 'organiser' } },
  { path: '/host/register', name: 'HostRegister', component: () => import('../views/HostRegisterView.vue'), meta: { requireAuth: true, requireRole: 'host' } },
  { path: '/profile', name: 'Profile', component: () => import('../views/ProfileView.vue'), meta: { requireAuth: true } },
  { path: '/notifications', name: 'Notifications', component: () => import('../views/NotificationHistoryView.vue'), meta: { requireAuth: true } },
  { path: '/:pathMatch(.*)*', redirect: '/' },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior: () => ({ top: 0 }),
})

router.beforeEach(async (to) => {
  const auth = useAuthStore()

  if (!auth.user && auth.session) {
    await auth.fetchUser()
  }

  if (to.meta.requireAuth && !auth.isLoggedIn) {
    return { name: 'Login' }
  }

  if (to.meta.redirectIfAuth && auth.isLoggedIn) {
    return { name: 'Dashboard' }
  }

  if (to.meta.requireRole && auth.user?.role !== to.meta.requireRole) {
    return { name: 'Dashboard' }
  }
})

export default router
