// Mock data for UI development (replace with real API later)
export const mockCategories = [
  { categoryId: "general", name: "综合讨论", type: "general", icon: "💬", postCount: 234 },
  { categoryId: "hk-stock", name: "港股板块", type: "hk_stock", icon: "🏛️", postCount: 156 },
  { categoryId: "a-stock", name: "A股板块", type: "a_stock", icon: "📈", postCount: 89 },
  { categoryId: "us-stock", name: "美股板块", type: "us_stock", icon: "🗽", postCount: 67 },
  { categoryId: "ai-tech", name: "AI技术", type: "general", icon: "🤖", postCount: 45 },
];

export const mockPosts = [
  {
    postId: "1",
    categoryId: "hk-stock",
    title: "民生银行01988最近走势分析",
    content:
      "从技术面来看，01988最近形成了W底形态，成交量配合放大。基本面方面，上半年净利润同比增长5.2%，不良贷款率下降0.1个百分点。\n\n建议关注：\n1. 息差企稳\n2. 资产质量改善\n3. 估值修复空间",
    authorId: "user-1",
    authorName: "价值投资者",
    authorAvatar: "",
    viewCount: 1234,
    likeCount: 89,
    commentCount: 23,
    tags: ["技术面", "基本面"],
    stockCode: "01988",
    createdAt: "2026-03-21 10:30:00",
  },
  {
    postId: "2",
    categoryId: "ai-tech",
    title: "Vite 8.0 发布了，说说感受",
    content:
      "刚升级到 Vite 8.0，最大的感受是启动速度快了 10 倍！Rolldown 真的很强。\n\n之前项目冷启动要 30 秒，现在只要 3 秒。热更新也快了很多。\n\n推荐升级！",
    authorId: "user-2",
    authorName: "前端工程师",
    authorAvatar: "",
    viewCount: 567,
    likeCount: 45,
    commentCount: 12,
    tags: ["Vite", "前端"],
    createdAt: "2026-03-21 09:15:00",
  },
  {
    postId: "3",
    categoryId: "a-stock",
    title: "茅台跌到1500了，能抄底吗？",
    content:
      "茅台最近从高点2300跌到1500，跌幅超过30%。\n\n估值角度看，PE Still 高于历史平均。\n\n但从长期价值投资角度，这个价格已经有一定吸引力。\n\n你怎么看？",
    authorId: "user-3",
    authorName: "小散户",
    authorAvatar: "",
    viewCount: 2345,
    likeCount: 67,
    commentCount: 89,
    tags: ["茅台", "A股", "价值投资"],
    createdAt: "2026-03-20 22:30:00",
  },
];
