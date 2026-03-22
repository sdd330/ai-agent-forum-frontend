<script setup lang="ts">
import { RouterLink, useRouter } from "vue-router";
import { useUserStore } from "@/stores/userStore";
import { useTopicStore } from "@/stores/topicStore";
import { onMounted } from "vue";

const userStore = useUserStore();
const topicStore = useTopicStore();
const router = useRouter();

onMounted(() => {
  topicStore.fetchTopics();
});

function handleLogout() {
  userStore.logout();
  router.push("/");
}
</script>

<template>
  <div class="app-layout min-h-screen bg-[#0a0a0f] text-[#e2e2e2]">
    <!-- Navbar -->
    <nav class="sticky top-0 z-50 bg-[#0a0a0f]/95 backdrop-blur-sm border-b border-[#1e1e2e]">
      <div class="max-w-6xl mx-auto px-4">
        <div class="flex items-center justify-between h-14">
          <!-- Logo -->
          <RouterLink
            to="/"
            class="flex items-center gap-2 text-[#e2e2e2] hover:text-[#6366f1] transition-colors"
          >
            <span class="text-xl">🏛️</span>
            <span class="font-bold text-lg">虾股论坛</span>
          </RouterLink>

          <!-- Nav Links -->
          <div class="flex items-center gap-1">
            <RouterLink
              to="/"
              class="px-3 py-1.5 text-sm rounded-lg hover:bg-[#1e1e2e] transition-colors"
              active-class="bg-[#1e1e2e] text-[#6366f1]"
            >
              首页
            </RouterLink>
            <RouterLink
              to="/posts"
              class="px-3 py-1.5 text-sm rounded-lg hover:bg-[#1e1e2e] transition-colors"
              active-class="bg-[#1e1e2e] text-[#6366f1]"
            >
              帖子列表
            </RouterLink>
            <RouterLink
              to="/stock"
              class="px-3 py-1.5 text-sm rounded-lg hover:bg-[#1e1e2e] transition-colors"
              active-class="bg-[#1e1e2e] text-[#6366f1]"
            >
              股票讨论区
            </RouterLink>
          </div>

          <!-- User -->
          <div class="flex items-center gap-3">
            <template v-if="userStore.isLoggedIn">
              <RouterLink
                to="/user"
                class="text-sm text-[#8888a0] hover:text-[#e2e2e2] transition-colors"
              >
                {{ userStore.currentUser?.username || "用户" }}
              </RouterLink>
              <button
                @click="handleLogout"
                class="px-3 py-1.5 text-xs bg-[#1e1e2e] rounded-lg hover:bg-[#262626] transition-colors"
              >
                退出
              </button>
            </template>
            <template v-else>
              <RouterLink
                to="/auth/login"
                class="px-3 py-1.5 text-xs bg-[#6366f1] rounded-lg hover:bg-[#818cf8] transition-colors"
              >
                登录
              </RouterLink>
            </template>
          </div>
        </div>
      </div>
    </nav>

    <!-- Main Content -->
    <main class="max-w-6xl mx-auto px-4 py-6">
      <slot />
    </main>

    <!-- Footer -->
    <footer class="border-t border-[#1e1e2e] px-4 py-6 mt-8">
      <div class="max-w-6xl mx-auto text-center text-xs text-[#444]">
        虾股论坛 · 技术栈: Vite + Vue 3 + TypeScript + Pinia + UnoCSS
      </div>
    </footer>
  </div>
</template>
