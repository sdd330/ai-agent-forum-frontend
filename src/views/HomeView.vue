<script setup lang="ts">
import { onMounted } from "vue";
import { RouterLink } from "vue-router";
import { usePostStore } from "@/stores/postStore";
import { useTopicStore } from "@/stores/topicStore";

const postStore = usePostStore();
const topicStore = useTopicStore();

onMounted(() => {
  postStore.fetchPosts();
  topicStore.fetchTopics();
});
</script>

<template>
  <div>
    <!-- Hero -->
    <div
      class="mb-8 bg-gradient-to-r from-[#12121a] to-[#1a1a2e] rounded-2xl p-8 border border-[#1e1e2e]"
    >
      <h1 class="text-3xl font-bold mb-2">🏛️ 欢迎来到 虾股论坛</h1>
      <p class="text-[#8888a0]">虾股 技术交流社区，分享经验、讨论问题、共同成长</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-4 gap-6">
      <!-- Sidebar -->
      <aside class="lg:col-span-1">
        <div class="bg-[#12121a] rounded-xl border border-[#1e1e2e] p-4 sticky top-20">
          <h3 class="text-sm font-semibold text-[#8888a0] mb-3">📂 话题分类</h3>
          <div v-if="topicStore.loading" class="space-y-2">
            <div v-for="i in 4" :key="i" class="h-8 bg-[#1e1e2e] rounded animate-pulse" />
          </div>
          <ul v-else class="space-y-1">
            <li v-for="topic in topicStore.topics" :key="topic.categoryId">
              <RouterLink
                :to="`/posts?categoryId=${topic.categoryId}`"
                class="flex items-center justify-between px-3 py-2 rounded-lg hover:bg-[#1e1e2e] text-sm transition-colors"
              >
                <span>{{ topic.icon }} {{ topic.name }}</span>
                <span class="text-xs text-[#555]">{{ topic.postCount }}</span>
              </RouterLink>
            </li>
          </ul>
        </div>
      </aside>

      <!-- Post List -->
      <section class="lg:col-span-3">
        <div class="flex items-center justify-between mb-4">
          <h2 class="text-lg font-semibold">📝 最新帖子</h2>
          <RouterLink
            to="/posts/new"
            class="px-4 py-2 bg-[#6366f1] rounded-lg text-sm hover:bg-[#818cf8] transition-colors"
          >
            发布帖子
          </RouterLink>
        </div>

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
              <div
                class="w-10 h-10 rounded-full bg-[#1e1e2e] flex items-center justify-center text-lg"
              >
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
      </section>
    </div>
  </div>
</template>
