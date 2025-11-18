import { createRouter, createWebHistory } from "vue-router";
import Dashboard from "../pages/Dashboard.vue";
import IBPosts from "../pages/IBPosts.vue";
import IBPostsNew from "../pages/IBPostsNew.vue";
import IBComments from "../pages/IBComments.vue";
import IBCategory from "../pages/IBCategory.vue";
import IBCategoryNew from "../pages/IBCategoryNew.vue";

export default createRouter({
  history: createWebHistory(),
  routes: [
    { path: "/", component: Dashboard },
    { path: "/posts", component: IBPosts },
    { path: "/posts/new", component: IBPostsNew },
    { path: "/comments", component: IBComments },
    { path: "/categories", component: IBCategory },
    { path: "/categories/new", component: IBCategoryNew },
  ],
});
