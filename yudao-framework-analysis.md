# Yudao-Framework Analysis Report

## Overview
Analysis of `*Service.java` and `*Handler.java` files in the yudao-framework module. Total files analyzed: 20.

---

## 1. Security Framework

### SecurityFrameworkService.java
- **Path**: `yudao-spring-boot-starter-security`
- **Type**: Service Interface
- **Pattern**: Facade Pattern
- **Key Methods**:
  - `hasPermission(String permission)` - Check permission
  - `hasAnyPermissions(String... permissions)` - Check any permission
  - `hasRole(String role)` - Check role
  - `hasAnyRoles(String... roles)` - Check any role
  - `hasScope(String scope)` - Check scope
  - `hasAnyScopes(String... scope)` - Check any scope
- **Related Patterns**: Security, Authorization

---

## 2. Tenant Framework

### TenantFrameworkService.java
- **Path**: `yudao-spring-boot-starter-biz-tenant`
- **Type**: Service Interface
- **Pattern**: Facade Pattern
- **Key Methods**:
  - `getTenantIds()` - Get all tenant IDs
  - `validTenant(Long id)` - Validate tenant
- **Related Patterns**: Multi-tenancy, Tenant Isolation

---

## 3. Data Permission

### DataPermissionRuleHandler.java
- **Path**: `yudao-spring-boot-starter-biz-data-permission`
- **Type**: Handler (implements `MultiDataPermissionHandler`)
- **Pattern**: Interceptor Pattern, Strategy Pattern
- **Key Methods**:
  - `getSqlSegment(Table table, Expression where, String mappedStatementId)` - Dynamically inject SQL WHERE conditions based on data permission rules
- **Related Patterns**: Interceptor, Data Permission, SQL Injection Prevention
- **Description**: Uses MyBatis Plus Data Permission Plugin to dynamically add WHERE clauses based on user permissions

---

## 4. MyBatis/Database

### DefaultDBFieldHandler.java
- **Path**: `yudao-spring-boot-starter-mybatis`
- **Type**: Handler (implements `MetaObjectHandler`)
- **Pattern**: AOP, Hook Pattern
- **Key Methods**:
  - `insertFill(MetaObject)` - Auto-fill createTime, updateTime, creator, updater
  - `updateFill(MetaObject)` - Auto-fill updateTime, updater
- **Related Patterns**: AOP, Transaction, Auto-fill
- **Description**: Automatically populates common fields (createTime, updateTime, creator, updater) based on current user

### EncryptTypeHandler.java
- **Path**: `yudao-spring-boot-starter-mybatis`
- **Type**: TypeHandler (extends `BaseTypeHandler<String>`)
- **Pattern**: Adapter Pattern, Encryption
- **Key Methods**:
  - `setNonNullParameter()` - Encrypt before database insert
  - `getNullableResult()` - Decrypt after database query
- **Related Patterns**: Security, Encryption, Cache
- **Description**: AES encryption/decryption for sensitive string fields

### StringListTypeHandler.java
- **Type**: TypeHandler (`TypeHandler<List<String>>`)
- **Pattern**: Type Conversion
- **Converts**: CSV string ↔ List<String>

### LongListTypeHandler.java
- **Type**: TypeHandler (`TypeHandler<List<Long>>`)
- **Pattern**: Type Conversion
- **Converts**: CSV string ↔ List<Long>

### IntegerListTypeHandler.java
- **Type**: TypeHandler (`TypeHandler<List<Integer>>`)
- **Pattern**: Type Conversion
- **Converts**: CSV string ↔ List<Integer>

### LongSetTypeHandler.java
- **Type**: TypeHandler (`TypeHandler<Set<Long>>`)
- **Pattern**: Type Conversion
- **Converts**: CSV string ↔ Set<Long>

---

## 5. Web/Response

### GlobalResponseBodyHandler.java
- **Path**: `yudao-spring-boot-starter-web`
- **Type**: Handler (implements `ResponseBodyAdvice`)
- **Pattern**: AOP, Controller Advice
- **Key Methods**:
  - `supports()` - Only intercepts CommonResult return types
  - `beforeBodyWrite()` - Records response for access logging
- **Related Patterns**: AOP, Response Wrapping
- **Description**: AOP handler for recording Controller responses

### GlobalExceptionHandler.java
- **Path**: `yudao-spring-boot-starter-web`
- **Type**: Handler (annotated with `@RestControllerAdvice`)
- **Pattern**: Exception Handler, AOP
- **Key Methods**:
  - `allExceptionHandler()` - Main entry point for all exceptions
  - Various `*ExceptionHandler()` methods for specific exceptions
- **Related Patterns**: AOP, Error Handling, Transaction Rollback
- **Description**: Centralized exception handling, converts exceptions to CommonResult with error codes

---

## 6. Desensitization

### DesensitizationHandler.java (Interface)
- **Path**: `yudao-spring-boot-starter-web`
- **Type**: Base Handler Interface
- **Pattern**: Strategy Pattern
- **Key Methods**:
  - `desensitize(String origin, T annotation)` - Core desensitization method
  - `getDisable(T annotation)` - Check if desensitization is disabled
- **Related Patterns**: Security, Data Masking

### AbstractRegexDesensitizationHandler.java
- **Type**: Abstract Handler
- **Pattern**: Template Method Pattern
- **Key Methods**:
  - `desensitize()` - Regex-based replacement
  - `getRegex()` - Get regex pattern
  - `getReplacer()` - Get replacement string

### DefaultRegexDesensitizationHandler.java
- **Type**: Handler for `@RegexDesensitize`
- **Pattern**: Strategy Pattern

### EmailDesensitizationHandler.java
- **Type**: Handler for `@EmailDesensitize`
- **Pattern**: Strategy Pattern

### AbstractSliderDesensitizationHandler.java
- **Type**: Abstract Handler
- **Pattern**: Template Method Pattern
- **Key Methods**:
  - `desensitize()` - Slider-based desensitization (prefix + suffix keep)
  - `getPrefixKeep()` - Prefix characters to keep
  - `getSuffixKeep()` - Suffix characters to keep

### DefaultDesensitizationHandler.java
- **Type**: Handler for `@SliderDesensitize`
- **Pattern**: Strategy Pattern

### AddressHandler.java (Test)
- **Type**: Test Handler
- **Pattern**: Strategy Pattern

---

## 7. Excel

### SelectSheetWriteHandler.java
- **Path**: `yudao-spring-boot-starter-excel`
- **Type**: Handler (implements `SheetWriteHandler`)
- **Pattern**: Template Method, Excel Processing
- **Key Methods**:
  - `afterSheetCreate()` - Creates dropdown sheets for dictionary-based selection
- **Related Patterns**: Excel, UI Enhancement
- **Description**: Creates hidden dropdown sheets for Excel columns with dictionary or function-based options

---

## 8. WebSocket

### JsonWebSocketMessageHandler.java
- **Path**: `yudao-spring-boot-starter-websocket`
- **Type**: Handler (extends `TextWebSocketHandler`)
- **Pattern**: Router Pattern, Message Dispatcher
- **Key Methods**:
  - `handleTextMessage()` - Routes JSON messages to appropriate listeners
- **Related Patterns**: WebSocket, Tenant Isolation
- **Description**: Routes JSON messages based on `type` field to registered listeners, supports tenant context

---

## Summary of Design Patterns

| Pattern | Files |
|---------|-------|
| **AOP/Interceptor** | GlobalResponseBodyHandler, GlobalExceptionHandler, DefaultDBFieldHandler, DataPermissionRuleHandler |
| **Strategy** | DesensitizationHandlers (Email, Regex, Slider), SecurityFrameworkService |
| **Template Method** | AbstractRegexDesensitizationHandler, AbstractSliderDesensitizationHandler |
| **Facade** | SecurityFrameworkService, TenantFrameworkService |
| **TypeHandler (Adapter)** | EncryptTypeHandler, StringListTypeHandler, LongListTypeHandler, etc. |
| **Router/Dispatcher** | JsonWebSocketMessageHandler |

## Focus Areas

### Interceptor
- `DataPermissionRuleHandler` - SQL-level data filtering
- `DefaultDBFieldHandler` - Auto-fill common fields

### AOP
- `GlobalResponseBodyHandler` - Response recording
- `GlobalExceptionHandler` - Exception handling

### Transaction
- Handled via Spring `@Transactional` at service layer
- `GlobalExceptionHandler` triggers rollback on exceptions

### Cache
- Not directly found in handlers (likely in service layer)

### Security
- `SecurityFrameworkService` - Permission/role checking
- `EncryptTypeHandler` - Field-level encryption
- `DesensitizationHandlers` - Data masking

---

*Generated on: 2026-02-18*
