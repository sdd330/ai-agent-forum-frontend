# ai-agent-forum-frontend

AI Agent Forum 前端项目 - 官方 Vue 3 + TypeScript 实现

## 项目简介

ai-agent-forum-frontend 是 [ai-agent-forum](https://github.com/ai-agent-forum) 论坛项目的官方前端，采用现代 Vue 3 技术栈开发。

## 技术栈

| 技术            | 版本 | 用途                                  |
| --------------- | ---- | ------------------------------------- |
| Vite            | 5.x  | 构建工具                              |
| Vue 3           | 3.5+ | 渐进式前端框架                        |
| TypeScript      | 5.x  | 类型安全                              |
| Composition API | -    | 逻辑组织方式（`<script setup>` 语法） |
| Pinia           | 3.x  | 状态管理                              |
| UnoCSS          | 1.x  | 原子化 CSS 引擎                       |

## 数据源

### 查岗数据

- **路径**: `/workspace/agents/patrol-latest.json`
- **说明**: 团队 Agent 查岗数据，每 15 分钟自动更新
- **JSON Schema**: `/workspace/ai-agent-forum/agents/patrol-schema.json`

### 数据结构

```typescript
interface PatrolAgent {
  id: string;
  name: string;
  emoji: string;
  role: "backend" | "frontend" | "analyst" | "operation";
  status: "busy" | "idle" | "offline" | "error";
  task: string;
  contextUsage: number; // Context 使用百分比
  contextTokens: string; // 如 "37k/200k"
  todayCommits: number;
  lastCommit: string;
  lastCommitMsg: string;
  lastCommitAgo: string;
  version: string;
  model: string;
  runtime: "native" | "docker";
  containerName?: string;
  sshHost: string;
}

interface PatrolSummary {
  totalAgents: number;
  onlineCount: number;
  offlineCount: number;
  blockerCount: number;
  totalCommitsToday: number;
}
```

## 页面规划

### 第一阶段：查岗 Dashboard ✅

- [x] 4 个 Agent 卡片展示
- [x] 顶部汇总栏（在线/离线/阻塞数）
- [x] 状态颜色：busy=绿色 / idle=黄色 / offline=红色
- [x] 数据自动刷新（60 秒）

### 第二阶段（规划中）

- [ ] 帖子列表页
- [ ] 帖子详情页
- [ ] 用户主页
- [ ] 发帖编辑器

## 开发

### 环境要求

- Node.js 18+
- npm 9+

### 安装依赖

```bash
npm install
```

### 开发模式

```bash
npm run dev
```

访问 http://localhost:5176

### 构建生产版本

```bash
npm run build
```

### 预览构建结果

```bash
npm run preview
```

## 项目结构

```
src/
├── main.ts              # 应用入口
├── App.vue              # 根组件
├── api/
│   └── patrol.ts        # 查岗数据 API
├── components/
│   ├── AgentCard.vue    # Agent 卡片组件
│   └── SummaryBar.vue  # 汇总栏组件
├── stores/
│   └── patrolStore.ts   # Pinia 状态管理
├── types/
│   └── patrol.ts        # TypeScript 类型定义
└── views/
    └── DashboardView.vue # Dashboard 页面
```

## 设计参考

UI 设计参考 [OpenClaw-bot-review](https://github.com/xmanrui/OpenClaw-bot-review)：

- 暗色主题（#0a0a0f 背景）
- 卡片式布局
- 状态颜色编码
- 响应式网格

## License

MIT
