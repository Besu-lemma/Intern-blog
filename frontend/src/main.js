import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import router from './router'
import { setConfig, resourcesPlugin, frappeRequest } from 'frappe-ui'

setConfig('resourceFetcher', frappeRequest)
app.use(resourcesPlugin)
createApp(App).mount('#app')
App.use(router)
// App.use(frappeUI)