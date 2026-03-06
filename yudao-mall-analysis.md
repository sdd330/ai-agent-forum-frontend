# yudao-module-mall Service Analysis

> Analysis of 51 Service interfaces in yudao-module-mall (842 Java files)

## Summary

The yudao-module-mall module follows a standard **Spring Service Layer** pattern with:
- **Interface-based design** (all Services are interfaces)
- **CQRS-like separation** (QueryService vs UpdateService for orders)
- **Strategy Pattern** for promotion activities (bargain, combination, seckill, etc.)
- **Factory Pattern** indirectly through service factory methods
- **Cache** patterns through @Async and validation methods
- **Facade** through aggregation services

---

## Product Module (9 Services)

### 1. ProductCategoryService
- **Package**: `cn.iocoder.yudao.module.product.service.category`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createCategory()`, `updateCategory()`, `deleteCategory()`
  - `getCategory()`, `getCategoryList()`, `getCategoryPage()`
  - `validateCategory()`, `getCategoryLevel()`
  - `getEnableCategoryList()`
- **Design Notes**: Hierarchical category management with validation

### 2. ProductPropertyService
- **Package**: `cn.iocoder.yudao.module.product.service.property`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createProperty()`, `updateProperty()`, `deleteProperty()`
  - `getProperty()`, `getPropertyPage()`, `getPropertyList()`

### 3. ProductPropertyValueService
- **Package**: `cn.iocoder.yudao.module.product.service.property`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createPropertyValue()`, `updatePropertyValue()`, `deletePropertyValue()`
  - `getPropertyValue()`, `getPropertyValueListByPropertyId()`

### 4. ProductCommentService
- **Package**: `cn.iocoder.yudao.module.product.service.comment`
- **Pattern**: Standard CRUD Service with @Validated
- **Key Methods**:
  - `createComment()` (Admin & Member variants)
  - `replyComment()`, `updateCommentVisible()`
  - `getCommentPage()` (Admin & App variants)

### 5. ProductBrandService
- **Package**: `cn.iocoder.yudao.module.product.service.brand`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createBrand()`, `updateBrand()`, `deleteBrand()`
  - `getBrand()`, `getBrandPage()`, `getBrandList()`
  - `validateProductBrand()`

### 6. ProductFavoriteService
- **Package**: `cn.iocoder.yudao.module.product.service.favorite`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createFavorite()`, `deleteFavorite()`
  - `getFavoritePage()`, `getFavorite()`, `getFavoriteCount()`

### 7. ProductSpuService
- **Package**: `cn.iocoder.yudao.module.product.service.spu`
- **Pattern**: Standard CRUD Service with @Async
- **Key Methods**:
  - `createSpu()`, `updateSpu()`, `deleteSpu()`
  - `getSpu()`, `getSpuList()`, `getSpuPage()`
  - `updateSpuStock()`, `updateSpuStatus()`
  - `updateBrowseCount()` @Async
  - `validateSpuList()`

### 8. ProductBrowseHistoryService
- **Package**: `cn.iocoder.yudao.module.product.service.history`
- **Pattern**: Standard Service with @Async
- **Key Methods**:
  - `createBrowseHistory()` @Async
  - `hideUserBrowseHistory()`
  - `getBrowseHistoryPage()`

### 9. ProductSkuService
- **Package**: `cn.iocoder.yudao.module.product.service.sku`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createSkuList()`, `updateSkuList()`, `deleteSku()`
  - `getSku()`, `getSkuListBySpuId()`
  - `updateSkuStock()`, `validateSkuList()`

---

## Statistics Module (8 Services)

### 10. ApiAccessLogStatisticsService
- **Package**: `cn.iocoder.yudao.module.statistics.service.infra`
- **Pattern**: Facade/Statistics Aggregation
- **Key Methods**:
  - `getUserCount()` - active users in time range
  - `getIpCount()` - unique visitors

### 11. TradeOrderStatisticsService
- **Package**: `cn.iocoder.yudao.module.statistics.service.trade`
- **Pattern**: Facade/Statistics
- **Key Methods**:
  - `getOrderSummary()`, `getOrderComparison()`
  - `getOrderUserCount()`, `getPayUserCount()`
  - `getOrderPayPrice()`, `getOrderCountTrendComparison()`

### 12. BrokerageStatisticsService
- **Package**: `cn.iocoder.yudao.module.statistics.service.trade`
- **Pattern**: Facade/Statistics
- **Key Methods**:
  - `getBrokerageSettlementPriceSummary()`
  - `getWithdrawCountByStatus()`

### 13. TradeStatisticsService
- **Package**: `cn.iocoder.yudao.module.statistics.service.trade`
- **Pattern**: Facade/Statistics
- **Key Methods**:
  - `getTradeStatisticsAnalyse()`, `getExpensePrice()`
  - `statisticsTrade()`, `getTradeSummaryByDays()`

### 14. AfterSaleStatisticsService
- **Package**: `cn.iocoder.yudao.module.statistics.service.trade`
- **Pattern**: Facade/Statistics
- **Key Methods**:
  - `getAfterSaleSummary()`, `getCountByStatus()`

### 15. MemberStatisticsService
- **Package**: `cn.iocoder.yudao.module.statistics.service.member`
- **Pattern**: Facade/Statistics
- **Key Methods**:
  - `getMemberSummary()`, `getMemberAnalyseComparisonData()`
  - `getMemberAreaStatisticsList()`, `getMemberSexStatisticsList()`
  - `getMemberTerminalStatisticsList()`, `getUserCountComparison()`

### 16. PayWalletStatisticsService
- **Package**: `cn.iocoder.yudao.module.statistics.service.pay`
- **Pattern**: Facade/Statistics
- **Key Methods**:
  - `getWalletSummary()`, `getUserRechargeSummary()`
  - `getRechargePriceSummary()`

### 17. ProductStatisticsService
- **Package**: `cn.iocoder.yudao.module.statistics.service.product`
- **Pattern**: Facade/Statistics
- **Key Methods**:
  - `getProductStatisticsRankPage()`, `getProductStatisticsAnalyse()`
  - `statisticsProduct()`

---

## Trade Module (16 Services)

### 18. TradeOrderQueryService (CQRS - Read)
- **Package**: `cn.iocoder.yudao.module.trade.service.order`
- **Pattern**: CQRS (Query Side)
- **Key Methods**:
  - `getOrder()`, `getOrderList()`, `getOrderPage()`
  - `getOrderSummary()`, `getOrderCount()`
  - `getExpressTrackList()`, `getOrderItem()`
  - `getActivityProductCount()`

### 19. TradeOrderUpdateService (CQRS - Write)
- **Package**: `cn.iocoder.yudao.module.trade.service.order`
- **Pattern**: CQRS (Command Side) + Template Method
- **Key Methods**:
  - `settlementOrder()`, `createOrder()`
  - `updateOrderPaid()`, `deliveryOrder()`, `receiveOrderByMember()`
  - `cancelOrderByMember()`, `deleteOrder()`
  - `updateOrderRemark()`, `updateOrderPrice()`, `updateOrderAddress()`
  - `pickUpOrderByAdmin()`, `createOrderItemCommentByMember()`
  - `updateOrderCombinationInfo()`, `cancelPaidOrder()`

### 20. TradeOrderLogService
- **Package**: `cn.iocoder.yudao.module.trade.service.order`
- **Pattern**: Template Method (via @Async)
- **Key Methods**:
  - `createOrderLog()` @Async
  - `getOrderLogListByOrderId()`

### 21. BrokerageRecordService
- **Package**: `cn.iocoder.yudao.module.trade.service.brokerage`
- **Pattern**: Strategy/Factory for commission calculation
- **Key Methods**:
  - `addBrokerage()` (multi-level & single)
  - `reduceBrokerage()`, `cancelBrokerage()`, `unfreezeRecord()`
  - `getUserBrokerageSummaryListByUserId()`
  - `calculateProductBrokeragePrice()`

### 22. BrokerageUserService
- **Package**: `cn.iocoder.yudao.module.trade.service.brokerage`
- **Pattern**: Standard CRUD + Factory
- **Key Methods**:
  - `getBrokerageUser()`, `getBrokerageUserPage()`
  - `getOrCreateBrokerageUser()`, `bindBrokerageUser()`
  - `updateUserPrice()`, `updateUserFrozenPrice()`
  - `getBrokerageUserCountByBindUserId()`

### 23. BrokerageWithdrawService
- **Package**: `cn.iocoder.yudao.module.trade.service.brokerage`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `auditBrokerageWithdraw()`
  - `createBrokerageWithdraw()`
  - `getBrokerageWithdraw()`, `getBrokerageWithdrawPage()`
  - `getWithdrawSummaryListByUserId()`

### 24. TradeConfigService
- **Package**: `cn.iocoder.yudao.module.trade.service.config`
- **Pattern**: Facade (Singleton config)
- **Key Methods**:
  - `saveTradeConfig()`, `getTradeConfig()`

### 25. AfterSaleLogService
- **Package**: `cn.iocoder.yudao.module.trade.service.aftersale`
- **Pattern**: Standard Service
- **Key Methods**:
  - `createAfterSaleLog()`, `getAfterSaleLogList()`

### 26. AfterSaleService
- **Package**: `cn.iocoder.yudao.module.trade.service.aftersale`
- **Pattern**: State Machine Pattern
- **Key Methods**:
  - `createAfterSale()`, `agreeAfterSale()`, `disagreeAfterSale()`
  - `deliveryAfterSale()`, `receiveAfterSale()`, `refuseAfterSale()`
  - `refundAfterSale()`, `cancelAfterSale()`

### 27. TradeMessageService
- **Package**: `cn.iocoder.yudao.module.trade.service.message`
- **Pattern**: Facade (Message sending)
- **Key Methods**:
  - `sendMessageWhenDeliveryOrder()`

### 28. TradePriceService
- **Package**: `cn.iocoder.yudao.module.trade.service.price`
- **Pattern**: Strategy Pattern (Price Calculation)
- **Key Methods**:
  - `calculateOrderPrice()` - complex order pricing
  - `calculateProductPrice()` - product list pricing

### 29. CartService
- **Package**: `cn.iocoder.yudao.module.trade.service.cart`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `addCart()`, `updateCartCount()`, `updateCartSelected()`
  - `resetCart()`, `deleteCart()`
  - `getCartCount()`, `getCartList()`

### 30. DeliveryExpressService
- **Package**: `cn.iocoder.yudao.module.trade.service.delivery`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createDeliveryExpress()`, `updateDeliveryExpress()`, `deleteDeliveryExpress()`
  - `getDeliveryExpress()`, `validateDeliveryExpress()`
  - `getDeliveryExpressPage()`, `getDeliveryExpressListByStatus()`

### 31. DeliveryPickUpStoreService
- **Package**: `cn.iocoder.yudao.module.trade.service.delivery`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createDeliveryPickUpStore()`, `updateDeliveryPickUpStore()`
  - `getDeliveryPickUpStore()`, `getDeliveryPickUpStorePage()`
  - `bindDeliveryPickUpStore()`

### 32. DeliveryExpressTemplateService
- **Package**: `cn.iocoder.yudao.module.trade.service.delivery`
- **Pattern**: Standard CRUD + Strategy (Area-based matching)
- **Key Methods**:
  - `createDeliveryExpressTemplate()`, `updateDeliveryExpressTemplate()`
  - `getDeliveryExpressTemplate()`, `validateDeliveryExpressTemplate()`
  - `getExpressTemplateMapByIdsAndArea()`

### 33. TradeConfigService
- **Package**: `cn.iocoder.yudao.module.trade.service.config`
- **Pattern**: Facade (Singleton)
- **Key Methods**: `saveTradeConfig()`, `getTradeConfig()`

---

## Promotion Module (18 Services)

### 34. BargainActivityService
- **Package**: `cn.iocoder.yudao.module.promotion.service.bargain`
- **Pattern**: Strategy Pattern (Promotion Activity)
- **Key Methods**:
  - `createBargainActivity()`, `updateBargainActivity()`, `deleteBargainActivity()`
  - `closeBargainActivity()`, `validateBargainActivityCanJoin()`
  - `getBargainActivityPage()`, `getMatchBargainActivityBySpuId()`

### 35. BargainHelpService
- **Package**: `cn.iocoder.yudao.module.promotion.service.bargain`
- **Pattern**: Standard Service
- **Key Methods**:
  - `createBargainHelp()`
  - `getBargainHelpUserCountMapByActivity()`, `getBargainHelpUserCountMapByRecord()`
  - `getBargainHelpPage()`, `getBargainHelpListByRecordId()`

### 36. BargainRecordService
- **Package**: `cn.iocoder.yudao.module.promotion.service.bargain`
- **Pattern**: State Machine + Strategy
- **Key Methods**:
  - `createBargainRecord()`, `updateBargainRecordBargainPrice()`
  - `validateJoinBargain()`, `updateBargainRecordOrderId()`
  - `getBargainRecordPage()`

### 37. DiyTemplateService
- **Package**: `cn.iocoder.yudao.module.promotion.service.diy`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createDiyTemplate()`, `updateDiyTemplate()`, `deleteDiyTemplate()`
  - `getDiyTemplate()`, `useDiyTemplate()`, `getUsedDiyTemplate()`

### 38. DiyPageService
- **Package**: `cn.iocoder.yudao.module.promotion.service.diy`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createDiyPage()`, `updateDiyPage()`, `deleteDiyPage()`
  - `getDiyPage()`, `getDiyPagePage()`, `getDiyPageByTemplateId()`

### 39. CombinationActivityService
- **Package**: `cn.iocoder.yudao.module.promotion.service.combination`
- **Pattern**: Strategy Pattern (Group Buying)
- **Key Methods**:
  - `createCombinationActivity()`, `updateCombinationActivity()`
  - `closeCombinationActivity()`, `validateCombinationActivityExists()`
  - `getCombinationActivityPage()`, `getMatchCombinationActivityBySpuId()`

### 40. CombinationRecordService
- **Package**: `cn.iocoder.yudao.module.promotion.service.combination`
- **Pattern**: State Machine + Strategy
- **Key Methods**:
  - `validateCombinationRecord()`, `createCombinationRecord()`
  - `getCombinationRecord()`, `getCombinationRecordPage()`
  - `expireCombinationRecord()`

### 41. SeckillActivityService
- **Package**: `cn.iocoder.yudao.module.promotion.service.seckill`
- **Pattern**: Strategy Pattern (Flash Sale)
- **Key Methods**:
  - `createSeckillActivity()`, `updateSeckillActivity()`, `deleteSeckillActivity()`
  - `updateSeckillStockDecr()`, `updateSeckillStockIncr()`
  - `validateJoinSeckill()`, `getMatchSeckillActivityBySpuId()`

### 42. SeckillConfigService
- **Package**: `cn.iocoder.yudao.module.promotion.service.seckill`
- **Pattern**: Standard CRUD + Factory
- **Key Methods**:
  - `createSeckillConfig()`, `updateSeckillConfig()`, `deleteSeckillConfig()`
  - `getSeckillConfig()`, `getSeckillConfigPage()`
  - `getCurrentSeckillConfig()`

### 43. PointActivityService
- **Package**: `cn.iocoder.yudao.module.promotion.service.point`
- **Pattern**: Strategy Pattern (Points Mall)
- **Key Methods**:
  - `createPointActivity()`, `updatePointActivity()`, `deletePointActivity()`
  - `updatePointStockDecr()`, `updatePointStockIncr()`
  - `validateJoinPointActivity()`

### 44. CouponService
- **Package**: `cn.iocoder.yudao.module.promotion.service.coupon`
- **Pattern**: Factory + State Machine
- **Key Methods**:
  - `takeCoupon()`, `useCoupon()`, `returnUsedCoupon()`, `deleteCoupon()`
  - `expireCoupon()`, `getCouponPage()`, `getCouponList()`
  - `getUserCanCanTakeMap()`

### 45. CouponTemplateService
- **Package**: `cn.iocoder.yudao.module.promotion.service.coupon`
- **Pattern**: Standard CRUD + Factory
- **Key Methods**:
  - `createCouponTemplate()`, `updateCouponTemplate()`, `deleteCouponTemplate()`
  - `updateCouponTemplateStatus()`, `getCouponTemplatePage()`
  - `getCouponTemplateListByTakeType()`

### 46. DiscountActivityService
- **Package**: `cn.iocoder.yudao.module.promotion.service.discount`
- **Pattern**: Strategy Pattern (Time-limited Discount)
- **Key Methods**:
  - `getMatchDiscountProductListBySkuIds()`
  - `createDiscountActivity()`, `updateDiscountActivity()`
  - `closeDiscountActivity()`, `deleteDiscountActivity()`
  - `getDiscountActivityPage()`, `getDiscountProductsByActivityId()`

### 47. KeFuConversationService
- **Package**: `cn.iocoder.yudao.module.promotion.service.kefu`
- **Pattern**: Standard Service (Customer Service)
- **Key Methods**:
  - `getConversation()`, `deleteKefuConversation()`
  - `getOrCreateConversation()`, `validateKefuConversationExists()`
  - `updateConversationPinnedByAdmin()`, `updateAdminUnreadMessageCountToZero()`

### 48. KeFuMessageService
- **Package**: `cn.iocoder.yudao.module.promotion.service.kefu`
- **Pattern**: Standard Service (Message)
- **Key Methods**:
  - `sendKefuMessage()` (Admin & Member variants)
  - `updateKeFuMessageReadStatus()`
  - `getKeFuMessageList()`

### 49. RewardActivityService
- **Package**: `cn.iocoder.yudao.module.promotion.service.reward`
- **Pattern**: Strategy Pattern (Full reduction)
- **Key Methods**:
  - `createRewardActivity()`, `updateRewardActivity()`
  - `closeRewardActivity()`, `deleteRewardActivity()`
  - `getRewardActivity()`, `getRewardActivityPage()`
  - `getMatchRewardActivityListBySpuIds()`

### 50. ArticleService
- **Package**: `cn.iocoder.yudao.module.promotion.service.article`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createArticle()`, `updateArticle()`, `deleteArticle()`
  - `getArticle()`, `getArticlePage()`
  - `addArticleBrowseCount()`, `getArticleCountByCategoryId()`

### 51. ArticleCategoryService
- **Package**: `cn.iocoder.yudao.module.promotion.service.article`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createArticleCategory()`, `updateArticleCategory()`, `deleteArticleCategory()`
  - `getArticleCategory()`, `getArticleCategoryPage()`
  - `getArticleCategoryListByStatus()`

### 52. BannerService
- **Package**: `cn.iocoder.yudao.module.promotion.service.banner`
- **Pattern**: Standard CRUD Service
- **Key Methods**:
  - `createBanner()`, `updateBanner()`, `deleteBanner()`
  - `getBanner()`, `getBannerPage()`
  - `addBannerBrowseCount()`, `getBannerListByPosition()`

---

## Design Patterns Summary

| Pattern | Services | Examples |
|---------|----------|----------|
| **Standard CRUD** | 25+ | ProductCategoryService, ProductBrandService, DeliveryExpressService |
| **CQRS** | 2 | TradeOrderQueryService + TradeOrderUpdateService |
| **Strategy** | 6 | BargainActivityService, CombinationActivityService, SeckillActivityService, DiscountActivityService, PointActivityService, RewardActivityService |
| **Facade** | 5 | TradeStatisticsService, TradeConfigService, ApiAccessLogStatisticsService, TradeMessageService, MemberStatisticsService |
| **State Machine** | 2 | AfterSaleService, BargainRecordService |
| **Factory** | 3 | BrokerageUserService (getOrCreate), CouponService (takeCoupon), CouponTemplateService |
| **Template Method** | 2 | TradeOrderUpdateService (order lifecycle), TradeOrderLogService (@Async) |
| **Cache** | 2 | ProductSpuService (updateBrowseCount @Async), ProductBrowseHistoryService (@Async) |

---

## Key Observations

1. **Interface-first design**: All services are defined as interfaces, following Spring best practices
2. **Separation of concerns**: Read/Write separated in Trade orders (CQRS-lite)
3. **Promotion activities use Strategy pattern**: Each promotion type (bargain, combination, seckill, discount, point, reward) follows similar structure but with different business logic
4. **Async processing**: Used for non-critical operations (logs, browse history, messages)
5. **Validation layer**: Most services include `validate*` methods as entry points
6. **Statistics as Facade**: Statistics services aggregate data from multiple sources

---

*Generated from analysis of 51 Service interfaces in yudao-module-mall*
