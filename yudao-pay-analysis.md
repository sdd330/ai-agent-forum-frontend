# yudao-module-pay Service Analysis

## Overview

The `yudao-module-pay` contains **12 Service interfaces** (all *Service.java files) that manage different payment-related functionalities. The module follows **Spring Service Interface + Implementation** pattern.

---

## Service Interface Summary

| # | Class Name | Package | Key Design Pattern |
|---|------------|---------|-------------------|
| 1 | PayDemoOrderService | `service.demo` | Basic CRUD |
| 2 | PayDemoWithdrawService | `service.demo` | Basic CRUD |
| 3 | PayOrderService | `service.order` | Core Business |
| 4 | PayNotifyService | `service.notify` | Callback/Notification |
| 5 | PayAppService | `service.app` | Application Management |
| 6 | PayTransferService | `service.transfer` | Transfer/Withdrawal |
| 7 | PayChannelService | `service.channel` | **Strategy Pattern** |
| 8 | PayWalletRechargePackageService | `service.wallet` | Package Management |
| 9 | PayWalletRechargeService | `service.wallet` | Recharge |
| 10 | PayWalletService | `service.wallet` | Wallet Core |
| 11 | PayWalletTransactionService | `service.wallet` | Transaction Flow |
| 12 | PayRefundService | `service.refund` | Refund |

---

## Design Patterns Found

### 1. Strategy Pattern - Payment Channels

**Files:**
- `PayClient.java` - Strategy Interface
- `PayClientFactory.java` - Factory Interface
- `PayClientFactoryImpl.java` - Concrete Factory
- `AbstractPayClient.java` - Template Method Base
- Multiple channel implementations (Alipay, WeChat, Wallet, Mock)

**How it works:**
- `PayClient` interface defines the unified API for all payment channels (`unifiedOrder`, `unifiedRefund`, `unifiedTransfer`)
- `PayClientFactory` creates/retrieves the appropriate PayClient based on channel code
- `PayClientFactoryImpl` maintains a map of channel codes to client classes

**Supported Channels (13 total):**
```java
// WeChat Pay (6)
WX_PUB, WX_LITE, WX_APP, WX_NATIVE, WX_WAP, WX_BAR

// Alipay (5)
ALIPAY_PC, ALIPAY_WAP, ALIPAY_APP, ALIPAY_QR, ALIPAY_BAR

// Others
MOCK, WALLET
```

### 2. Factory Pattern - PayClientFactory

**Key Methods:**
- `getPayClient(Long channelId)` - Retrieve existing client
- `createOrUpdatePayClient(Long channelId, String channelCode, Config config)` - Create new client

**Implementation:** Uses `ConcurrentHashMap` for caching client instances, with reflection to instantiate client classes.

### 3. Template Method Pattern - AbstractPayClient

**Purpose:** Provides skeleton for payment operations with hooks for channel-specific implementations.

**Key Template Methods:**
- `unifiedOrder()` → `doUnifiedOrder()` (abstract)
- `parseOrderNotify()` → `doParseOrderNotify()` (abstract)
- `getOrder()` → `doGetOrder()` (abstract)
- `unifiedRefund()` → `doUnifiedRefund()` (abstract)
- `unifiedTransfer()` → `doUnifiedTransfer()` (abstract)

**Base Features:**
- Validation before execution
- Exception wrapping
- Logging
- Init/Refresh lifecycle

---

## Service Details

### PayOrderService (Payment Order Core)

**Key Methods:**
- `createOrder()` - Create payment order
- `submitOrder()` - Submit to payment channel
- `notifyOrder()` - Handle async notification
- `syncOrder()` - Sync payment status
- `updateOrderRefundPrice()` - Handle refund

**Design:** Core business logic for payment lifecycle

### PayChannelService (Channel Management)

**Key Methods:**
- `createChannel()` - Add new payment channel
- `updateChannel()` - Modify channel config
- `validPayChannel()` - Validate channel exists
- `getEnableChannelList()` - Get active channels
- `getPayClient()` - Get PayClient instance

**Design:** Manages channel configuration, delegates to PayClientFactory

### PayWalletService (Digital Wallet)

**Key Methods:**
- `getOrCreateWallet()` - Get or create user wallet
- `orderPay()` - Pay with wallet balance
- `orderRefund()` - Refund to wallet
- `reduceWalletBalance()` - Deduct balance
- `addWalletBalance()` - Add balance
- `freezePrice()` / `unfreezePrice()` - Freeze funds

**Design:** Core wallet operations with transaction support

### PayNotifyService (Callback Notifications)

**Key Methods:**
- `createPayNotifyTask()` - Create notification task
- `executeNotify()` - Execute notification (called by scheduler)
- `getNotifyTaskPage()` - Get notification status
- `getNotifyLogList()` - Get delivery logs

**Design:** Handles async callbacks to merchant systems

---

## Architecture Summary

```
┌─────────────────────────────────────────────────────┐
│              Merchant/Application                    │
└──────────────────────┬──────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────┐
│              Service Layer (12 Services)             │
│  PayOrderService, PayRefundService, PayTransfer...   │
└──────────────────────┬──────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────┐
│         PayClientFactory (Factory Pattern)           │
│         - Creates/Manages PayClient instances        │
└──────────────────────┬──────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────┐
│       PayClient Interface (Strategy Pattern)          │
└──────────────────────┬──────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│ Alipay      │ │ WeChat Pay  │ │ Wallet      │
│ Clients     │ │ Clients     │ │ PayClient   │
└─────────────┘ └─────────────┘ └─────────────┘

AbstractPayClient (Template Method Pattern)
```

---

## Conclusion

The `yudao-module-pay` demonstrates excellent use of:
1. **Strategy Pattern** - For pluggable payment channel implementations
2. **Factory Pattern** - For creating payment clients dynamically
3. **Template Method Pattern** - For common payment workflow with customizable hooks

This design allows easy addition of new payment channels without modifying existing code (Open/Closed Principle).
