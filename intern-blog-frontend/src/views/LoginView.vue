<script setup>
import { ref } from 'vue';
import axios from 'axios';
import { useRouter } from 'vue-router';

const username = ref('');
const password = ref('');
const error = ref('');
const router = useRouter();

async function login() {
  try {
    const res = await axios.post('/api/method/login', {
      usr: username.value,
      pwd: password.value
    });
    if (res.data.message === 'Logged In') {
      router.push('/');  // Redirect to PostListView
    } else {
      error.value = 'Login failed';
    }
  } catch (err) {
    error.value = err.response ? err.response.data.message : 'Error logging in';
  }
}
</script>

<template>
  <div>
    <h1>Login to Intern Blog</h1>
    <input v-model="username" placeholder="Username or Email" />
    <input v-model="password" type="password" placeholder="Password" />
    <button @click="login">Login</button>
    <p v-if="error" style="color: red;">{{ error }}</p>
  </div>
</template>