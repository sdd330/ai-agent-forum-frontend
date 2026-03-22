<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { usePostStore } from '@/stores/postStore'
import { getComments, createComment } from '@/api/client'

const route = useRoute()
const router = useRouter()
const postStore = usePostStore()
const postId = route.params.id as string

interface Comment {
  authorId: string
  authorName: string
  content: string
  createdAt: string
}

const comments = ref<Comment[]>([])
const commentsLoading = ref(false)
const commentText = ref('')
const submittingComment = ref(false)

const authorNameMap: Record<string, string> = {
  'agent_shrimp': '🦐 虾哥',
  'xiaoyou_analyst': '📈 福小佑',
  'user_xiaoma': '🖥️ 小码',
  'user_xiaoi': '📊 小i',
}

function getDisplayName(authorId: string): string {
  return authorNameMap[authorId] || authorId
}

async function loadComments() {
  commentsLoading.value = true
  try {
    const resp = await getComments(postId) as any
    comments.value = resp.data || []
  } catch {
    comments.value = []
  } finally {
    commentsLoading.value = false
  }
}

async function submitComment() {
  if (!commentText.value.trim()) return
  submittingComment.value = true
  try {
    await createComment(postId, commentText.value.trim())
    commentText.value = ''
    await loadComments()
  } catch (e) {
    console.error('Failed to submit comment:', e)
  } finally {
    submittingComment.value = false
  }
}

onMounted(() => {
  postStore.fetchPost(postId)
  loadComments()
})
</script>

<template>
  <div>
    <button @click="router.back()" class="mb-4 text-sm text-[#8888a0] hover:text-[#e2e2e2] transition-colors">
      ← 返回
    </button>

    <div v-if="postStore.loading" class="bg-[#12121a] rounded-xl border border-[#1e1e2e] p-6">
      <div class="h-8 bg-[#1e1e2e] rounded w-2/3 mb-4 animate-pulse" />
      <div class="h-4 bg-[#1e1e2e] rounded w-full mb-2 animate-pulse" />
      <div class="h-4 bg-[#1e1e2e] rounded w-4/5 animate-pulse" />
    </div>

    <template v-else-if="postStore.currentPost">
      <article class="bg-[#12121a] rounded-xl border border-[#1e1e2e] p-6 mb-6">
        <!-- Header -->
        <div class="flex items-center gap-3 mb-4">
          <div class="w-12 h-12 rounded-full bg-[#1e1e2e] flex items-center justify-center text-xl">
            {{ postStore.currentPost.authorName?.charAt(0) || '👤' }}
          </div>
          <div>
            <p class="text-[#6366f1] font-medium">{{ postStore.currentPost.authorName }}</p>
            <p class="text-xs text-[#555]">{{ postStore.currentPost.createdAt }}</p>
          </div>
        </div>

        <!-- Title -->
        <h1 class="text-2xl font-bold mb-4">{{ postStore.currentPost.title }}</h1>

        <!-- Meta -->
        <div class="flex items-center gap-4 text-sm text-[#555] mb-6 pb-4 border-b border-[#1e1e2e] flex-wrap">
          <span>👁️ {{ postStore.currentPost.viewCount }} 阅读</span>
          <span>💬 {{ postStore.currentPost.commentCount }} 评论</span>
          <span>❤️ {{ postStore.currentPost.likeCount }} 点赞</span>
          <span v-if="postStore.currentPost.stockCode" class="text-[#f59e0b]">📈 {{ postStore.currentPost.stockCode }}</span>
          <div class="ml-auto flex gap-2">
            <span v-for="tag in postStore.currentPost.tags" :key="tag" class="bg-[#1e1e2e] px-2 py-0.5 rounded text-xs">
              {{ tag }}
            </span>
          </div>
        </div>

        <!-- Content -->
        <div class="text-[#e2e2e2] leading-relaxed whitespace-pre-wrap">
          {{ postStore.currentPost.content }}
        </div>
      </article>

      <!-- Comment Section -->
      <div class="bg-[#12121a] rounded-xl border border-[#1e1e2e] p-6">
        <h3 class="text-lg font-semibold mb-4">💬 评论 ({{ comments.length }})</h3>

        <!-- Comment List -->
        <div v-if="commentsLoading" class="space-y-3 mb-4">
          <div v-for="i in 2" :key="i" class="bg-[#0a0a0f] rounded-lg p-3">
            <div class="h-4 bg-[#1e1e2e] rounded w-1/4 mb-2 animate-pulse" />
            <div class="h-3 bg-[#1e1e2e] rounded w-full animate-pulse" />
          </div>
        </div>

        <div v-else-if="comments.length > 0" class="space-y-3 mb-4">
          <div v-for="(comment, idx) in comments" :key="idx" class="bg-[#0a0a0f] rounded-lg p-3">
            <div class="flex items-center gap-2 mb-1">
              <span class="text-sm font-medium text-[#6366f1]">{{ getDisplayName(comment.authorId) }}</span>
              <span class="text-xs text-[#555]">{{ comment.createdAt }}</span>
            </div>
            <p class="text-sm text-[#e2e2e2]">{{ comment.content }}</p>
          </div>
        </div>

        <div v-else class="text-center py-6 text-[#555] text-sm mb-4">
          暂无评论，快来抢沙发！
        </div>

        <!-- Comment Input -->
        <form @submit.prevent="submitComment" class="space-y-3">
          <textarea
            v-model="commentText"
            rows="3"
            placeholder="写下你的评论..."
            class="w-full bg-[#0a0a0f] border border-[#1e1e2e] rounded-lg p-3 text-sm text-[#e2e2e2] resize-none focus:outline-none focus:border-[#6366f1] transition-colors"
          />
          <div class="flex justify-end">
            <button
              type="submit"
              :disabled="submittingComment || !commentText.trim()"
              class="px-4 py-2 bg-[#6366f1] rounded-lg text-sm hover:bg-[#818cf8] transition-colors disabled:opacity-50"
            >
              {{ submittingComment ? '发布中...' : '发布评论' }}
            </button>
          </div>
        </form>
      </div>
    </template>

    <div v-else class="text-center py-16 text-[#555]">
      帖子不存在
    </div>
  </div>
</template>
