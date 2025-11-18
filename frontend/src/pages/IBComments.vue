<template>
  <Layout>
    <div class="p-6">
      <h1 class="text-2xl font-semibold mb-4">IB Comments</h1>

      <Card>
        <Table :columns="columns" :rows="comments.data" row-key="name" />  <!-- I use simple table however i can use a listview from frappeUI it is just to simplilfy and to avoid using state -->

        <div class="mt-4 flex justify-end">
          <Button variant="variant"  v-bind="state" @click="comments.reload()">{{ state.label }}</Button>
        </div>
      </Card>
    </div>
  </Layout>
</template>

<script>
import { createListResource, call } from "frappe-ui";
import Layout from "../components/Layout.vue";
const state = reactive({
  theme: 'gray',
  size: 'sm',
  label: 'Refresh',
  loading: false,
  loadingText: null,
  disabled: false,
  link: null,
  tooltip: 'Click to refresh comments',
})
const variants = ['solid', 'subtle', 'outline', 'ghost']
const themes = ['gray', 'blue', 'green', 'red']
const sizes = ['sm', 'md', 'lg', 'xl', '2xl']
export default {
  components: { Layout, Table, Card, Button },

  setup() {
    const comments = createListResource({
      doctype: "IB Comment",
      fields: ["name", "comment_text", "author", "creation", "parent"],
      orderBy: "creation desc",
      auto: true,
      pageLength: 20,
    });

    const columns = [
      { label: "Comment", field: "comment" },
      { label: "Author", field: "commenter" },
      { label: "Post", field: "parent" },
      // { label: "for post", field: "post_title" },  
    ];

    return {
      comments,
      columns,
    };
  },
};
</script>
