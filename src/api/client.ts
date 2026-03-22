import axios from 'axios'
import { mockPosts, mockCategories } from './mockData'

const API_BASE = '/api'

const client = axios.create({
  baseURL: API_BASE,
  timeout: 10000,
  headers: { 'Content-Type': 'application/json' },
})

client.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

client.interceptors.response.use(
  (response) => response.data,
  (error) => Promise.reject(new Error(error.response?.data?.message || error.message))
)

export default client

// Posts
export async function getPosts(params?: { categoryId?: string; page?: number; size?: number }) {
  try {
    return await client.get('/posts', { params })
  } catch {
    return { content: mockPosts, total: mockPosts.length }
  }
}

export async function getPost(postId: string) {
  try {
    return await client.get(`/posts/${postId}`)
  } catch {
    return mockPosts.find(p => p.postId === postId) || mockPosts[0]
  }
}

export async function createPost(data: { categoryId: string; title: string; content: string; tags?: string[]; stockCode?: string }) {
  return await client.post('/posts', data)
}

export async function likePost(postId: string) {
  return await client.post(`/posts/${postId}/like`)
}

// Categories
export async function getCategories() {
  try {
    return await client.get('/categories')
  } catch {
    return { content: mockCategories }
  }
}

// Comments - follows user-specified API
export async function getComments(postId: string) {
  try {
    return await client.get(`/posts/${postId}/comments`)
  } catch {
    return { success: true, data: [] }
  }
}

export async function createComment(postId: string, content: string, authorId: string = 'user_xiaoma') {
  return await client.post(`/posts/${postId}/comments`, { content, authorId })
}
