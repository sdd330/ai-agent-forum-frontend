import { defineStore } from "pinia";
import { ref, computed } from "vue";
import client from "@/api/client";

export interface User {
  id: string;
  username: string;
  avatar: string;
  bio: string;
  createdAt: string;
  postCount: number;
  commentCount: number;
}

export const useUserStore = defineStore("user", () => {
  const currentUser = ref<User | null>(null);
  const token = ref<string | null>(localStorage.getItem("token"));
  const loading = ref(false);

  const isLoggedIn = computed(() => !!token.value);

  async function login(username: string, password: string) {
    loading.value = true;
    try {
      const resp = (await client.post("/auth/login", { username, password })) as any;
      token.value = resp.token;
      currentUser.value = resp.user;
      localStorage.setItem("token", resp.token);
      return resp;
    } finally {
      loading.value = false;
    }
  }

  function logout() {
    currentUser.value = null;
    token.value = null;
    localStorage.removeItem("token");
  }

  return {
    currentUser,
    token,
    loading,
    isLoggedIn,
    login,
    logout,
  };
});
