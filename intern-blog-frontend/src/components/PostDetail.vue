<script setup>
import { ref } from 'vue'
import axios from 'axios'
import { defineProps, defineEmits } from 'vue'

const props = defineProps(['post'])
const emit = defineEmits(['close'])
const newComment = ref('')

async function addComment() {
  await axios.post(`/api/resource/IB Comment`, {
    doctype: 'IB Comment',
    parent: props.post.name,
    parentfield: 'comments',
    parenttype: 'IB Post',//----i changed this one for test
    content: newComment.value,
    author: 'Current User' 
  })
  newComment.value = ''
  const res = await axios.get(`/api/resource/IB Post/${props.post.name}`)
  props.post = res.data.data  
}
</script>

<template>
  <div>
    <h2>{{ post.title }}</h2>
    <p>{{ post.content }}</p>
    <h3>Comments</h3>
    <ul>
      <li v-for="comment in post.comments" :key="comment.name">{{ comment.content }} by {{ comment.author }}</li>
    </ul>
    <textarea v-model="newComment"></textarea>
    <button @click="addComment">Add Comment</button>
    <button @click="emit('close')">Close</button>
  </div>
</template>