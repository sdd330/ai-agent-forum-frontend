# Yudao Module-Infra Analysis

## Overview
Analyzed 27 Java files in `yudao-module-infra` (15 Service Interfaces + 13 Service Implementations + 14 Controllers).

---

## Design Patterns Found

### 1. Factory Pattern

#### FileClientFactory & FileClientFactoryImpl
**Location:** `cn.iocoder.yudao.module.infra.framework.file.core.client`

**Purpose:** Creates and manages file storage clients for different storage backends (Local, AWS S3, Aliyun OSS, etc.)

**Key Methods:**
- `getFileClient(Long configId)` - Retrieves client by config ID
- `createOrUpdateFileClient(Long configId, Integer storage, Config config)` - Factory method to create/update clients

**Pattern Type:** Abstract Factory
```java
// Uses reflection to instantiate storage-specific clients
return (AbstractFileClient<Config>) ReflectUtil.newInstance(storageEnum.getClientClass(), configId, config);
```

---

### 2. Template Method Pattern

#### CodegenBuilder
**Location:** `cn.iocoder.yudao.module.infra.service.codegen.inner`

**Purpose:** Builds codegen table and column definitions from database metadata

**Key Methods:**
- `buildTable(TableInfo tableInfo)` - Template method with steps:
  - `CodegenConvert.INSTANCE.convert(tableInfo)` 
  - `initTableDefault(table)`
- `buildColumns(Long tableId, List<TableField> tableFields)` - Template method:
  - Convert fields
  - Loop through columns and call:
    - `processColumnOperation(column)`
    - `processColumnUI(column)` 
    - `processColumnExample(column)`

**Pattern Type:** Template Method - defines skeleton, lets subclasses override specific steps

#### CodegenEngine
**Location:** `cn.iocoder.yudao.module.infra.service.codegen.inner`

**Purpose:** Template-based code generation engine using Velocity

**Key Methods:**
- `execute(DbType dbType, CodegenTableDO table, columns, subTables, subColumnsList)` - Main template method
- `globalBindingMap` - Global template variables

---

### 3. Facade Pattern

#### Controllers (14 total)

**All Controllers follow the Facade pattern - they provide a unified interface to complex service layers:**

| Controller | Service Layer |
|-----------|---------------|
| `CodegenController` | `CodegenService` |
| `FileController` | `FileService` |
| `FileConfigController` | `FileConfigService` |
| `ConfigController` | `ConfigService` |
| `DataSourceConfigController` | `DataSourceConfigService` |
| `ApiAccessLogController` | `ApiAccessLogService` |
| `ApiErrorLogController` | `ApiErrorLogService` |
| `RedisController` | - (direct Redis ops) |
| `AppFileController` | `FileService` |

**Example - FileController:**
```java
@Resource
private FileService fileService;

// Unified interface methods
uploadFile() -> fileService.createFile()
getFile() -> fileService.getFile()  
deleteFile() -> fileService.deleteFile()
getFilePage() -> fileService.getFilePage()
```

---

## Key Services Analysis

### Service Interfaces (15)

| Service | Key Methods | Pattern |
|---------|-------------|---------|
| `CodegenService` | `createCodegenList`, `updateCodegen`, `generationCodes` | Interface |
| `FileService` | `createFile`, `getFile`, `deleteFile`, `presignPutUrl` | Interface |
| `FileConfigService` | `createFileConfig`, `getFileClient`, `getMasterFileClient` | Interface |
| `ConfigService` | `createConfig`, `updateConfig`, `getConfigByKey` | Interface |
| `DataSourceConfigService` | `getDataSourceConfig`, `testDataSource` | Interface |
| `DatabaseTableService` | `getTableList`, `getTable` | Interface |
| `ApiAccessLogService` | `createAccessLog`, `getAccessLogPage` | Interface |
| `ApiErrorLogService` | `createErrorLog`, `getErrorLogPage` | Interface |

### Service Implementations

| Implementation | Extends/Implements | Key Features |
|---------------|-------------------|--------------|
| `CodegenServiceImpl` | `CodegenService` | Uses `CodegenBuilder`, `CodegenEngine` |
| `FileServiceImpl` | `FileService` | Uses `FileClient` for storage |
| `FileConfigServiceImpl` | `FileConfigService` | Uses `LoadingCache` for client caching |
| `ConfigServiceImpl` | `ConfigService` | Standard CRUD |
| `DatabaseTableServiceImpl` | `DatabaseTableService` | Uses MyBatis Plus Generator |

---

## Summary

- **Factory Pattern**: File storage client creation (FileClientFactory)
- **Template Method Pattern**: Code generation (CodegenBuilder, CodegenEngine)  
- **Facade Pattern**: All REST Controllers provide unified access to service layer
- **Other Patterns Observed**:
  - **Repository Pattern**: Service + Mapper pattern for data access
  - **Strategy Pattern**: Different file storage strategies via FileStorageEnum

---

*Generated: 2026-02-18*
