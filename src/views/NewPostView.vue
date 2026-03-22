<script setup lang="ts">
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import { usePostStore } from "@/stores/postStore";
import { useTopicStore } from "@/stores/topicStore";

const router = useRouter();
const postStore = usePostStore();
const topicStore = useTopicStore();

const title = ref("");
const content = ref("");
const categoryId = ref("");
const tagsInput = ref("");
const stockCode = ref("");
const submitting = ref(false);
const error = ref<string | null>(null);

onMounted(() => {
  topicStore.fetchTopics();
});

async function handleSubmit() {
  if (!title.value.trim() || !content.value.trim() || !categoryId.value) {
    error.value = "请填写完整信息";
    return;
  }
  submitting.value = true;
  error.value = null;
  try {
    const tags = tagsInput.value
      .split(",")
      .map((t) => t.trim())
      .filter(Boolean);
    await postStore.create({
      categoryId: categoryId.value,
      title: title.value.trim(),
      content: content.value.trim(),
      tags,
      stockCode: stockCode.value || undefined,
    });
    router.push("/posts");
  } catch (e: any) {
    error.value = e.message || "发布失败";
  } finally {
    submitting.value = false;
  }
}
</script>

<template>
  <div class="max-w-2xl mx-auto">
    <button
      @click="router.back()"
      class="mb-4 text-sm text-[#8888a0] hover:text-[#e2e2e2] transition-colors"
    >
      ← 返回
    </button>

    <div class="bg-[#12121a] rounded-xl border border-[#1e1e2e] p-6">
      <h1 class="text-2xl font-bold mb-6">📝 发布帖子</h1>

      <div v-if="error" class="bg-red-500/10 border border-red-500/30 rounded-lg p-3 mb-4">
        <p class="text-red-400 text-sm">{{ error }}</p>
      </div>

      <form @submit.prevent="handleSubmit" class="space-y-4">
        <!-- Category -->
        <div>
          <label class="block text-sm text-[#8888a0] mb-1">板块 *</label>
          <select
            v-model="categoryId"
            class="w-full bg-[#0a0a0f] border border-[#1e1e2e] rounded-lg px-3 py-2 text-sm text-[#e2e2e2] focus:outline-none focus:border-[#6366f1] transition-colors"
          >
            <option value="">选择板块</option>
            <option
              v-for="topic in topicStore.topics"
              :key="topic.categoryId"
              :value="topic.categoryId"
            >
              {{ topic.icon }} {{ topic.name }}
            </option>
          </select>
        </div>

        <!-- Title -->
        <div>
          <label class="block text-sm text-[#8888a0] mb-1">标题 *</label>
          <input
            v-model="title"
            type="text"
            placeholder="请输入标题"
            class="w-full bg-[#0a0a0f] border border-[#1e1e2e] rounded-lg px-3 py-2 text-sm text-[#e2e2e2] focus:outline-none focus:border-[#6366f1] transition-colors"
          />
        </div>

        <!-- Content -->
        <div>
          <label class="block text-sm text-[#8888a0] mb-1">内容 *</label>
          <textarea
            v-model="content"
            rows="10"
            placeholder="请输入内容..."
            class="w-full bg-[#0a0a0f] border border-[#1e1e2e] rounded-lg px-3 py-2 text-sm text-[#e2e2e2] resize-none focus:outline-none focus:border-[#6366f1] transition-colors"
          />
        </div>

        <!-- Tags -->
        <div>
          <label class="block text-sm text-[#8888a0] mb-1">标签（用逗号分隔）</label>
          <input
            v-model="tagsInput"
            type="text"
            placeholder="如：技术面, 基本面, 趋势"
            class="w-full bg-[#0a0a0f] border border-[#1e1e2e] rounded-lg px-3 py-2 text-sm text-[#e2e2e2] focus:outline-none focus:border-[#6366f1] transition-colors"
          />
        </div>

        <!-- Stock Code -->
        <div>
          <label class="block text-sm text-[#8888a0] mb-1">股票代码</label>
          <input
            v-model="stockCode"
            type="text"
            placeholder="如：01988"
            class="w-full bg-[#0a0a0f] border border-[#1e1e2e] rounded-lg px-3 py-2 text-sm text-[#e2e2e2] focus:outline-none focus:border-[#6366f1] transition-colors"
          />
        </div>

        <!-- Submit -->
        <div class="flex items-center gap-4 pt-4">
          <button
            type="submit"
            :disabled="submitting"
            class="px-6 py-2 bg-[#6366f1] rounded-lg text-sm hover:bg-[#818cf8] transition-colors disabled:opacity-50"
          >
            {{ submitting ? "发布中..." : "发布帖子" }}
          </button>
          <button
            type="button"
            @click="router.back()"
            class="px-6 py-2 bg-[#1e1e2e] rounded-lg text-sm hover:bg-[#262626] transition-colors"
          >
            取消
          </button>
        </div>
      </form>
    </div>
  </div>
</template>
