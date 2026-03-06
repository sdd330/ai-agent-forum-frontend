# yudao-module-crm Service Analysis

## Summary

Analyzed **21 Service interfaces** in the yudao-module-crm project.

---

## Service List & Analysis

### 1. Statistics Services (5)

| Service | Class Name | Key Methods | Pattern |
|---------|------------|--------------|---------|
| CrmStatisticsPerformanceService | Interface | getContractCountPerformance, getContractPricePerformance, getReceivablePricePerformance | None identified |
| CrmStatisticsRankService | Interface | getContractPriceRank, getReceivablePriceRank, getContractCountRank, getProductSalesRank, getCustomerCountRank, getContactsCountRank, getFollowCountRank, getFollowCustomerCountRank | None identified |
| CrmStatisticsPortraitService | Interface | getCustomerSummaryByArea, getCustomerSummaryByIndustry, getCustomerSummaryByLevel, getCustomerSummaryBySource | None identified |
| CrmStatisticsFunnelService | Interface | getFunnelSummary, getBusinessSummaryByEndStatus, getBusinessSummaryByDate, getBusinessInversionRateSummaryByDate, getBusinessPageByDate | None identified |
| CrmStatisticsCustomerService | Interface | getCustomerSummaryByDate, getCustomerSummaryByUser, getFollowUpSummaryByDate, getFollowUpSummaryByUser, getPoolSummaryByDate, getPoolSummaryByUser, getCustomerDealCycleByDate | None identified |

### 2. Business Domain Services (6)

| Service | Class Name | Key Methods | Pattern |
|---------|------------|--------------|---------|
| CrmClueService | Interface | createClue, updateClue, deleteClue, getClue, getCluePage, transferClue, transformClue, getFollowClueCount | None identified |
| CrmContractService | Interface | createContract, updateContract, deleteContract, getContract, getContractPage, transferContract, submitContract, getAuditContractCount, getRemindContractCount | None identified |
| CrmContractConfigService | Interface | getContractConfig, saveContractConfig | None identified |
| CrmContactService | Interface | createContact, updateContact, deleteContact, getContact, getContactPage, transferContact, updateOwnerUserIdByCustomerId | None identified |
| CrmContactBusinessService | Interface | createContactBusinessList, createContactBusiness2, deleteContactBusinessList, getContactBusinessListByContactId, getContactBusinessListByBusinessId | None identified |
| CrmFollowUpRecordService | Interface | createFollowUpRecord, deleteFollowUpRecord, getFollowUpRecord, getFollowUpRecordPage, getFollowUpRecordByBiz | None identified |

### 3. Business Management Services (2)

| Service | Class Name | Key Methods | Pattern |
|---------|------------|--------------|---------|
| CrmBusinessService | Interface | createBusiness, updateBusiness, deleteBusiness, getBusiness, getBusinessPage, transferBusiness, updateBusinessStatus, getBusinessStatusName | **Template Method** (getBusinessStatusName default method) |
| CrmBusinessStatusService | Interface | createBusinessStatus, updateBusinessStatus, getBusinessStatusType, getBusinessStatusTypeList, getBusinessStatusListByTypeId, validateBusinessStatus | None identified |

### 4. Receivable Services (2)

| Service | Class Name | Key Methods | Pattern |
|---------|------------|--------------|---------|
| CrmReceivableService | Interface | createReceivable, updateReceivable, deleteReceivable, getReceivable, getReceivablePage, submitReceivable, getAuditReceivableCount | None identified |
| CrmReceivablePlanService | Interface | createReceivablePlan, updateReceivablePlan, deleteReceivablePlan, getReceivablePlan, getReceivablePlanPage, getReceivablePlanRemindCount | None identified |

### 5. Product Services (2)

| Service | Class Name | Key Methods | Pattern |
|---------|------------|--------------|---------|
| CrmProductService | Interface | createProduct, updateProduct, deleteProduct, getProduct, getProductPage, getProductListByStatus, validProductList | None identified |
| CrmProductCategoryService | Interface | createProductCategory, updateProductCategory, deleteProductCategory, getProductCategory, getProductCategoryList | None identified |

### 6. Permission Service (1)

| Service | Class Name | Key Methods | Pattern |
|---------|------------|--------------|---------|
| CrmPermissionService | Interface | createPermission, updatePermission, deletePermission, transferPermission, getPermissionListByBiz, hasPermission | **Strategy-like** (permission level checks via CrmPermissionLevelEnum) |

### 7. Customer Services (3)

| Service | Class Name | Key Methods | Pattern |
|---------|------------|--------------|---------|
| CrmCustomerService | Interface | createCustomer, updateCustomer, deleteCustomer, getCustomer, getCustomerPage, transferCustomer, lockCustomer, importCustomerList, putCustomerPool, receiveCustomer, autoPutCustomerPool | None identified |
| CrmCustomerPoolConfigService | Interface | getCustomerPoolConfig, saveCustomerPoolConfig | None identified |
| CrmCustomerLimitConfigService | Interface | createCustomerLimitConfig, updateCustomerLimitConfig, deleteCustomerLimitConfig, getCustomerLimitConfig, getCustomerLimitConfigPage, getCustomerLimitConfigListByUserId | None identified |

---

## Design Pattern Findings

### ✅ Template Method Pattern
- **CrmBusinessService**: Uses default method `getBusinessStatusName()` with conditional logic for end status handling

### ✅ Strategy-like Pattern (Enum-based)
- **CrmPermissionService**: Uses `CrmPermissionLevelEnum` for permission level checks (OWNER, READ, WRITE)
- **CrmBizTypeEnum**: Uses enum constants with behavior methods (getNameByType, array)
- Uses `CrmBusinessEndStatusEnum` for business status handling

### ❌ Factory Pattern
- Not directly implemented in Service interfaces

### ❌ Cache Pattern
- No explicit @Cacheable, @CacheEvict, or @CachePut annotations found in Service layer

---

## Key Observations

1. **Interface-based Design**: All services follow interface + implementation pattern (Spring standard)
2. **Default Methods**: Java 8 default methods used for utility methods like `getXxxMap()` (e.g., `getContractMap`, `getCustomerMap`)
3. **Data Permission**: Dedicated `CrmPermissionService` handles data access control across all CRM entities
4. **Statistics Module**: Separate statistics services for performance, ranking, portrait, funnel, and customer analysis
5. **Batch Operations**: Many services support batch operations (createPermissionBatch, etc.)

---

## Enums Used (Strategy-like patterns)

| Enum | Purpose |
|------|---------|
| CrmBizTypeEnum | Defines CRM business types (Clue, Customer, Contact, Business, Contract, Product, Receivable) |
| CrmPermissionLevelEnum | Defines permission levels (OWNER, READ, WRITE) |
| CrmBusinessEndStatusEnum | Business end statuses |
| CrmCustomerLevelEnum | Customer levels |
| CrmProductStatusEnum | Product status |
| CrmAuditStatusEnum | Audit status |
