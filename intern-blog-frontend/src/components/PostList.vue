<script setup>
import { onMounted, ref, emit } from 'vue'
import axios from 'axios'

const posts = ref([])
const filters = ref({ status: '', category: '', author: '' })
const selectedPosts = ref([])

onMounted(fetchPosts)

async function fetchPosts() {
  const params = new URLSearchParams(filters.value)
  const res = await axios.get('/api/resource/IB Post', { params })
  posts.value = res.data.data
}

function selectPost(post) {
  emit('select-post', post)
}

async function bulkPublish() {
  await axios.post('/api/method/intern_blog.api.bulk_publish', { post_names: JSON.stringify(selectedPosts.value) })
  fetchPosts()
}
</script>

<template>
  <div>
    <h2>Posts</h2>
    
    <input v-model="filters.status" placeholder="Status" @change="fetchPosts" />
    <input v-model="filters.category" placeholder="Category" @change="fetchPosts" />
    <input v-model="filters.author" placeholder="Author" @change="fetchPosts" />
    
    <table>
      <tr v-for="post in posts" :key="post.name">
        <td><input type="checkbox" v-model="selectedPosts" :value="post.name" /></td>
        <td @click="selectPost(post)">{{ post.title }}</td>
        <td>{{ post.status }}</td>
      </tr>
    </table>
    <button @click="bulkPublish">Bulk Publish</button>
  </div>
</template>