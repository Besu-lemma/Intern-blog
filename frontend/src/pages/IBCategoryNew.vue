<script>
import { ref } from "vue";
import { call, createResource } from "frappe-ui";
import Layout from "../components/Layout.vue";


const state = reactive({
  theme: 'gray',
  size: 'sm',
  label: 'Save Category',
  loading: false,
  loadingText: null,
  disabled: false,
  link: null,
  tooltip: 'Click to save category',
})
const variants = ['solid', 'subtle', 'outline', 'ghost']
const themes = ['gray', 'blue', 'green', 'red']
const sizes = ['sm', 'md', 'lg', 'xl', '2xl']
export default {
  components: { Layout, Card, Button, Input, Form },

  setup(_, { router }) {
    const category_name = ref("");

    const createCategory = async () => {
      if (!category_name.value) {
        frappe.msgprint("Category name is required.");
        return;
      }

      await call("frappe.client.insert", {
        doc: {
          doctype: "IB Category",
          category_name: category_name.value,
        },
      });

      frappe.msgprint("Category created sccesfully!");
      router.push("/categories");
    };

    return {
      category_name,
      createCategory,
    };
  },
};
</script>


<template>
  <Layout>
    <div class="p-6 max-w-xl mx-auto">
      <h1 class="text-2xl font-semibold mb-4">Create New Category</h1>

      <Card class="p-4">
        <Form class="flex flex-col gap-4">
          <Input
            label="Category Name"
            v-model="category_name"
            placeholder="Enter category name"
            required
          />

          <Button variant="variant" v-bind="state">
            {{ state.label }}
          </Button>
        </Form>
      </Card>
    </div>
  </Layout>
</template>

