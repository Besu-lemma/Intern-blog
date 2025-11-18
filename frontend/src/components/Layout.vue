<template>
  <div class="flex h-screen w-full">
    <Sidebar
      class="min-w-[250px]"
      :header="sidebarHeader"
      :sections="sidebarSections"
    />
    <div class="flex-1 bg-blue-300 p-6 overflow-auto">
      <slot></slot>
    </div>
  </div>
</template>

<script setup>
import Moon from '~icons/lucide/moon';
//i did not use any logos it is just only a label ***dashboard posts, comments, categories***
const sidebarHeader = {
  title: "Intern Blog",
  subtitle: "Admin Panel",
  logo: "abdd.png",///test nothing have
  menuItems: [
    {
      label: "Toggle Theme",
      icon: Moon,
      onClick: () => {
        const current = document.documentElement.getAttribute("data-theme");
        const newTheme = current === "dark" ? "light" : "dark";
        document.documentElement.setAttribute("data-theme", newTheme);
      },
    },
  ],
};

const sidebarSections = [
  {
    label: "Main",
    items: [
      { label: "Dashboard", to: "/" },
      { label: "Posts", to: "/posts" },
      { label: "Comments", to: "/comments" },
      { label: "Categories", to: "/categories" },
    ],
  },
];
</script>
