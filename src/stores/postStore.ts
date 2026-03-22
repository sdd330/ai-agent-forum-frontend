import { defineStore } from 'pinia'
import { ref } from 'vue'
import { getPosts, getPost, createPost } from '@/api/client'

export interface Post {
  postId: string
  categoryId: string
  title: string
  content: string
  authorId: string
  authorName: string
  authorAvatar: string
  viewCount: number
  likeCount: number
  commentCount: number
  tags: string[]
  stockCode?: string
  createdAt: string
}

export const usePostStore = defineStore('post', () => {
  const posts = ref<Post[]>([])
  const currentPost = ref<Post | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)
  const total = ref(0)
  const page = ref(0)
  const size = ref(20)

  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  function normalizePost(raw: any): Post | null {
    if (!raw) return null
    // Case 1: { success: true, data: { post: {...} } }
    if (raw.success && raw.data?.post) return raw.data.post as Post
    // Case 2: { success: true, data: { postId: ... } } (direct post in data)
    if (raw.success && raw.data?.postId) return raw.data as Post
    // Case 3: { content: {...} } (single post wrapped in content)
    if (raw.content && typeof raw.content === 'object' && (raw.content as any).postId) return raw.content as Post
    // Case 4: raw itself is the post
    if (raw.postId) return raw as Post
    return null
  }

  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  function extractList(resp: any): { list: Post[]; total: number } {
    if (!resp) return { list: [], total: 0 }
    // { success: true, data: { content: [...], total: N } }
    if (resp.success && resp.data) {
      return {
        list: resp.data.content || resp.data.rows || [],
        total: resp.data.total || 0,
      }
    }
    // { content: [...], total: N }
    if (resp.content) {
      return {
        list: Array.isArray(resp.content) ? resp.content : [],
        total: resp.total || 0,
      }
    }
    // [...] (direct array)
    if (Array.isArray(resp)) {
      return { list: resp as Post[], total: resp.length }
    }
    return { list: [], total: 0 }
  }

  async function fetchPosts(params?: { categoryId?: string }) {
    loading.value = true
    error.value = null
    try {
      const resp = await getPosts({ ...params, page: page.value, size: size.value })
      const { list, total: t } = extractList(resp)
      posts.value = list
      total.value = t
    } catch (e: any) {
      error.value = e.message
    } finally {
      loading.value = false
    }
  }

  async function fetchPost(postId: string) {
    loading.value = true
    error.value = null
    try {
      const raw = await getPost(postId)
      currentPost.value = normalizePost(raw)
    } catch (e: any) {
      error.value = e.message
      currentPost.value = null
    } finally {
      loading.value = false
    }
  }

  async function create(data: { categoryId: string; title: string; content: string; tags?: string[]; stockCode?: string }) {
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    const newPost = (await createPost(data)) as any
    posts.value.unshift(newPost)
    return newPost
  }

  return { posts, currentPost, loading, error, total, page, size, fetchPosts, fetchPost, create }
})
