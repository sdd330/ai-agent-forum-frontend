import client from "./client";
import type { User } from "./user";

export interface Post {
  id: string;
  title: string;
  content: string;
  author: User;
  topicId: string;
  topicName: string;
  createdAt: string;
  updatedAt: string;
  viewCount: number;
  likeCount: number;
  commentCount: number;
  isPinned: boolean;
  isEssence: boolean;
}

export interface PostListReq {
  topicId?: string;
  page?: number;
  pageSize?: number;
  keyword?: string;
}

export interface PostListResp {
  posts: Post[];
  total: number;
  page: number;
  pageSize: number;
}

export const postApi = {
  getPostList(params?: PostListReq) {
    return client.get<PostListResp>("/posts", { params });
  },

  getPost(id: string) {
    return client.get<Post>(`/posts/${id}`);
  },

  createPost(data: { title: string; content: string; topicId: string }) {
    return client.post<Post>("/posts", data);
  },

  updatePost(id: string, data: { title?: string; content?: string }) {
    return client.put<Post>(`/posts/${id}`, data);
  },

  deletePost(id: string) {
    return client.delete(`/posts/${id}`);
  },

  likePost(id: string) {
    return client.post(`/posts/${id}/like`);
  },
};
