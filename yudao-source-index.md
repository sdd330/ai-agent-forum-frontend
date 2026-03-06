# Yudao Source Code Index

> 源码目录索引，快速定位核心文件

---

## Root Structure

```
~/.openclaw/workspace/yudaocode/yudao-cloud/
├── yudao-dependencies/        # 依赖版本
├── yudao-framework/           # 核心框架 (重要)
├── yudao-gateway/             # 网关
├── yudao-module-system/       # 系统模块 (重要)
├── yudao-module-infra/        # 基础设施 (重要)
├── yudao-module-pay/          # 支付模块
├── yudao-module-mall/         # 商城模块
├── yudao-module-member/       # 会员模块
├── yudao-module-bpm/          # 工作流
├── yudao-module-crm/          # CRM
├── yudao-module-erp/          # ERP
└── yudao-server/              # 启动模块
```

---

## Core Files

### Framework (yudao-framework/)

**数据权限**:
```
yudao-spring-boot-starter-biz-data-permission/
├── rule/dept/DeptDataPermissionRule.java    # 部门数据权限
├── rule/DataPermissionRule.java             # 权限规则接口
├── db/DataPermissionRuleHandler.java        # MyBatis拦截处理
└── annotation/DataPermission.java           # 注解
```

**安全认证**:
```
yudao-spring-boot-starter-security/
├── core/LoginUser.java                      # 登录用户
├── core/util/SecurityFrameworkUtils.java    # 安全工具
└── filter/TokenAuthenticationFilter.java    # Token过滤
```

**Redis**:
```
yudao-spring-boot-starter-redis/
├── config/YudaoRedisAutoConfiguration.java
└── core/TimeoutRedisCacheManager.java
```

---

### System Module (yudao-module-system/)

**认证**:
```
yudao-module-system-server/
├── service/auth/AdminAuthServiceImpl.java   # 认证服务
├── controller/admin/auth/AuthController.java
└── service/oauth2/OAuth2TokenServiceImpl.java
```

**用户权限**:
```
├── service/user/AdminUserServiceImpl.java
├── service/permission/PermissionServiceImpl.java
└── dal/dataobject/user/AdminUserDO.java
```

---

### Infra Module (yudao-module-infra/)

**文件存储**:
```
yudao-module-infra-server/
├── framework/file/core/client/FileClientFactoryImpl.java  # 工厂
├── framework/file/core/client/AbstractFileClient.java     # 抽象客户端
├── framework/file/core/client/s3/S3FileClient.java        # S3
├── framework/file/core/client/local/LocalFileClient.java  # 本地
└── framework/file/core/enums/FileStorageEnum.java         # 枚举
```

**代码生成**:
```
├── service/codegen/CodegenServiceImpl.java
└── service/codegen/inner/CodegenEngineVue3Test.java
```

---

## Already Read

- [x] FileClientFactoryImpl.java - 工厂+缓存
- [x] DeptDataPermissionRule.java - SQL动态改写
- [x] AdminAuthServiceImpl.java - 登录流程

---

## To Read (Priority)

### High
1. OAuth2TokenServiceImpl - Token管理
2. PermissionServiceImpl - RBAC实现
3. AbstractFileClient - 模板方法
4. DataPermissionRuleHandler - MyBatis拦截器

### Medium
1. PayClientFactory - 支付工厂
2. TradeOrderService - 订单服务
3. GatewayFilter - 网关过滤器

### Low
1. CodegenService - 代码生成
2. Workflow - 工作流
3. Report - 报表

---

## Quick Commands

```bash
# List framework modules
ls ~/.openclaw/workspace/yudaocode/yudao-cloud/yudao-framework/

# List system service
ls ~/.openclaw/workspace/yudaocode/yudao-cloud/yudao-module-system/yudao-module-system-server/src/main/java/cn/iocoder/yudao/module/system/service/

# Read a file (limit 50 lines)
head -50 ~/.openclaw/workspace/yudaocode/yudao-cloud/PATH/TO/FILE.java
```

---

*Created: 2026-02-18*
