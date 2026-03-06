# yudao-module-mp Service Analysis

## Overview
Analysis of 9 Service interfaces and their implementations in the yudao-module-mp project (WeChat Mini Program/MP module).

---

## Service Interfaces (9 files)

### 1. MpAccountService (Account Management)
**File:** `service/account/MpAccountService.java`

| Element | Details |
|---------|---------|
| **Class Type** | Interface |
| **Design Pattern** | **Strategy** (via interface segregation), **Template Method** (default methods) |
| **Key Methods** | `initLocalCache()`, `createAccount()`, `updateAccount()`, `deleteAccount()`, `getAccount()`, `getAccountFromCache()`, `getAccountPage()`, `getAccountList()`, `generateAccountQrCode()`, `clearAccountQuota()` |
| **Default Methods** | `getRequiredAccount()` - Template Method pattern with validation logic |

---

### 2. MpMessageService (Message Handling)
**File:** `service/message/MpMessageService.java`

| Element | Details |
|---------|---------|
| **Class Type** | Interface |
| **Design Pattern** | **Strategy** (via interface), **Template Method** |
| **Key Methods** | `getMessagePage()`, `receiveMessage()`, `sendOutMessage()`, `sendKefuMessage()` |

**Implementation:** `MpMessageServiceImpl`
- Uses Strategy pattern via external `WxMpService` (WeChat SDK)
- Contains retry logic in `receiveMessage()` (polling pattern)

---

### 3. MpAutoReplyService (Auto-Reply)
**File:** `service/message/MpAutoReplyService.java`

| Element | Details |
|---------|---------|
| **Class Type** | Interface |
| **Design Pattern** | **Strategy** (matching logic), **Template Method** |
| **Key Methods** | `getAutoReplyPage()`, `getAutoReply()`, `createAutoReply()`, `updateAutoReply()`, `deleteAutoReply()`, `replyForMessage()`, `replyForSubscribe()` |

**Implementation:** `MpAutoReplyServiceImpl`
- **Template Method**: `validateAutoReplyConflict()` - different validation logic based on type (SUBSCRIBE, MESSAGE, KEYWORD)
- Uses Strategy pattern for different reply types matching

---

### 4. MpMessageTemplateService (Template Messages)
**File:** `service/message/MpMessageTemplateService.java`

| Element | Details |
|---------|---------|
| **Class Type** | Interface |
| **Design Pattern** | **Strategy** |
| **Key Methods** | `deleteMessageTemplate()`, `getMessageTemplate()`, `getMessageTemplateList()`, `syncMessageTemplate()`, `sendMessageTempalte()` |

---

### 5. MpUserService (User/Fan Management)
**File:** `service/user/MpUserService.java`

| Element | Details |
|---------|---------|
| **Class Type** | Interface |
| **Design Pattern** | **Template Method** (default methods) |
| **Key Methods** | `getUser()`, `getUser(appId, openId)`, `getRequiredUser()`, `getUserList()`, `getUserPage()`, `saveUser()`, `syncUser()`, `updateUserUnsubscribe()`, `updateUser()` |
| **Default Methods** | `getRequiredUser()` - validates and throws exception if not found |

---

### 6. MpMenuService (Menu Management)
**File:** `service/menu/MpMenuService.java`

| Element | Details |
|---------|---------|
| **Class Type** | Interface |
| **Design Pattern** | **Strategy** (reply handler) |
| **Key Methods** | `saveMenu()`, `deleteMenuByAccountId()`, `reply()`, `getMenuListByAccountId()` |

**Implementation:** `MpMenuServiceImpl`
- **Template Method**: `saveMenu()` - validates, syncs to WeChat, then saves to DB
- **Template Method**: `deleteMenuByAccountId()` - deletes from WeChat, then removes from DB

---

### 7. MpTagService (Tag Management)
**File:** `service/tag/MpTagService.java`

| Element | Details |
|---------|---------|
| **Class Type** | Interface |
| **Design Pattern** | Simple CRUD (no specific pattern) |
| **Key Methods** | `createTag()`, `updateTag()`, `deleteTag()`, `getTagPage()`, `get()`, `getTagList()`, `syncTag()` |

---

### 8. MpMaterialService (Material/Media Management)
**File:** `service/material/MpMaterialService.java`

| Element | Details |
|---------|---------|
| **Class Type** | Interface |
| **Design Pattern** | **Strategy** (via different upload types) |
| **Key Methods** | `downloadMaterialUrl()`, `uploadTemporaryMaterial()`, `uploadPermanentMaterial()`, `uploadNewsImage()`, `getMaterialPage()`, `getMaterialListByMediaId()`, `deleteMaterial()` |

---

### 9. MpStatisticsService (Statistics)
**File:** `service/statistics/MpStatisticsService.java`

| Element | Details |
|---------|---------|
| **Class Type** | Interface |
| **Design Pattern** | **Strategy** (via WeChat SDK) |
| **Key Methods** | `getUserSummary()`, `getUserCumulate()`, `getUpstreamMessage()`, `getInterfaceSummary()` |

---

## Handler Classes (Strategy Pattern)

The project uses **Handler classes** that implement `WxMpMessageHandler` from the WeChat SDK:

### Message Handlers
| Handler | Purpose |
|---------|---------|
| `SubscribeHandler` | Handles user subscription events |
| `UnsubscribeHandler` | Handles user unsubscription |
| `MessageReceiveHandler` | Processes incoming messages |
| `MessageAutoReplyHandler` | Auto-reply to messages |
| `LocationHandler` | Handles location events |
| `MenuHandler` | Menu click handling |
| `ScanHandler` | QR code scan events |
| `KfSessionHandler` | Customer service session |
| `StoreCheckNotifyHandler` | Store check notifications |
| `NullHandler` | Null handler for unknown events |

**Pattern**: All implement `WxMpMessageHandler` interface from wechat-java-mp SDK - this is the **Strategy pattern** where different handlers can be swapped/exchanged.

---

## Summary of Design Patterns

### Template Method Pattern
Used in:
1. **MpAccountService** - `getRequiredAccount()` provides template validation
2. **MpUserService** - `getRequiredUser()` provides template validation
3. **MpMenuServiceImpl** - `saveMenu()` / `deleteMenuByAccountId()` have multi-step processes
4. **MpAutoReplyServiceImpl** - `validateAutoReplyConflict()` uses conditional logic based on type

### Strategy Pattern
Used in:
1. **Handler classes** - Multiple handlers (`SubscribeHandler`, `MessageAutoReplyHandler`, etc.) implementing same interface
2. **MpMessageService** - Uses external `WxMpService` strategy
3. **MpMaterialService** - Different upload strategies (temporary/permanent)
4. **MpStatisticsService** - Data retrieval strategies

### Interface + Implementation Pattern
All 9 services follow the standard Spring Service interface + implementation pattern:
- Interface defines contract
- Implementation (`*ServiceImpl`) contains business logic
- Used with `@Service` and `@Resource`/@Autowired injection

---

## File Locations
- Interfaces: `yudao-module-mp-server/src/main/java/cn/iocoder/yudao/module/mp/service/*/`
- Implementations: Same path with `Impl` suffix
- Handlers: `yudao-module-mp-server/src/main/java/cn/iocoder/yudao/module/mp/service/handler/`
