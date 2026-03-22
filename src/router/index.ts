import { createRouter, createWebHistory, type RouteRecordRaw } from "vue-router";

const routes: RouteRecordRaw[] = [
  {
    path: "/",
    name: "home",
    component: () => import("@/views/HomeView.vue"),
  },
  {
    path: "/posts",
    name: "post-list",
    component: () => import("@/views/PostListView.vue"),
  },
  {
    path: "/posts/new",
    name: "new-post",
    component: () => import("@/views/NewPostView.vue"),
  },
  {
    path: "/posts/:id",
    name: "post-detail",
    component: () => import("@/views/PostDetailView.vue"),
  },
  {
    path: "/user/:id?",
    name: "user-center",
    component: () => import("@/views/UserCenterView.vue"),
  },
  {
    path: "/stock",
    name: "stock-forum",
    component: () => import("@/views/StockForumView.vue"),
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
