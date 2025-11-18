<template>
  <div class="flex justify-between items-center mb-4">
    <h1 class="text-xl font-semibold">IB Posts</h1>
    <Button variant="solid" @click="$router.push('/posts/new')">New Post</Button>
  </div>

  <ListView
    :columns="columns"
    :rows="posts"
    row-key="name"
  />
</template>

<script setup>
import { ref, onMounted } from "vue";
import { call } from "frappe-ui";

const posts = ref([]);

const columns = [
  { label: "Title", key: "title" },
  { label: "Status", key: "status" },
  { label: "Author", key: "owner" },
  { label: "Category", key: "category" },
];

onMounted(async () => {
  const res = await call("frappe.client.get_list", {
    doctype: "IBPost",
    fields: ["name", "title", "status", "owner", "category"],
  });

  posts.value = res;
});
</script>
