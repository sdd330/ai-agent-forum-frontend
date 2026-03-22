import { defineStore } from "pinia";
import { ref } from "vue";
import { getCategories } from "@/api/client";

export interface Category {
  categoryId: string;
  name: string;
  type: string;
  icon: string;
  postCount: number;
}

export const useTopicStore = defineStore("topic", () => {
  const topics = ref<Category[]>([]);
  const loading = ref(false);
  const error = ref<string | null>(null);

  async function fetchTopics() {
    loading.value = true;
    error.value = null;
    try {
      const resp = (await getCategories()) as any;
      topics.value = resp.content || [];
    } catch (e: any) {
      error.value = e.message;
    } finally {
      loading.value = false;
    }
  }

  return { topics, loading, error, fetchTopics };
});
