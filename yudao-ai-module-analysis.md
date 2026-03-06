# yudao-module-ai Service Analysis

## Overview
Analysis of 15 *Service.java interface files in `yudao-module-ai` module.

---

## Service Interface Summary

### 1. AiWriteService (AI Writing)
- **Package:** `cn.iocoder.yudao.module.ai.service.write`
- **Pattern:** Standard Service Interface
- **Key Methods:**
  - `generateWriteContent()` - Generate writing content (returns Flux/stream)
  - `deleteWrite()` - Delete writing
  - `getWritePage()` - Get writing paginated list

---

### 2. AiMusicService (AI Music)
- **Package:** `cn.iocoder.yudao.module.ai.service.music`
- **Pattern:** Standard Service Interface
- **Key Methods:**
  - `generateMusic()` - Generate music
  - `syncMusic()` - Sync music task status
  - `updateMusic()` - Update music
  - `getMusicPage()` / `getMusicMyPage()` - Get paginated music

---

### 3. AiChatMessageService (AI Chat Messages)
- **Package:** `cn.iocoder.yudao.module.ai.service.chat`
- **Pattern:** Standard Service Interface + Streaming
- **Key Methods:**
  - `sendMessage()` - Send single message
  - `sendChatMessageStream()` - Send message with streaming response (Flux)
  - `getChatMessageListByConversationId()` - Get messages by conversation
  - `deleteChatMessage()` - Delete messages
  - `getChatMessagePage()` - Paginated message list

---

### 4. AiChatConversationService (AI Chat Conversations)
- **Package:** `cn.iocoder.yudao.module.ai.service.chat`
- **Pattern:** Standard Service Interface
- **Key Methods:**
  - `createChatConversationMy()` - Create conversation
  - `updateChatConversationMy()` - Update conversation
  - `getChatConversationListByUserId()` - Get user's conversations
  - `deleteChatConversationMy()` - Delete conversation

---

### 5. AiImageService (AI Image Generation)
- **Package:** `cn.iocoder.yudao.module.ai.service.image`
- **Pattern:** Standard Service Interface + Midjourney-specific methods
- **Key Methods:**
  - `drawImage()` - Draw image
  - `midjourneyImagine()` - Midjourney imagine
  - `midjourneySync()` - Sync Midjourney progress
  - `midjourneyAction()` - Midjourney actions (zoom, upscale, etc.)
  - `getImagePage()` - Get paginated images

---

### 6. AiKnowledgeSegmentService (Knowledge Base Segments)
- **Package:** `cn.iocoder.yudao.module.ai.service.knowledge`
- **Pattern:** Standard Service Interface + Async Processing
- **Key Methods:**
  - `createKnowledgeSegmentBySplitContent()` - Create segments by splitting content
  - `createKnowledgeSegmentBySplitContentAsync()` - Async version (@Async)
  - `reindexKnowledgeSegmentByKnowledgeId()` - Reindex all segments
  - `searchKnowledgeSegment()` - Search segments (RAG)
  - `splitContent()` - Split content into segments

---

### 7. AiKnowledgeDocumentService (Knowledge Base Documents)
- **Package:** `cn.iocoder.yudao.module.ai.service.knowledge`
- **Pattern:** Standard Service Interface
- **Key Methods:**
  - `createKnowledgeDocument()` / `createKnowledgeDocumentList()` - Create documents
  - `updateKnowledgeDocument()` - Update document
  - `deleteKnowledgeDocument()` - Delete document
  - `readUrl()` - Read content from URL

---

### 8. AiKnowledgeService (Knowledge Base Management)
- **Package:** `cn.iocoder.yudao.module.ai.service.knowledge`
- **Pattern:** Standard Service Interface
- **Key Methods:**
  - `createKnowledge()` - Create knowledge base
  - `updateKnowledge()` - Update knowledge base
  - `deleteKnowledge()` - Delete knowledge base
  - `getKnowledgePage()` - Get paginated knowledge bases
  - `validateKnowledgeExists()` - Validate existence

---

### 9. AiWorkflowService (AI Workflow)
- **Package:** `cn.iocoder.yudao.module.ai.service.workflow`
- **Pattern:** Standard Service Interface
- **Key Methods:**
  - `createWorkflow()` - Create workflow
  - `updateWorkflow()` - Update workflow
  - `deleteWorkflow()` - Delete workflow
  - `testWorkflow()` - Test workflow execution

---

### 10. AiToolService (AI Tools)
- **Package:** `cn.iocoder.yudao.module.ai.service.model`
- **Pattern:** Standard Service Interface
- **Key Methods:**
  - `createTool()` - Create tool
  - `updateTool()` - Update tool
  - `deleteTool()` - Delete tool
  - `getToolPage()` - Get paginated tools
  - `getToolListByStatus()` - Get tools by status

---

### 11. AiApiKeyService (API Key Management)
- **Package:** `cn.iocoder.yudao.module.ai.service.model`
- **Pattern:** Standard Service Interface
- **Key Methods:**
  - `createApiKey()` - Create API key
  - `updateApiKey()` - Update API key
  - `deleteApiKey()` - Delete API key
  - `validateApiKey()` - Validate API key
  - `getRequiredDefaultApiKey()` - Get default API key

---

### 12. AiModelService (AI Model Management) ⭐ **Key Pattern: Factory Pattern**
- **Package:** `cn.iocoder.yudao.module.ai.service.model`
- **Pattern:** Standard Service Interface + Factory Integration
- **Key Methods:**
  - CRUD operations (create, update, delete, get)
  - `getChatModel()` - Get ChatModel from factory
  - `getImageModel()` - Get ImageModel from factory
  - `getMidjourneyApi()` - Get Midjourney API client
  - `getSunoApi()` - Get Suno API client
  - `getOrCreateVectorStore()` - Get/create VectorStore for RAG
  - `getLLmProvider4Tinyflow()` - Integrate with Tinyflow workflow engine

---

### 13. AiChatRoleService (AI Chat Roles)
- **Package:** `cn.iocoder.yudao.module.ai.service.model`
- **Pattern:** Standard Service Interface + User-specific variants
- **Key Methods:**
  - `createChatRole()` / `createChatRoleMy()` - Create role (admin/user)
  - `updateChatRole()` / `updateChatRoleMy()` - Update role
  - `deleteChatRole()` / `deleteChatRoleMy()` - Delete role
  - `getChatRolePage()` / `getChatRoleMyPage()` - Get paginated roles
  - `getChatRoleCategoryList()` - Get role categories
  - `getChatRoleListByName()` - Search roles by name

---

### 14. AiMindMapService (AI Mind Map)
- **Package:** `cn.iocoder.yudao.module.ai.service.mindmap`
- **Pattern:** Standard Service Interface + Streaming
- **Key Methods:**
  - `generateMindMap()` - Generate mind map (Flux/streaming)
  - `deleteMindMap()` - Delete mind map
  - `getMindMapPage()` - Get paginated mind maps

---

### 15. PersonService (Tool Method Example)
- **Package:** `cn.iocoder.yudao.module.ai.tool.method`
- **Pattern:** Example service for Spring AI documentation
- **Key Methods:**
  - `createPerson()` / `getPersonById()` / `getAllPersons()` - CRUD
  - `updatePerson()` / `deletePerson()` - Modify/Delete
  - `searchByJobTitle()` - Search functionality
  - `filterBySex()` / `filterByAge()` - Filter functionality

---

## Design Patterns Identified

### 1. Factory Pattern ⭐ (AI API Clients)
**Location:** `cn.iocoder.yudao.module.ai.framework.ai.core.model.AiModelFactory`

The `AiModelFactory` and `AiModelFactoryImpl` implement a **Factory Pattern** for creating AI API clients:

```java
public interface AiModelFactory {
    ChatModel getOrCreateChatModel(AiPlatformEnum platform, String apiKey, String url);
    ImageModel getOrCreateImageModel(AiPlatformEnum platform, String apiKey, String url);
    MidjourneyApi getOrCreateMidjourneyApi(String apiKey, String url);
    SunoApi getOrCreateSunoApi(String apiKey, String url);
    VectorStore getOrCreateVectorStore(...);
}
```

**Implementation Features:**
- Uses **Singleton pattern** (via Hutool's `Singleton.get()`) for caching created clients
- Switch-based factory method for different AI platforms (OpenAI, Azure, Gemini, DeepSeek, etc.)
- Supports both default (from config) and custom (user-provided) API credentials

---

### 2. Strategy-like Pattern (Platform Selection)
The Factory uses switch statements to select different implementation strategies for each AI platform:

```java
switch (platform) {
    case OPENAI:
        return buildOpenAiChatModel(apiKey, url);
    case AZURE_OPENAI:
        return buildAzureOpenAiChatModel(apiKey, url);
    case DEEP_SEEK:
        return buildDeepSeekChatModel(apiKey);
    // ... more platforms
}
```

---

### 3. Standard Service Interface Pattern
All services follow the same pattern:
- Interface defining contract (`*Service.java`)
- Implementation class (`*ServiceImpl.java`)
- Spring `@Service` annotation
- CRUD methods: create, update, delete, getXXX

---

### 4. Async Pattern
Used in `AiKnowledgeSegmentService` for heavy processing:
```java
@Async
default void createKnowledgeSegmentBySplitContentAsync(Long documentId, String content) {
    createKnowledgeSegmentBySplitContent(documentId, content);
}
```

---

### 5. Streaming Pattern (Reactive)
Used in `AiWriteService`, `AiMindMapService`, `AiChatMessageService` for streaming responses:
```java
Flux<CommonResult<String>> generateWriteContent(AiWriteGenerateReqVO generateReqVO, Long userId);
Flux<CommonResult<AiChatMessageSendRespVO>> sendChatMessageStream(...);
```

---

## Summary Table

| Service | Package | Pattern |
|---------|---------|---------|
| AiWriteService | service.write | Standard Interface + Streaming |
| AiMusicService | service.music | Standard Interface |
| AiChatMessageService | service.chat | Standard Interface + Streaming |
| AiChatConversationService | service.chat | Standard Interface |
| AiImageService | service.image | Standard Interface + Midjourney |
| AiKnowledgeSegmentService | service.knowledge | Standard Interface + Async |
| AiKnowledgeDocumentService | service.knowledge | Standard Interface |
| AiKnowledgeService | service.knowledge | Standard Interface |
| AiWorkflowService | service.workflow | Standard Interface |
| AiToolService | service.model | Standard Interface |
| AiApiKeyService | service.model | Standard Interface |
| AiModelService | service.model | **Factory Pattern** ⭐ |
| AiChatRoleService | service.model | Standard Interface |
| AiMindMapService | service.mindmap | Standard Interface + Streaming |
| PersonService | tool.method | Example CRUD |

---

## Key Insights

1. **Factory Pattern is central** - The `AiModelFactory` is the core pattern for managing multiple AI provider clients (OpenAI, Azure, DeepSeek, etc.)

2. **Standard Service pattern** - Consistent use of Interface + Implementation pattern across all services

3. **Streaming support** - Multiple services use Project Reactor's `Flux` for streaming responses (writes, mind maps, chat)

4. **Async processing** - Knowledge segment processing uses `@Async` for heavy operations

5. **RAG (Retrieval-Augmented Generation)** - Knowledge services (`AiKnowledgeService`, `AiKnowledgeSegmentService`) provide vector search capabilities via VectorStore

6. **Multi-platform support** - Factory supports 15+ AI platforms including OpenAI, Azure, Gemini, DeepSeek, Moonshot, MiniMax, etc.
