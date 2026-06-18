import { createApp } from 'vue'
import { createPinia } from 'pinia'
import router from './router'
import App from './App.vue'
import './assets/styles/main.css'

// Auto-register all Base components globally
import BaseButton from './components/base/BaseButton.vue'
import BaseInput from './components/base/BaseInput.vue'
import BaseCard from './components/base/BaseCard.vue'
import BaseBadge from './components/base/BaseBadge.vue'
import BaseModal from './components/base/BaseModal.vue'
import BaseSpinner from './components/base/BaseSpinner.vue'

const app = createApp(App)

app.use(createPinia())
app.use(router)

// Global base components — no need to import in SFCs
app.component('BaseButton', BaseButton)
app.component('BaseInput', BaseInput)
app.component('BaseCard', BaseCard)
app.component('BaseBadge', BaseBadge)
app.component('BaseModal', BaseModal)
app.component('BaseSpinner', BaseSpinner)

app.mount('#app')
