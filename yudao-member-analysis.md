# yudao-module-member Service Analysis

## Summary
Analyzed **12 Service interfaces** and their implementations in the yudao-module-member module.

---

## Service Interfaces Overview

### 1. MemberConfigService
- **File:** `service/config/MemberConfigService.java`
- **Design Pattern:** Simple CRUD (no specific pattern detected)
- **Key Methods:**
  - `saveConfig(MemberConfigSaveReqVO)` - Save/update member configuration
  - `getConfig()` - Get current member configuration

---

### 2. MemberAuthService
- **File:** `service/auth/MemberAuthService.java`
- **Design Pattern:** Strategy Pattern (multiple login methods)
- **Key Methods:**
  - `login(AppAuthLoginReqVO)` - Phone + password login
  - `smsLogin(AppAuthSmsLoginReqVO)` - Phone + SMS code login
  - `socialLogin(AppAuthSocialLoginReqVO)` - Social login (OAuth)
  - `weixinMiniAppLogin(AppAuthWeixinMiniAppLoginReqVO)` - WeChat mini-program login
  - `getSocialAuthorizeUrl()` - Get social auth URL
  - `sendSmsCode()` / `validateSmsCode()` - SMS verification
  - `refreshToken()` - Refresh access token

---

### 3. MemberGroupService
- **File:** `service/group/MemberGroupService.java`
- **Design Pattern:** Template Method (default method)
- **Key Methods:**
  - `createGroup()` - Create user group
  - `updateGroup()` / `deleteGroup()` - Modify group
  - `getGroup(id)` - Get single group
  - `getGroupList(ids)` - Get multiple groups
  - `getGroupPage()` - Paginated query
  - `getGroupListByStatus(status)` - Filter by status
  - `getEnableGroupList()` **Template Method** - Default impl returning enabled groups

---

### 4. MemberPointRecordService
- **File:** `service/point/MemberPointRecordService.java`
- **Design Pattern:** Simple CRUD (no specific pattern detected)
- **Key Methods:**
  - `getPointRecordPage(MemberPointRecordPageReqVO)` - Admin: paginated point records
  - `getPointRecordPage(userId, AppMemberPointRecordPageReqVO)` - User: paginated point records
  - `createPointRecord()` - Create point transaction record

---

### 5. MemberUserService
- **File:** `service/user/MemberUserService.java`
- **Design Pattern:** Simple Service with dependency injection
- **Key Methods:**
  - `getUserByMobile(mobile)` / `getUser(id)` / `getUserList(ids)` - Query users
  - `createUser()` / `createUserIfAbsent()` - User registration
  - `updateUser()` - Update user info (admin/member)
  - `updateUserMobile()` - Change phone number
  - `updateUserPassword()` / `resetUserPassword()` - Password management
  - `isPasswordMatch()` - Password validation
  - `updateUserLevel()` - Update level and experience
  - `updateUserPoint()` - Update points

---

### 6. MemberSignInConfigService
- **File:** `service/signin/MemberSignInConfigService.java`
- **Design Pattern:** Simple CRUD (no specific pattern detected)
- **Key Methods:**
  - `createSignInConfig()` - Create sign-in rule
  - `updateSignInConfig()` / `deleteSignInConfig()` - Modify rule
  - `getSignInConfig(id)` - Get single rule
  - `getSignInConfigList()` - List all rules
  - `getSignInConfigList(status)` - Filter by status

---

### 7. MemberSignInRecordService
- **File:** `service/signin/MemberSignInRecordService.java`
- **Design Pattern:** Simple Service (no specific pattern detected)
- **Key Methods:**
  - `getSignInRecordPage(MemberSignInRecordPageReqVO)` - Admin: paginated records
  - `getSignRecordPage(userId, PageParam)` - User: paginated records
  - `createSignRecord(userId)` - Create sign-in record
  - `getSignInRecordSummary(userId)` - Get user sign-in statistics

---

### 8. AddressService
- **File:** `service/address/AddressService.java`
- **Design Pattern:** Simple CRUD (no specific pattern detected)
- **Key Methods:**
  - `createAddress(userId, AppAddressCreateReqVO)` - Create address
  - `updateAddress()` / `deleteAddress()` - Modify address
  - `getAddress(userId, id)` - Get single address
  - `getAddressList(userId)` - List user addresses
  - `getDefaultUserAddress(userId)` - Get default address

---

### 9. MemberLevelRecordService
- **File:** `service/level/MemberLevelRecordService.java`
- **Design Pattern:** Simple CRUD (no specific pattern detected)
- **Key Methods:**
  - `getLevelRecord(id)` - Get single record
  - `getLevelRecordPage(PageReqVO)` - Paginated records
  - `createLevelRecord(levelRecord)` - Create level change record

---

### 10. MemberLevelService
- **File:** `service/level/MemberLevelService.java`
- **Design Pattern:** Template Method (default method)
- **Key Methods:**
  - `createLevel()` / `updateLevel()` / `deleteLevel()` - CRUD operations
  - `getLevel(id)` / `getLevelList(ids)` / `getLevelList(listReqVO)` - Query levels
  - `getLevelListByStatus(status)` - Filter by status
  - `getEnableLevelList()` **Template Method** - Default impl returning enabled levels
  - `updateUserLevel(updateReqVO)` - Change user's level
  - `addExperience()` - Add experience points to user

---

### 11. MemberExperienceRecordService
- **File:** `service/level/MemberExperienceRecordService.java`
- **Design Pattern:** Simple Service (no specific pattern detected)
- **Key Methods:**
  - `getExperienceRecord(id)` - Get single record
  - `getExperienceRecordPage(PageReqVO)` - Admin: paginated records
  - `getExperienceRecordPage(userId, PageParam)` - User: paginated records
  - `createExperienceRecord()` - Create experience change record

---

### 12. MemberTagService
- **File:** `service/tag/MemberTagService.java`
- **Design Pattern:** Simple CRUD (no specific pattern detected)
- **Key Methods:**
  - `createTag()` / `updateTag()` / `deleteTag()` - CRUD operations
  - `getTag(id)` / `getTagList(ids)` / `getTagList()` - Query tags
  - `getTagPage(PageReqVO)` - Paginated query

---

## Design Patterns Summary

| Pattern | Services |
|---------|----------|
| **Template Method** | MemberGroupService, MemberLevelService (via default `getEnableGroupList()` / `getEnableLevelList()` methods) |
| **Strategy** | MemberAuthService (multiple login strategies: password, SMS, social, WeChat mini-program) |
| **Cache** | **Not detected** in Service interfaces - likely handled at Controller/Cache layer |

### Notes:
- **No explicit @Cache annotations** found in Service layer
- **No explicit Strategy interface implementations** (e.g., no `LoginStrategy` interface) - the Strategy pattern is implemented through method overloading rather than separate strategy classes
- **Template Method** is used via Java 8 `default` methods in interfaces
- All services follow **standard Spring Service interface + implementation pattern**

---

## File Locations
All Service interfaces are located in:
```
yudao-module-member/yudao-module-member-server/src/main/java/cn/iocoder/yudao/module/member/service/
```
