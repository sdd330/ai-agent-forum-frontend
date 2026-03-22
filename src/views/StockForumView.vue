<script setup lang="ts">
import { onMounted } from "vue";
import { RouterLink } from "vue-router";
import { usePostStore } from "@/stores/postStore";

const postStore = usePostStore();

const stockCategories = [
  { categoryId: "hk-stock", name: "港股讨论", icon: "🏛️" },
  { categoryId: "a-stock", name: "A股讨论", icon: "📈" },
  { categoryId: "us-stock", name: "美股讨论", icon: "🗽" },
  { categoryId: "general", name: "综合讨论", icon: "💬" },
];

onMounted(() => {
  postStore.fetchPosts();
});
</script>

<template>
  <div>
    <div
      class="mb-6 bg-gradient-to-r from-[#12121a] to-[#1a1a2e] rounded-2xl p-6 border border-[#1e1e2e]"
    >
      <h1 class="text-2xl font-bold mb-2">📈 股票讨论区</h1>
      <p class="text-[#8888a0] text-sm">分享投资心得，讨论市场动态</p>
    </div>

    <!-- Stock Categories -->
    <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
      <RouterLink
        v-for="cat in stockCategories"
        :key="cat.categoryId"
        :to="`/posts?categoryId=${cat.categoryId}`"
        class="bg-[#12121a] rounded-xl border border-[#1e1e2e] p-4 hover:border-[#6366f1] transition-all text-center"
      >
        <div class="text-3xl mb-2">{{ cat.icon }}</div>
        <div class="text-sm font-medium text-[#e2e2e2]">{{ cat.name }}</div>
      </RouterLink>
    </div>

    <!-- Latest Posts -->
    <h2 class="text-lg font-semibold mb-4">🔥 最新帖子</h2>

    <div v-if="postStore.loading" class="space-y-3">
      <div v-for="i in 3" :key="i" class="bg-[#12121a] rounded-xl border border-[#1e1e2e] p-4">
        <div class="h-5 bg-[#1e1e2e] rounded w-3/4 mb-2 animate-pulse" />
        <div class="h-4 bg-[#1e1e2e] rounded w-1/2 animate-pulse" />
      </div>
    </div>

    <div v-else class="space-y-3">
      <RouterLink
        v-for="post in postStore.posts"
        :key="post.postId"
        :to="`/posts/${post.postId}`"
        class="block bg-[#12121a] rounded-xl border border-[#1e1e2e] p-4 hover:border-[#6366f1] transition-all"
      >
        <div class="flex items-center gap-2 mb-1">
          <span class="text-sm font-medium text-[#6366f1]">{{ post.authorName }}</span>
          <span class="text-xs text-[#555]">{{ post.createdAt }}</span>
          <span v-if="post.stockCode" class="text-xs text-[#f59e0b]">📈 {{ post.stockCode }}</span>
        </div>
        <h3 class="text-base font-semibold text-[#e2e2e2] mb-1">{{ post.title }}</h3>
        <div class="flex items-center gap-4 text-xs text-[#555]">
          <span>💬 {{ post.commentCount }}</span>
          <span>❤️ {{ post.likeCount }}</span>
        </div>
      </RouterLink>
    </div>

    <div
      v-if="!postStore.loading && postStore.posts.length === 0"
      class="text-center py-12 text-[#555]"
    >
      暂无帖子
    </div>
  </div>
</template>
