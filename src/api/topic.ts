import client from "./client";

export interface Topic {
  id: string;
  name: string;
  slug: string;
  icon: string;
  description: string;
  postCount: number;
  order: number;
}

export const topicApi = {
  getTopicList() {
    return client.get<Topic[]>("/topics");
  },

  getTopic(id: string) {
    return client.get<Topic>(`/topics/${id}`);
  },
};
