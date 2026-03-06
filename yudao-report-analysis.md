# yudao-module-report Service Analysis

## Summary

Analyzed **6 Service files** (2 interfaces + 4 implementations) in yudao-module-report.

---

## 1. GoViewDataService

### Interface
- **File**: `service/goview/GoViewDataService.java`
- **Pattern**: None (simple interface)
- **Key Methods**:
  - `getDataBySQL(String sql)` - Execute SQL query and return data

### Implementation
- **File**: `service/goview/GoViewDataServiceImpl.java`
- **Pattern**: Standard Service (no Template/Strategy)
- **Key Methods**:
  - `getDataBySQL(String sql)` - Uses JdbcTemplate to execute SQL, parse SqlRowSet into GoViewDataRespVO
- **Notes**: Uses JdbcTemplate for dynamic SQL execution. Comment notes potential for ClickHouse optimization.

---

## 2. GoViewProjectService

### Interface
- **File**: `service/goview/GoViewProjectService.java`
- **Pattern**: None (simple interface)
- **Key Methods**:
  - `createProject(GoViewProjectCreateReqVO)` - Create new project
  - `updateProject(GoViewProjectUpdateReqVO)` - Update existing project
  - `deleteProject(Long id)` - Delete project by ID
  - `getProject(Long id)` - Get project by ID
  - `getMyProjectPage(PageParam, Long userId)` - Get user's projects with pagination

### Implementation
- **File**: `service/goview/GoViewProjectServiceImpl.java`
- **Pattern**: Standard CRUD Service
- **Key Methods**: Same as interface + `validateProjectExists(Long id)` - private validation method
- **Notes**: Uses GoViewProjectMapper for DB operations, validates existence before update/delete

---

## 3. JmReportTokenServiceImpl

- **File**: `framework/jmreport/core/service/JmReportTokenServiceImpl.java`
- **Pattern**: **Adapter Pattern** (implements `JmReportTokenServiceI` to integrate with Yudao's security)
- **Key Methods**:
  - `verifyToken(String token)` - Verify JWT token
  - `getUsername(String token)` - Get user ID from token
  - `getRoles(String token)` - Get user roles (maps to "admin" for SUPER_ADMIN)
  - `getPermissions(String token)` - Get permissions for JmReport
  - `customApiHeader()` - Transfer token between JmReport and Yudao systems
  - `getTenantId()` - Get tenant ID for multi-tenancy
  - `buildLoginUserByToken(String token)` - Private method to build LoginUser from OAuth2 token

---

## 4. JmOnlDragExternalServiceImpl

- **File**: `framework/jmreport/core/service/JmOnlDragExternalServiceImpl.java`
- **Pattern**: **Adapter Pattern** (implements `IOnlDragExternalService` for JmReport integration)
- **Key Methods**:
  - `getManyDictItems(List<String>, List<JSONObject>)` - Batch get dictionary items
  - `getDictItems(String dictCode)` - Get dictionary by code
  - `getTableDictItems(String table, String text, String code)` - Get table dictionary
  - `getCategoryTreeDictItems(List<String>)` - Get category tree
  - `getUserDictItems(List<String>)` - Get user dictionaries
  - `getDeptsDictItems(List<String>)` - Get department dictionaries
  - `addLog(DragLogDTO)` / `addLog(String, int, int)` - Logging methods

---

## Design Pattern Summary

| Service | Pattern | Notes |
|---------|---------|-------|
| GoViewDataService | None | Simple JDBC query service |
| GoViewProjectService | None | Standard CRUD service |
| JmReportTokenServiceImpl | **Adapter** | Adapts JmReport to Yudao's OAuth2 security |
| JmOnlDragExternalServiceImpl | **Adapter** | Adapts JmReport dict/logging to Yudao |

### Template Method / Strategy Patterns
**Not found** in this module. The services are primarily:
- Standard CRUD repositories using MyBatis
- Integration adapters for third-party JmReport/GoView frameworks

The Adapter pattern is used to integrate external report frameworks (JmReport) with Yudao's security and permission systems.
