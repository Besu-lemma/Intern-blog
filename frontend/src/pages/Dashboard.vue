<template>
  <h1 class="text-2xl font-bold mb-4">Dashboard Overview</h1>

  <div class="flex gap-2 mb-8">
    <NumberChart :config="summary.totalPosts" v-if="summary.totalPosts" />  <!--i took from crm dashboard it-->
    <NumberChart :config="summary.totalComments" v-if="summary.totalComments" />
    <NumberChart :config="summary.totalCategories" v-if="summary.totalCategories" />
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";

import { call } from "frappe-ui";


const summary = ref({
  totalPosts: null,  //my dashboard will show total posts total comments and total categories then the data will be fetched from backend using api 
  totalComments: null,
  totalCategories: null,
});

onMounted(async () => {
  const res = await call("intern_blog.intern_blog.api.get_summary");// i use the frappe resource call method to call the api instead of axios as you give me a command to use frappe-ui

  summary.value.totalPosts = {
    title: "Total Posts",
    value: res.posts.total,
    delta: 0,  //i did not implement month on month change yet so keeping it 0 for now i will implement this kind in real world project-- delta = ((current - previous) / previous) * 100

    deltaSuffix: "% MoM",
    negativeIsBetter: false,
  };

  summary.value.totalComments = {
    title: "Total Comments",
    value: res.comments.total,
    delta: 0,
    deltaSuffix: "% MoM",
    negativeIsBetter: true,
  };

  summary.value.totalCategories = {
    title: "Categories",
    value: res.categories.total,
    delta: 0,
    deltaSuffix: "% MoM",
    negativeIsBetter: false,
  };
});

</script>
