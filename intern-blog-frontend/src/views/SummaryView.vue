<script setup>
import { onMounted, ref } from 'vue'
import axios from 'axios'

const summary = ref({ counts_by_status: [], recent_posts: [] })

onMounted(async () => {
  const res = await axios.get('/api/method/intern_blog.api.get_post_summary')
  summary.value = res.data.message
})
</script>

<template>
  <div>
    <h1>Post Summary</h1>
    
    <h2>Counts by Status</h2>
    <ul>
      <li v-for="stat in summary.counts_by_status" :key="stat.status">
        {{ stat.status }}: {{ stat.count }}
      </li>
    </ul>
    
    <h2>Recent Posts</h2>
    <ul>
      <li v-for="post in summary.recent_posts" :key="post.title">
        {{ post.title }} by {{ post.author }} on {{ post.publish_date }}
      </li>
    </ul>
  </div>
</template>