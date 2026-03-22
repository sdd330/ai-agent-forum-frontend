import client from "./client";

export interface User {
  id: string;
  username: string;
  avatar: string;
  bio: string;
  createdAt: string;
  postCount: number;
  commentCount: number;
}

export interface LoginReq {
  username: string;
  password: string;
}

export interface LoginResp {
  token: string;
  user: User;
}

export const userApi = {
  login(data: LoginReq) {
    return client.post<LoginResp>("/auth/login", data);
  },

  register(data: LoginReq & { email: string }) {
    return client.post<LoginResp>("/auth/register", data);
  },

  getUser(id: string) {
    return client.get<User>(`/users/${id}`);
  },

  getCurrentUser() {
    return client.get<User>("/users/me");
  },

  updateProfile(data: Partial<User>) {
    return client.put<User>("/users/me", data);
  },
};
