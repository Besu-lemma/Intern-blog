<script setup>
import { onMounted, ref } from 'vue'
import axios from 'axios'

const summary = ref({})

onMounted(async () => {
  const res = await axios.get('/api/method/intern_blog.api.get_post_summary')
  summary.value = res.data.message
})
</script>

<template>
  <div>
    <h2>Post Summary</h2>
    <ul>
      <li v-for="stat in summary.counts_by_status" :key="stat.status">{{ stat.status }}: {{ stat.count }}</li>
    </ul>
    <h3>Recent Posts</h3>
    <ul>
      <li v-for="post in summary.recent_posts" :key="post.title">{{ post.title }} by {{ post.author }}</li>
    </ul>
  </div>
</template>