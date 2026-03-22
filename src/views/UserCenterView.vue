<script setup lang="ts">
import { ref, onMounted } from "vue";
import { useRoute } from "vue-router";

const route = useRoute();
const userId = route.params.id as string;
const loading = ref(true);

const user = ref({
  id: userId || "demo",
  username: "demo_user",
  avatar: "https://api.dicebear.com/7.x/initials/svg?seed=demo",
  bio: "这是用户的个人简介",
  createdAt: "2024-01-01",
  postCount: 42,
  commentCount: 128,
});

onMounted(() => {
  setTimeout(() => {
    loading.value = false;
  }, 500);
});
</script>

<template>
  <div class="user-center-view">
    <div v-if="loading" class="bg-[#12121a] rounded-xl border border-[#1e1e2e] p-8 text-center">
      <div class="w-20 h-20 rounded-full bg-[#1e1e2e] mx-auto mb-4 animate-pulse" />
      <div class="h-6 bg-[#1e1e2e] rounded w-32 mx-auto mb-2 animate-pulse" />
      <div class="h-4 bg-[#1e1e2e] rounded w-48 mx-auto animate-pulse" />
    </div>

    <template v-else>
      <!-- Profile Card -->
      <div class="bg-[#12121a] rounded-xl border border-[#1e1e2e] p-6 mb-6">
        <div class="flex items-start gap-4">
          <img
            :src="user.avatar"
            :alt="user.username"
            class="w-20 h-20 rounded-full bg-[#1e1e2e]"
          />
          <div class="flex-1">
            <h1 class="text-2xl font-bold mb-1">{{ user.username }}</h1>
            <p class="text-sm text-[#8888a0] mb-3">{{ user.bio }}</p>
            <div class="flex items-center gap-6 text-sm text-[#555]">
              <span>发帖 {{ user.postCount }}</span>
              <span>评论 {{ user.commentCount }}</span>
              <span>加入于 {{ user.createdAt }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Tabs -->
      <div class="border-b border-[#1e1e2e] mb-6">
        <div class="flex gap-6">
          <button class="pb-2 border-b-2 border-[#6366f1] text-[#6366f1] text-sm font-medium">
            我的帖子
          </button>
          <button
            class="pb-2 border-b-2 border-transparent text-[#555] hover:text-[#e2e2e2] text-sm"
          >
            我的评论
          </button>
          <button
            class="pb-2 border-b-2 border-transparent text-[#555] hover:text-[#e2e2e2] text-sm"
          >
            收藏
          </button>
        </div>
      </div>

      <!-- Placeholder -->
      <div class="text-center py-12 text-[#555]">帖子列表占位（对接后端后显示真实数据）</div>
    </template>
  </div>
</template>
