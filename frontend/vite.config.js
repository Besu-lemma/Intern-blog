import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

import frappeui from "frappe-ui/vite";
// https://vite.dev/config/
export default defineConfig({
  resolve: {
    alias: {
      "feather-icons": "feather-icons/dist/feather.js",
    },
  },
  plugins: [vue(),
  frappeui(),
  ],
})
