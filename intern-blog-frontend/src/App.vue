<script setup>
</script>

<template>
  <div id="app">
    <nav>
      <router-link to="/">Posts</router-link> |
      <router-link to="/summary">Summary</router-link>
    </nav>
    <router-view />
  </div>
</template>