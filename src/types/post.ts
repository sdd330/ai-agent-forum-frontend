export interface Post {
  postId: string;
  categoryId: string;
  title: string;
  authorId: string;
  viewCount: number;
  likeCount: number;
  commentCount: number;
  tags?: string[];
  stockCode?: string;
  createdAt: string;
}

export interface PostListResponse {
  content: Post[];
  totalElements?: number;
  totalPages?: number;
  page?: number;
  size?: number;
}

export interface Comment {
  commentId: string;
  targetType: "post" | "document" | "question";
  targetId: string;
  parentId: string | null;
  rootId: string | null;
  authorId: string;
  content: string;
  likeCount: number;
  replyCount: number;
  createdAt: string;
}

export interface CommentListResponse {
  content: Comment[];
  totalElements?: number;
  totalPages?: number;
}
