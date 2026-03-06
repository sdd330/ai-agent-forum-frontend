# yudao-module-system Service Analysis

## Overview
Analysis of 34 Service interfaces in yudao-module-system (yudao-cloud)

## Service Interfaces (34 total)

### 1. AdminAuthService
- **Package:** `cn.iocoder.yudao.module.system.service.auth`
- **Design Pattern:** Interface-based Service (Facade pattern for authentication)
- **Key Methods:**
  - `authenticate(String username, String password)` - Authenticate user
  - `login(AuthLoginReqVO reqVO)` - Login with credentials
  - `logout(String token, Integer logType)` - Logout
  - `sendSmsCode(AuthSmsSendReqVO reqVO)` - Send SMS verification
  - `smsLogin(AuthSmsLoginReqVO reqVO)` - Login with SMS
  - `socialLogin(AuthSocialLoginReqVO reqVO)` - Social login
  - `refreshToken(String refreshToken)` - Refresh access token
  - `register(AuthRegisterReqVO createReqVO)` - User registration
  - `resetPassword(AuthResetPasswordReqVO reqVO)` - Password reset

### 2. AdminUserService
- **Package:** `cn.iocoder.yudao.module.system.service.user`
- **Design Pattern:** CRUD Service Interface
- **Key Methods:**
  - `createUser()`, `updateUser()`, `deleteUser()` - User CRUD
  - `getUser()`, `getUserByUsername()`, `getUserByMobile()` - User queries
  - `getUserPage()` - Pagination
  - `validateUserList()` - Validation
  - `importUserList()` - Batch import
  - `isPasswordMatch()` - Password verification

### 3. PermissionService
- **Package:** `cn.iocoder.yudao.module.system.service.permission`
- **Design Pattern:** Service with Cache Support
- **Key Methods:**
  - `hasAnyPermissions()` - Permission check
  - `hasAnyRoles()` - Role check
  - `assignRoleMenu()` - Assign menu to role
  - `assignUserRole()` - Assign role to user
  - `getUserRoleIdListByUserIdFromCache()` - Cached role lookup
  - `getMenuRoleIdListByMenuIdFromCache()` - Cached menu lookup

### 4. TenantService
- **Package:** `cn.iocoder.yudao.module.system.service.tenant`
- **Design Pattern:** Service with Handler Pattern
- **Key Methods:**
  - `createTenant()`, `updateTenant()`, `deleteTenant()` - Tenant CRUD
  - `getTenant()`, `getTenantPage()` - Tenant queries
  - `handleTenantInfo()` - Handler for tenant info
  - `handleTenantMenu()` - Handler for tenant menu

### 5. DeptService
- **Package:** `cn.iocoder.yudao.module.system.service.dept`
- **Design Pattern:** Tree-structured Service
- **Key Methods:**
  - `createDept()`, `updateDept()`, `deleteDept()` - Dept CRUD
  - `getDept()`, `getDeptList()` - Dept queries
  - `getChildDeptList()` - Get child departments
  - `getChildDeptIdListFromCache()` - Cached child dept lookup
  - `validateDeptList()` - Validation

### 6. RoleService
- **Package:** `cn.iocoder.yudao.module.system.service.permission`
- **Design Pattern:** CRUD Service with Cache
- **Key Methods:**
  - `createRole()`, `updateRole()`, `deleteRole()` - Role CRUD
  - `getRole()`, `getRoleList()` - Role queries
  - `getRoleMenuList()`, `getRoleMenuListByRoleId()` - Role-menu mapping
  - `hasSuperAdmin()` - Admin check

### 7. MenuService
- **Package:** `cn.iocoder.yudao.module.system.service.permission`
- **Design Pattern:** Service with Cache
- **Key Methods:**
  - CRUD operations for menus
  - `getMenuIdListByPermissionFromCache()` - Permission-based menu lookup

### 8. SmsSendService
- **Package:** `cn.iocoder.yudao.module.system.service.sms`
- **Design Pattern:** Message-oriented Service
- **Key Methods:**
  - `sendSingleSmsToAdmin()` - Send SMS to admin
  - `sendSingleSmsToMember()` - Send SMS to member
  - `sendSingleSms()` - Generic SMS send
  - `doSendSms()` - Actual SMS sending (MQ consumer)
  - `receiveSmsStatus()` - Receive SMS status callback

### 9. MailSendService
- **Package:** `cn.iocoder.yudao.module.system.service.mail`
- **Design Pattern:** Template-based Service
- **Key Methods:**
  - `sendSingleMailToAdmin()` - Send email to admin
  - `sendSingleMailToMember()` - Send email to member
  - `sendSingleMail()` - Generic email send with template
  - `doSendMail()` - Actual email sending (MQ consumer)

### 10. OAuth2TokenService
- **Package:** `cn.iocoder.yudao.module.system.service.oauth2`
- **Design Pattern:** Token Management Service
- **Key Methods:**
  - `createAccessToken()` - Create OAuth2 token
  - `refreshAccessToken()` - Refresh token
  - `getAccessToken()`, `checkAccessToken()` - Token validation
  - `removeAccessToken()` - Token revocation
  - `getAccessTokenPage()` - Token pagination

### 11. OAuth2ClientService
- **Package:** `cn.iocoder.yudao.module.system.service.oauth2`
- **Design Pattern:** Client Management Service
- **Key Methods:**
  - `createClient()`, `updateClient()`, `deleteClient()` - Client CRUD
  - `validClient()` - Client validation

### 12. OAuth2CodeService
- **Package:** `cn.iocoder.yudao.module.system.service.oauth2`
- **Design Pattern:** Authorization Code Service

### 13. OAuth2ApproveService
- **Package:** `cn.iocoder.yudao.module.system.service.oauth2`
- **Design Pattern:** Authorization Approval Service

### 14. OAuth2GrantService
- **Package:** `cn.iocoder.yudao.module.system.service.oauth2`
- **Design Pattern:** Grant Type Service

### 15. SocialUserService
- **Package:** `cn.iocoder.yudao.module.system.service.social`
- **Design Pattern:** Social Integration Service
- **Key Methods:**
  - `bindSocialUser()` - Bind social account
  - `getSocialUserByCode()` - Get user by OAuth code

### 16. SocialClientService
- **Package:** `cn.iocoder.yudao.module.system.service.social`
- **Design Pattern:** Social Client Service

### 17. DictTypeService
- **Package:** `cn.iocoder.yudao.module.system.service.dict`
- **Design Pattern:** Dictionary Service

### 18. DictDataService
- **Package:** `cn.iocoder.yudao.module.system.service.dict`
- **Design Pattern:** Dictionary Data Service

### 19. NotifySendService
- **Package:** `cn.iocoder.yudao.module.system.service.notify`
- **Design Pattern:** Notification Service
- **Key Methods:**
  - `sendNotify()` - Send notification

### 20. NotifyTemplateService
- **Package:** `cn.iocoder.yudao.module.system.service.notify`
- **Design Pattern:** Notification Template Service

### 21. NotifyMessageService
- **Package:** `cn.iocoder.yudao.module.system.service.notify`
- **Design Pattern:** Notification Message Service

### 22. LoginLogService
- **Package:** `cn.iocoder.yudao.module.system.service.logger`
- **Design Pattern:** Logging Service
- **Key Methods:**
  - `createLoginLog()` - Create login log

### 23. OperateLogService
- **Package:** `cn.iocoder.yudao.module.system.service.logger`
- **Design Pattern:** Operation Logging Service

### 24. SmsChannelService
- **Package:** `cn.iocoder.yudao.module.system.service.sms`
- **Design Pattern:** SMS Channel Management

### 25. SmsTemplateService
- **Package:** `cn.iocoder.yudao.module.system.service.sms`
- **Design Pattern:** SMS Template Service

### 26. SmsCodeService
- **Package:** `cn.iocoder.yudao.module.system.service.sms`
- **Design Pattern:** SMS Verification Code Service

### 27. SmsLogService
- **Package:** `cn.iocoder.yudao.module.system.service.sms`
- **Design Pattern:** SMS Log Service

### 28. MailAccountService
- **Package:** `cn.iocoder.yudao.module.system.service.mail`
- **Design Pattern:** Mail Account Service

### 29. MailTemplateService
- **Package:** `cn.iocoder.yudao.module.system.service.mail`
- **Design Pattern:** Mail Template Service

### 30. MailLogService
- **Package:** `cn.iocoder.yudao.module.system.service.mail`
- **Design Pattern:** Mail Log Service

### 31. NoticeService
- **Package:** `cn.iocoder.yudao.module.system.service.notice`
- **Design Pattern:** Notice/Announcement Service

### 32. PostService
- **Package:** `cn.iocoder.yudao.module.system.service.dept`
- **Design Pattern:** Post/Position Service

### 33. TenantPackageService
- **Package:** `cn.iocoder.yudao.module.system.service.tenant`
- **Design Pattern:** Tenant Package Service

### 34. MemberService
- **Package:** `cn.iocoder.yudao.module.system.service.member`
- **Design Pattern:** Member Management Service

---

## Design Patterns Found

### 1. Cache Pattern (Most Common)
**Locations:**
- `PermissionServiceImpl` - Heavy use of `@Cacheable` and `@CacheEvict`
  - `getUserRoleIdListByUserIdFromCache()`
  - `getMenuRoleIdListByMenuIdFromCache()`
- `DeptServiceImpl` - `getChildDeptIdListFromCache()`

**Annotations Used:**
- `@Cacheable` - For caching read operations
- `@CacheEvict` - For invalidating cache on updates
- `@Caching` - For multiple cache operations

### 2. Handler Pattern (Strategy-like)
**Locations:**
- `TenantMenuHandler` - Interface for handling tenant menu logic
- `TenantInfoHandler` - Interface for handling tenant info logic

These follow the **Strategy Pattern** - defining a family of algorithms, encapsulating each one, and making them interchangeable.

### 3. Template Method Pattern
**Locations:**
- `SmsSendService` - Has default method `sendBatchSms()` that throws UnsupportedOperationException
- `MailSendService` - Default methods `sendSingleMailToAdmin()` and `sendSingleMailToMember()` that delegate to `sendSingleMail()`
- `AdminUserService` - Multiple default methods like `getUserMap()`

### 4. Factory Pattern
Not directly found in the service layer, but evident in:
- The separation of service interfaces from implementations (e.g., `AdminAuthService` interface -> `AdminAuthServiceImpl` implementation)
- OAuth2 grant handling uses factory-like approach

### 5. Interface-based Service Pattern
Most services follow a consistent pattern:
- Interface (`*Service`) defines the contract
- Implementation (`*ServiceImpl`) provides the logic
- This is a form of **Dependency Injection** pattern

---

## Summary

| Pattern | Frequency | Services |
|---------|-----------|----------|
| Cache | High | PermissionService, DeptService |
| Interface-based | Very High | All 34 services |
| Template Method | Medium | SmsSendService, MailSendService, AdminUserService |
| Handler/Strategy | Low | TenantMenuHandler, TenantInfoHandler |
| Factory | Implicit | OAuth2 services |

The codebase primarily uses:
1. **Spring Cache** (`@Cacheable`, `@CacheEvict`) for performance optimization
2. **Interface-Implementation separation** for testability and DI
3. **Default methods in interfaces** for template-like behavior
4. **Handler interfaces** for extensibility (tenant-specific logic)
