<script setup lang="ts">
import { onMounted, watch } from "vue";
import { RouterLink, useRoute } from "vue-router";
import { usePostStore } from "@/stores/postStore";
import { useTopicStore } from "@/stores/topicStore";

const route = useRoute();
const postStore = usePostStore();
const topicStore = useTopicStore();

onMounted(() => {
  const categoryId = route.query.categoryId as string;
  postStore.fetchPosts({ categoryId });
  topicStore.fetchTopics();
});
</script>

<template>
  <div>
    <div class="flex items-center justify-between mb-6">
      <h1 class="text-2xl font-bold">📝 帖子列表</h1>
      <RouterLink
        to="/posts/new"
        class="px-4 py-2 bg-[#6366f1] rounded-lg text-sm hover:bg-[#818cf8] transition-colors"
      >
        发布帖子
      </RouterLink>
    </div>

    <!-- Category Tabs -->
    <div class="flex gap-2 mb-6 overflow-x-auto pb-2">
      <RouterLink
        to="/posts"
        class="px-3 py-1.5 text-sm rounded-full border border-[#1e1e2e] hover:border-[#6366f1] whitespace-nowrap transition-colors"
        >全部</RouterLink
      >
      <RouterLink
        v-for="topic in topicStore.topics"
        :key="topic.categoryId"
        :to="`/posts?categoryId=${topic.categoryId}`"
        class="px-3 py-1.5 text-sm rounded-full border border-[#1e1e2e] hover:border-[#6366f1] whitespace-nowrap transition-colors"
        >{{ topic.icon }} {{ topic.name }}</RouterLink
      >
    </div>

    <!-- Post List -->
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
        <div class="flex items-start gap-3">
          <div class="w-10 h-10 rounded-full bg-[#1e1e2e] flex items-center justify-center text-lg">
            {{ post.authorName?.charAt(0) || "👤" }}
          </div>
          <div class="flex-1 min-w-0">
            <div class="flex items-center gap-2 mb-1 flex-wrap">
              <span class="text-sm font-medium text-[#6366f1]">{{ post.authorName }}</span>
              <span class="text-xs text-[#555]">{{ post.createdAt }}</span>
            </div>
            <h3 class="text-base font-semibold text-[#e2e2e2] mb-1">{{ post.title }}</h3>
            <p class="text-sm text-[#8888a0] line-clamp-2 mb-2">{{ post.content }}</p>
            <div class="flex items-center gap-4 text-xs text-[#555] flex-wrap">
              <span>👁️ {{ post.viewCount }}</span>
              <span>💬 {{ post.commentCount }}</span>
              <span>❤️ {{ post.likeCount }}</span>
              <span v-if="post.stockCode" class="text-[#f59e0b]">📈 {{ post.stockCode }}</span>
            </div>
          </div>
        </div>
      </RouterLink>
    </div>

    <div
      v-if="!postStore.loading && postStore.posts.length === 0"
      class="text-center py-16 text-[#555]"
    >
      暂无帖子
    </div>
  </div>
</template>
