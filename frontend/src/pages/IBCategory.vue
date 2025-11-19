<template>
  <Layout>
    <div class="p-6">
      <!-- Header with Create Button -->
      <div class="flex justify-between items-center mb-4">
        <h1 class="text-2xl font-semibold">IB Categories</h1>
        <Button
          v-bind="buttons[0]"
          @click="$router.push('/categories/new')"
        >
          {{ buttons[0].label }}
        </Button>
      </div>

      <Card>
        <Table :columns="columns" :rows="categories.data" row-key="name" />

        <!-- Footer with Refresh Button -->
        <div class="mt-4 flex justify-end">
          <Button v-bind="buttons[1]" @click="categories.reload()">
            {{ buttons[1].label }}
          </Button>
        </div>
      </Card>
    </div>
  </Layout>
</template>

<script setup>
import { reactive } from "vue";
import { createListResource } from "frappe-ui";
import Layout from "../components/Layout.vue";

const categories = createListResource({
  doctype: "IB Category",
  fields: ["category_name", "description"],
  orderBy: "category_name asc",
  auto: true,
});

const columns = [
  { label: "Category Name", field: "category_name" },
  { label: "Description", field: "description" },
];

//AI generated button states this is was difficult use two buttons with different states and labels
const buttons = reactive([
  {
    label: "+ Create Category",
    variant: "solid",
    theme: "blue",
    size: "sm",
    disabled: false,
  },
  {
    label: "Refresh",
    variant: "outline",
    theme: "gray",
    size: "sm",
    disabled: false,
  },
]);
</script>
