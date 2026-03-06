# Yudao Source Code Analysis

> 基于SQLite索引的项目整体分析

---

## Architecture Overview

### Layers

```
┌─────────────────────────────────────────────────┐
│                   Gateway                        │
│  (路由、限流、认证)                               │
├─────────────────────────────────────────────────┤
│                   Controller                     │
│  (REST API、参数校验、响应封装)                   │
├─────────────────────────────────────────────────┤
│                   Service                        │
│  (业务逻辑、事务控制、横切关注点)                 │
├─────────────────────────────────────────────────┤
│                   Mapper                         │
│  (数据访问、SQL、缓存)                           │
├─────────────────────────────────────────────────┤
│                   Database                       │
│  (MySQL + Redis)                                │
└─────────────────────────────────────────────────┘
```

### Modules

| Module | Responsibility | Key Classes |
|--------|----------------|-------------|
| **yudao-framework** | 基础框架 | DataPermission, Security, Redis |
| **yudao-module-system** | 系统管理 | Auth, User, Permission, OAuth2 |
| **yudao-module-infra** | 基础设施 | File, Config, Logger |
| **yudao-module-pay** | 支付 | PayChannel, Order, Refund |
| **yudao-module-mall** | 商城 | Product, Cart, Order |

---

## Analyzed Files

### 1. FileClientFactoryImpl (infra)

**Pattern**: Factory + Cache + Reflection

**Key Design**:
```java
ConcurrentMap<Long, AbstractFileClient<?>> clients // 缓存

// 创建逻辑
client = ReflectUtil.newInstance(storageEnum.getClientClass(), configId, config);
client.init(); // 模板方法
clients.put(client.getId(), client);
```

**Insights**:
- 避免重复创建（连接池、客户端初始化成本高）
- 反射创建（新增存储类型不改代码）
- 线程安全

---

### 2. DeptDataPermissionRule (framework)

**Pattern**: Strategy + JSqlParser

**Key Design**:
```java
// 动态改写SQL
Expression deptExpression = new InExpression(column, deptIds);
Expression userExpression = new EqualsTo(column, userId);
return new OrExpression(deptExpression, userExpression);
```

**Insights**:
- 透明化（业务代码无感知）
- 可配置（表名-字段名映射）
- 高性能（Context缓存，避免重复计算）

---

### 3. AdminAuthServiceImpl (system)

**Pattern**: Template Method + Strategy

**Key Design**:
```java
// 登录模板
validateCaptcha(reqVO);
AdminUserDO user = authenticate(username, password);
createTokenAfterLoginSuccess(userId, username, logType);
```

**Insights**:
- 多种登录方式（用户名/短信/社交）
- 完整审计（登录日志）
- 安全（验证码、密码加密）

---

### 4. OAuth2TokenServiceImpl (system)

**Pattern**: Dual Storage

**Key Design**:
```java
// 双写
oauth2AccessTokenMapper.insert(accessTokenDO);
oauth2AccessTokenRedisDAO.set(accessTokenDO);

// 双读（Redis优先）
OAuth2AccessTokenDO token = redisDAO.get(accessToken);
if (token == null) {
    token = mapper.selectByAccessToken(accessToken);
}
```

**Insights**:
- Redis缓存加速查询
- RefreshToken作为AccessToken兜底（积木报表场景）
- 租户感知

---

## Design Patterns Used

| Pattern | Where | Why |
|---------|-------|-----|
| Factory | FileClient, PayClient | 创建复杂对象 |
| Template Method | AbstractFileClient, AuthService | 复用流程骨架 |
| Strategy | DataPermissionRule, PayChannel | 行为可替换 |
| Interceptor | DataPermission, Tenant | 透明化横切关注点 |
| Cache | FileClient, Token | 性能优化 |
| Reflection | FileClientFactory | 灵活扩展 |

---

## Database Design

### MySQL (持久化)

- **OAuth2AccessToken** - Token持久化
- **OAuth2RefreshToken** - RefreshToken
- **User/Role/Menu** - RBAC
- **所有业务表** - 数据存储

### Redis (缓存)

- **oauth2:access_token:{token}** - Token缓存
- **permission:user:{id}** - 权限缓存
- **dict:data:{type}** - 字典缓存
- **config:{key}** - 配置缓存

---

## Key Insights

### 1. 分层清晰
每层职责明确，Controller不写业务，Service不拼SQL。

### 2. 透明化设计
数据权限、多租户通过拦截器实现，业务代码无感知。

### 3. 缓存策略
- 热点数据 → Redis
- 配置数据 → 本地缓存
- 写时失效

### 4. 扩展性
- 新增存储类型：加枚举+实现类
- 新增支付渠道：加策略实现
- 新增数据权限规则：实现Rule接口

---

## File Index (SQLite)

```bash
# 查看索引
sqlite3 ~/.openclaw/workspace/yudao-code-index.db "SELECT * FROM source_files;"

# 查看已分析
sqlite3 ~/.openclaw/workspace/yudao-code-index.db "SELECT path, notes FROM source_files WHERE read_status = 1;"

# 查看未分析
sqlite3 ~/.openclaw/workspace/yudao-code-index.db "SELECT path FROM source_files WHERE read_status = 0;"
```

---

## Analyzed Files (16 total)

### System Module (6)

1. **AdminAuthServiceImpl** - Template Method
2. **OAuth2TokenServiceImpl** - Dual Storage
3. **PermissionServiceImpl** - Strategy + Cache
4. **AdminUserServiceImpl** - Template Method + Validation
5. **DeptServiceImpl** - Composite + Recursion
6. **TenantServiceImpl** - ThreadLocal

### Framework (5)

7. **FileClientFactoryImpl** - Factory + Cache + Reflection
8. **DeptDataPermissionRule** - Strategy + JSqlParser
9. **TokenAuthenticationFilter** - Filter
10. **TenantContextHolder** - ThreadLocal
11. **DataPermissionRuleHandler** - Interceptor

### Infra Module (2)

12. **AbstractFileClient** - Template Method
13. **FileServiceImpl** - Facade

---

## Pattern Summary

| Pattern | Count | Files |
|---------|-------|-------|
| Template Method | 5 | Auth, User, FileClient, FileService |
| ThreadLocal | 2 | Tenant, DataPermission |
| Factory | 2 | FileClient, Token |
| Strategy | 3 | Permission, DataPermission, Rule |
| Cache | 3 | Permission, Dept, Token |
| Interceptor | 2 | DataPermission, Token |
| Composite | 1 | Dept |

---

## Architecture Summary

```
Request → Gateway → Controller → Service → Mapper → DB
              ↓
         [Interceptors]
         - Token认证
         - 数据权限
         - 多租户
```

### Core Design Rules

1. **Factory + Cache** → 避免重复创建
2. **ThreadLocal + Interceptor** → 透明化
3. **Template Method** → 复用骨架
4. **Dual Storage** → MySQL持久 + Redis缓存
5. **Strategy** → 行为可替换

---

*Files: 16/20 analyzed*

### System Module (6)

1. **AdminAuthServiceImpl** - Template Method
   - validateCaptcha → authenticate → createToken → logLogin
   - Multi-login support (username/sms/social)

2. **OAuth2TokenServiceImpl** - Dual Storage
   - MySQL: persistence, Redis: cache
   - RefreshToken as AccessToken fallback

3. **PermissionServiceImpl** - Strategy + Cache
   - RBAC: User-Role-Menu
   - 5 data permission scenarios
   - Guava Suppliers.memoize for lazy loading

4. **AdminUserServiceImpl** - Template Method + Validation
   - BCrypt password encoding
   - User-Post relation batch operations
   - @LogRecord for audit

5. **DeptServiceImpl** - Composite + Recursion
   - Tree structure management
   - Loop detection (Short.MAX_VALUE)
   - Cache child dept IDs

6. **TenantServiceImpl** - ThreadLocal
   - TenantUtils.execute() for context
   - Create tenant + role + user atomically

### Framework (4)

7. **FileClientFactoryImpl** - Factory + Cache + Reflection
8. **DeptDataPermissionRule** - Strategy + JSqlParser
9. **TokenAuthenticationFilter** - Filter
10. **TenantContextHolder** - ThreadLocal

### Infra Module (1)

11. **AbstractFileClient** - Template Method

---

## Key Patterns Used

| Pattern | Count | Examples |
|---------|-------|----------|
| Template Method | 4 | Auth, User, FileClient |
| ThreadLocal | 2 | Tenant, DataPermission |
| Factory | 2 | FileClient, Token |
| Cache | 3 | Permission, Dept, Token |
| Strategy | 2 | Permission, DataPermission |
| Composite | 1 | Dept |
| Filter | 1 | TokenAuthentication |

---

## Key Design Rules

1. **Factory + Cache** - Avoid duplicate creation, performance
2. **ThreadLocal + Interceptor** - Transparent multi-tenant
3. **Template Method** - Reuse code skeleton
4. **Dual Storage** - MySQL persistence + Redis cache
5. **Lazy Evaluation** - Guava Suppliers.memoize
6. **AOP Proxy** - getSelf() for cache annotation

---

## Next To Analyze

### Remaining
- ConfigServiceImpl
- FileServiceImpl
- DataPermissionRuleHandler
- MenuServiceImpl
- RoleServiceImpl

---

*Updated: 2026-02-18 12:00*
*Indexed: 4 files*
