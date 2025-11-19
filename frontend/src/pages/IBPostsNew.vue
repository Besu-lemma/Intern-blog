<template>
  <h1 class="text-xl font-semibold mb-4">Create New Post</h1>

  <div class="space-y-4 max-w-lg">

<!-- I HAVE USE FRAPEUI COMPONENTS INSTEAD OF BUILDING FROM SCRATCH IT SAVES MY TIME AND ALSO IT'S -FLEXIBLE AND EASY -->

    <FormControl
      label="Title"
      v-model="form.title"
      placeholder="Post title"
      required
    />

    
    <FormControl
      type="textarea"
      label="Content"
      v-model="form.content"
      placeholder="Write something..."
      required
    />

    
    <FormControl
      type="select"
      label="Status"
      v-model="form.status"
      :options="statusOptions"
      @change="onStatusChange"
    />

    <FormControl
      type="datetime"
      label="Publish Date"
      v-model="form.publish_date"
      :disabled="isPublished"  
   
    />

   
    <FormControl
      label="Tags"
      v-model="form.tags"
      placeholder="tags"
    />

      <FormControl
      type="select"
      label="Author"
      v-model="form.author"
      required
    />

    <FormControl
      type="select"
      label="Category"
      v-model="form.category"
      :options="categoryOptions"
    />

    
    <Button variant="solid" @click="submitPost">Save Post</Button>
  </div>

  <Dialog v-model="showDialog">   <!--POP UP WIZARD/DIALOG-->
    <template #body-title>Post Created</template>
    <template #body-content>
      Post saved successfully!
    </template>
    <template #actions="{ close }">
     <Button variant="variant" v-bind="state">
            {{ state.label }}
          </Button>
    </template>
  </Dialog>
</template>

<script setup>
import { ref, onMounted, computed } from "vue";
import { call } from "frappe-ui";
const state = reactive({
  theme: 'gray',
  size: 'sm',
  label: 'Ok',
  loading: false,
  loadingText: null,
  disabled: false,
  link: null,
  tooltip: 'Click to close dialog',
})
const variants = ['solid', 'subtle', 'outline', 'ghost']
const themes = ['gray', 'blue', 'green', 'red']
const sizes = ['sm', 'md', 'lg', 'xl', '2xl']


const form = ref({
  title: "",
  content: "",
  status: "Draft",
  publish_date: "",
  tags: "",
  author: "",
  category: "",
});

const showDialog = ref(false);

const statusOptions = [
  { label: "Draft", value: "Draft" },
  { label: "Published", value: "Published" },
];

const authorOptions = ref([]);
const categoryOptions = ref([]);

// Computed property to check if status is Published
const isPublished = computed(() => form.value.status === "Published");

// Auto-fill publish_date when status is Published  - it is just to test it is not required in documentation i added just to learn
function onStatusChange() {
  if (form.value.status === "Published" && !form.value.publish_date) {
    form.value.publish_date = new Date().toISOString().slice(0, 19);
  }
}


onMounted(async () => {
  const users = await call("frappe.client.get_list", {    //authors and categories fetching 
    doctype: "User",
    fields: ["name"],
    filters: { enabled: 1 },
  });
  authorOptions.value = users.map(u => ({ label: u.full_name, value: u.name }));

  const categories = await call("intern_blog.intern.blog.custom.ib_category.get_categories"); // this  custom method intern_blog/intern_blog/custom/ib_category.py i added new , check it and give me feedback
  categoryOptions.value = categories.map(c => ({ label: c.title, value: c.name }));
});


async function submitPost() {
  const doc = {
    doctype: "IB Post",
    ...form.value,
  };

  await call("frappe.client.insert", { doc });
  showDialog.value = true;
}
</script>
