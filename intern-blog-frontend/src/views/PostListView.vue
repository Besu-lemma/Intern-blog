<script setup>
import { onMounted, ref } from 'vue';
import axios from 'axios';

const posts = ref([]);
const filters = ref({ status: '', category: '', author: '' });
const selectedPosts = ref([]);
const newComments = ref({});  
const currentPage = ref(1);
const pageSize = 5;
const totalPosts = ref(0);
const totalPages = ref(1);
const errorMessage = ref('');

onMounted(fetchPosts);

async function fetchPosts() {
  errorMessage.value = '';
  try {
    let countRes;
    try {
      countRes = await axios.get('/api/method/intern_blog.intern_blog.api.get_post_summary');
      totalPosts.value = countRes.data.message.total_posts || 0;
    } catch {
      totalPosts.value = 0;
    }
    totalPages.value = Math.ceil(totalPosts.value / pageSize) || 1;

    const params = new URLSearchParams(filters.value);
    params.set('fields', JSON.stringify(["name", "title", "content", "status", "author", "publish_date", "category", "tags", "comments", "image"]));
    params.set('limit_start', (currentPage.value - 1) * pageSize);
    params.set('limit', pageSize);
    const res = await axios.get('/api/resource/IB Post', { params });
    posts.value = res.data.data || [];
    if (posts.value.length === 0 && totalPosts.value > 0) {
      errorMessage.value = 'No posts match filters on this page.';
    }
    console.log('Fetched posts:', posts.value);
  } catch (error) {
    errorMessage.value = 'Error fetching posts: ' + (error.response ? error.response.data.message : error.message);
    console.error(error);
  }
}

function changePage(page) {
  currentPage.value = Math.max(1, Math.min(page, totalPages.value));
  fetchPosts();
}

async function bulkPublish() {
  if (selectedPosts.value.length === 0) return;
  try {
    await axios.post('/api/method/intern_blog.intern_blog.api.bulk_publish', { post_names: (selectedPosts.value) });
    selectedPosts.value = [];
    await fetchPosts();
  } catch (error) {
    console.error('Bulk publish error:', error.response ? error.response.data : error);
  }
}

async function addComment(post) {
  const commentText = newComments.value[post.name] || '';
  if (!commentText) return;
  try {
    await axios.post('/api/resource/IB Comment', {
      doctype: 'IB Comment',
      parent: post.name,
      parentfield: 'comments',
      parenttype: 'IB Post',
      content: commentText,
      author: 'Current User'
    });
    // Clear only this post's comment input
    newComments.value[post.name] = '';
    // Refresh all posts (or optimize to refresh only this post)
    await fetchPosts();
  } catch (error) {
    console.error('Add comment error:', error.response ? error.response.data : error);
  }
}
</script>

<template>
  <div>
    <h1>Blog Posts</h1>
    
    <!-- Filters -->
    <div class="filters">
      <input v-model="filters.status" placeholder="Filter by Status (Draft/Published)" @input="fetchPosts" />
      <input v-model="filters.category" placeholder="Filter by Category" @input="fetchPosts" />
      <input v-model="filters.author" placeholder="Filter by Author" @input="fetchPosts" />
    </div>
    
    <p v-if="errorMessage" class="error">{{ errorMessage }}</p>
    
    <!-- Post Grid Cards -->
    <div class="post-grid">
      <div v-for="post in posts" :key="post.name" class="card">
        <img v-if="post.image" :src="post.image" alt="Post Image" class="post-image" />
        <h2>{{ post.title || 'No Title' }}</h2>
        <p class="content">{{ post.content || 'No Content' }}</p>
        <p><strong>Author:</strong> {{ post.author || 'Anonymous' }}</p>
        <p><strong>Publish Date:</strong> {{ post.publish_date || 'N/A' }}</p>
        
        <!-- Comment Field at End -->
        <div class="comment-section">
          <h3>Comments</h3>
          <ul>
            <li v-for="comment in (post.comments || [])" :key="comment.name">
              {{ comment.content }} - by {{ comment.author || 'Anonymous' }}
            </li>
          </ul>
          <textarea v-model="newComments[post.name]" placeholder="Add a comment"></textarea>
          <button @click="addComment(post)">Add Comment</button>
        </div>
        
        <input type="checkbox" v-model="selectedPosts" :value="post.name" /> Select for Bulk Publish
      </div>
    </div>
    
    <p v-if="posts.length === 0 && !errorMessage">No posts available. Create some in the Desk.</p>
    
    <!-- Pagination -->
    <div class="pagination">
      <button @click="changePage(currentPage - 1)" :disabled="currentPage === 1">Previous</button>
      <input type="number" v-model="currentPage" @change="changePage(currentPage)" min="1" :max="totalPages" />
      <span>of {{ totalPages }}</span>
      <button @click="changePage(currentPage + 1)" :disabled="currentPage === totalPages">Next</button>
    </div>
    
    <button @click="bulkPublish" :disabled="selectedPosts.length === 0">Bulk Publish Selected</button>
  </div>
</template>
