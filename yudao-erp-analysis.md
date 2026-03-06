# Yudao ERP Module - Service Analysis

## Overview
Analysis of **23 Service interfaces** in `yudao-module-erp` focusing on design patterns: Cache, Template Method, Strategy.

> **Note:** These are interface definitions. Design patterns like Cache, Template Method, Strategy are typically implemented in the concrete Service implementation classes, not in the interfaces.

---

## 1. Statistics Services

### ErpPurchaseStatisticsService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.statistics` |
| **Design Pattern** | Simple Interface (Strategy pattern possible in impl) |
| **Key Methods** | `getPurchasePrice(beginTime, endTime)` |

### ErpSaleStatisticsService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.statistics` |
| **Design Pattern** | Simple Interface |
| **Key Methods** | `getSalePrice(beginTime, endTime)` |

---

## 2. Sale Services

### ErpCustomerService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.sale` |
| **Design Pattern** | CRUD Interface + Default Methods (Template Method potential) |
| **Key Methods** | `createCustomer`, `updateCustomer`, `deleteCustomer`, `getCustomer`, `validateCustomer`, `getCustomerList`, `getCustomerMap`, `getCustomerPage`, `getCustomerListByStatus` |

### ErpSaleReturnService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.sale` |
| **Design Pattern** | CRUD + State Management Interface |
| **Key Methods** | `createSaleReturn`, `updateSaleReturn`, `updateSaleReturnStatus`, `updateSaleReturnRefundPrice`, `deleteSaleReturn`, `getSaleReturn`, `validateSaleReturn`, `getSaleReturnPage`, `getSaleReturnItemListByReturnId`, `getSaleReturnItemListByReturnIds` |

### ErpSaleOrderService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.sale` |
| **Design Pattern** | CRUD + State Management + Quantity Tracking |
| **Key Methods** | `createSaleOrder`, `updateSaleOrder`, `updateSaleOrderStatus`, `updateSaleOrderOutCount`, `updateSaleOrderReturnCount`, `deleteSaleOrder`, `getSaleOrder`, `validateSaleOrder`, `getSaleOrderPage`, `getSaleOrderItemListByOrderId`, `getSaleOrderItemListByOrderIds` |

### ErpSaleOutService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.sale` |
| **Design Pattern** | CRUD + State Management + Financial Tracking |
| **Key Methods** | `createSaleOut`, `updateSaleOut`, `updateSaleOutStatus`, `updateSaleInReceiptPrice`, `deleteSaleOut`, `getSaleOut`, `validateSaleOut`, `getSaleOutPage`, `getSaleOutItemListByOutId`, `getSaleOutItemListByOutIds` |

---

## 3. Product Services

### ErpProductUnitService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.product` |
| **Design Pattern** | CRUD Interface + Default Methods |
| **Key Methods** | `createProductUnit`, `updateProductUnit`, `deleteProductUnit`, `getProductUnit`, `getProductUnitPage`, `getProductUnitListByStatus`, `getProductUnitList`, `getProductUnitMap` |

### ErpProductCategoryService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.product` |
| **Design Pattern** | CRUD Interface + Default Methods |
| **Key Methods** | `createProductCategory`, `updateProductCategory`, `deleteProductCategory`, `getProductCategory`, `getProductCategoryList`, `getProductCategoryMap` |

### ErpProductService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.product` |
| **Design Pattern** | CRUD + Validation + Default Methods (Cache-friendly) |
| **Key Methods** | `createProduct`, `updateProduct`, `deleteProduct`, `validProductList`, `getProduct`, `getProductVOListByStatus`, `getProductVOList`, `getProductVOMap`, `getProductVOPage`, `getProductCountByCategoryId`, `getProductCountByUnitId` |

---

## 4. Purchase Services

### ErpPurchaseInService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.purchase` |
| **Design Pattern** | CRUD + State Management + Financial Tracking |
| **Key Methods** | `createPurchaseIn`, `updatePurchaseIn`, `updatePurchaseInStatus`, `updatePurchaseInPaymentPrice`, `deletePurchaseIn`, `getPurchaseIn`, `validatePurchaseIn`, `getPurchaseInPage`, `getPurchaseInItemListByInId`, `getPurchaseInItemListByInIds` |

### ErpPurchaseReturnService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.purchase` |
| **Design Pattern** | CRUD + State Management + Refund Tracking |
| **Key Methods** | `createPurchaseReturn`, `updatePurchaseReturn`, `updatePurchaseReturnStatus`, `updatePurchaseReturnRefundPrice`, `deletePurchaseReturn`, `getPurchaseReturn`, `validatePurchaseReturn`, `getPurchaseReturnPage`, `getPurchaseReturnItemListByReturnId`, `getPurchaseReturnItemListByReturnIds` |

### ErpPurchaseOrderService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.purchase` |
| **Design Pattern** | CRUD + State Management + Quantity Tracking |
| **Key Methods** | `createPurchaseOrder`, `updatePurchaseOrder`, `updatePurchaseOrderStatus`, `updatePurchaseOrderInCount`, `updatePurchaseOrderReturnCount`, `deletePurchaseOrder`, `getPurchaseOrder`, `validatePurchaseOrder`, `getPurchaseOrderPage`, `getPurchaseOrderItemListByOrderId`, `getPurchaseOrderItemListByOrderIds` |

### ErpSupplierService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.purchase` |
| **Design Pattern** | CRUD Interface + Default Methods |
| **Key Methods** | `createSupplier`, `updateSupplier`, `deleteSupplier`, `getSupplier`, `validateSupplier`, `getSupplierList`, `getSupplierMap`, `getSupplierPage`, `getSupplierListByStatus` |

---

## 5. Finance Services

### ErpFinancePaymentService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.finance` |
| **Design Pattern** | CRUD + State Management |
| **Key Methods** | `createFinancePayment`, `updateFinancePayment`, `updateFinancePaymentStatus`, `deleteFinancePayment`, `getFinancePayment`, `getFinancePaymentPage`, `getFinancePaymentItemListByPaymentId`, `getFinancePaymentItemListByPaymentIds` |

### ErpAccountService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.finance` |
| **Design Pattern** | CRUD Interface + Default Methods |
| **Key Methods** | `createAccount`, `updateAccount`, `updateAccountDefaultStatus`, `deleteAccount`, `getAccount`, `validateAccount`, `getAccountListByStatus`, `getAccountList`, `getAccountMap`, `getAccountPage` |

### ErpFinanceReceiptService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.finance` |
| **Design Pattern** | CRUD + State Management |
| **Key Methods** | `createFinanceReceipt`, `updateFinanceReceipt`, `updateFinanceReceiptStatus`, `deleteFinanceReceipt`, `getFinanceReceipt`, `getFinanceReceiptPage`, `getFinanceReceiptItemListByReceiptId`, `getFinanceReceiptItemListByReceiptIds` |

---

## 6. Stock Services

### ErpStockService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.stock` |
| **Design Pattern** | Query + Increment Update (Strategy for different stock calculations) |
| **Key Methods** | `getStock(id)`, `getStock(productId, warehouseId)`, `getStockCount`, `getStockPage`, `updateStockCountIncrement` |

### ErpWarehouseService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.stock` |
| **Design Pattern** | CRUD Interface + Default Methods |
| **Key Methods** | `createWarehouse`, `updateWarehouse`, `updateWarehouseDefaultStatus`, `deleteWarehouse`, `getWarehouse`, `validWarehouseList`, `getWarehouseListByStatus`, `getWarehouseList`, `getWarehouseMap`, `getWarehousePage` |

### ErpStockCheckService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.stock` |
| **Design Pattern** | CRUD + State Management |
| **Key Methods** | `createStockCheck`, `updateStockCheck`, `updateStockCheckStatus`, `deleteStockCheck`, `getStockCheck`, `getStockCheckPage`, `getStockCheckItemListByCheckId`, `getStockCheckItemListByCheckIds` |

### ErpStockOutService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.stock` |
| **Design Pattern** | CRUD + State Management |
| **Key Methods** | `createStockOut`, `updateStockOut`, `updateStockOutStatus`, `deleteStockOut`, `getStockOut`, `getStockOutPage`, `getStockOutItemListByOutId`, `getStockOutItemListByOutIds` |

### ErpStockMoveService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.stock` |
| **Design Pattern** | CRUD + State Management |
| **Key Methods** | `createStockMove`, `updateStockMove`, `updateStockMoveStatus`, `deleteStockMove`, `getStockMove`, `getStockMovePage`, `getStockMoveItemListByMoveId`, `getStockMoveItemListByMoveIds` |

### ErpStockInService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.stock` |
| **Design Pattern** | CRUD + State Management |
| **Key Methods** | `createStockIn`, `updateStockIn`, `updateStockInStatus`, `deleteStockIn`, `getStockIn`, `getStockInPage`, `getStockInItemListByInId`, `getStockInItemListByInIds` |

### ErpStockRecordService
| Property | Value |
|----------|-------|
| **Package** | `cn.iocoder.yudao.module.erp.service.stock` |
| **Design Pattern** | Query + Create (Audit/Log pattern) |
| **Key Methods** | `getStockRecord`, `getStockRecordPage`, `createStockRecord` |

---

## Design Pattern Summary

| Pattern | Found In | Notes |
|---------|----------|-------|
| **Default Methods (Template Method)** | ErpCustomerService, ErpProductUnitService, ErpProductCategoryService, ErpSupplierService, ErpAccountService, ErpWarehouseService | `getXxxMap()` methods use `default` keyword |
| **Strategy** | ErpStockService | `updateStockCountIncrement()` could use different strategies for stock calculation |
| **CRUD Interface** | All 23 services | Standard create/read/update/delete operations |
| **State Management** | Transactional services (Sale, Purchase, Stock) | `updateXxxStatus()` methods |
| **Cache-friendly** | ErpProductService, ErpCustomerService, ErpSupplierService | `getXxxMap()` and `getXxxListByStatus()` suggest caching in implementations |

---

## Conclusion

The 23 Service interfaces follow a **consistent CRUD pattern** with:
- Standard create/update/delete/read methods
- Pagination support via `PageResult`
- Item list queries for one-to-many relationships
- Status update methods for workflow management
- Default methods (Template Method pattern) in master data services

**Design patterns (Cache, Template Method, Strategy) would be implemented in the concrete Service implementation classes**, not visible in these interface definitions.
