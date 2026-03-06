# yudao-module-iot Service Analysis

## Summary
Analyzed **24 Service files** in the yudao-module-iot module, focusing on design patterns and architecture.

---

## Design Patterns Found

### 1. Cache Pattern (Most Common)
Services implementing in-memory caching for performance:

| Service | Cache Purpose |
|---------|---------------|
| `IotModbusTcpServerConfigCacheService` | Modbus TCP Server device config |
| `IotModbusTcpClientConfigCacheService` | Modbus TCP Client device config |
| `IotProductService` | Product data (`getProductFromCache`) |
| `IotDataSinkService` | Data sink config (`getDataSinkFromCache`) |
| `IotSceneRuleService` | Scene rules by device (`getSceneRuleListByProductIdAndDeviceIdFromCache`) |
| `IotDeviceService` | Device info (`getDeviceFromCache`, `validateDeviceExistsFromCache`) |
| `IotThingModelService` | Thing models (`getThingModelListByProductIdFromCache`) |

**Key Cache Methods:**
- `refreshConfig()` - Periodic refresh from remote
- `loadDeviceConfig()` - On-demand loading
- `cleanupRemovedDevices()` - Remove stale entries

---

### 2. Standard CRUD Service Pattern
Most services follow this interface pattern:

```java
public interface XXXService {
    Long createXXX(ReqVO reqVO);
    void updateXXX(ReqVO reqVO);
    void deleteXXX(Long id);
    DO getXXX(Long id);
    PageResult<DO> getXXXPage(PageReqVO reqVO);
    void validateXXXExists(Long id);
}
```

**Services following this pattern:**
- `IotAlertRecordService` - Alert records
- `IotAlertConfigService` - Alert configurations
- `IotProductCategoryService` - Product categories
- `IotProductService` - Products
- `IotSceneRuleService` - Scene rules
- `IotDataRuleService` - Data routing rules
- `IotDataSinkService` - Data sinks
- `IotDeviceModbusPointService` - Modbus points
- `IotDeviceModbusConfigService` - Modbus config
- `IotDeviceMessageService` - Device messages
- `IotDeviceService` - Devices
- `IotDeviceGroupService` - Device groups
- `IotOtaFirmwareService` - OTA firmware
- `IotOtaTaskRecordService` - OTA task records
- `IotOtaTaskService` - OTA tasks
- `IotThingModelService` - Thing models

---

### 3. Strategy Pattern
**`IotDeviceMessageService`** - Serialization strategy:
- `serializeDeviceMessage(message, productKey, deviceName)` - Uses product-specific serialization
- `serializeDeviceMessage(message, serializeType)` - Uses specified `IotSerializeTypeEnum`
- `deserializeDeviceMessage()` - Corresponding deserialization

---

### 4. Template Method Pattern
**`IotDeviceMessageService.handleUpstreamDeviceMessage()`** defines template:
1. Process message
2. Record message  
3. Reply to message

---

### 5. Factory Pattern
**`IotDeviceTokenService`** - Token factory:
- `createToken(productKey, deviceName)` - Creates device token
- `verifyToken(token)` - Validates token
- `parseUsername(username)` - Parses device identity

---

## IoT-Specific Patterns

### 1. Modbus Protocol Management
- `IotModbusTcpServerConfigCacheService` / `IotModbusTcpClientConfigCacheService`
- `IotDeviceModbusConfigService` - Connection config
- `IotDeviceModbusPointService` - Data point mapping

### 2. OTA (Over-The-Air) Management
- `IotOtaFirmwareService` - Firmware repository
- `IotOtaTaskService` - Task management
- `IotOtaTaskRecordService` - Progress tracking

### 3. Rule Engine
- `IotSceneRuleService` - Scene-based automation (trigger: device state, property, event, timer)
- `IotDataRuleService` - Data routing pipeline
- `IotDataSinkService` - Data destinations (MQTT, HTTP, database)

### 4. Thing Model (Digital Twin)
- `IotThingModelService` - Product digital twin definition
- `ThingModelService` - Service definition in thing model

### 5. Alert Management
- `IotAlertConfigService` - Alert rules
- `IotAlertRecordService` - Alert history & processing

### 6. Device Management
- `IotDeviceService` - Core device CRUD + auth
- `IotDeviceGroupService` - Grouping
- `IotDevicePropertyService` - Property time-series data

---

## Key Observations

1. **Heavy use of caching** - Critical for IoT high-throughput scenarios
2. **Clear separation** - Gateway services (auth, message) vs Server services (business logic)
3. **Modbus specialized** - Separate services for TCP Server vs Client modes
4. **Rule-driven automation** - Scene rules + data流转 rules
5. **Multi-protocol ready** - Serialization strategy supports JSON, CBOR, etc.

---

## File List

### Gateway Services (yudao-module-iot-gateway)
1. `IotModbusTcpServerConfigCacheService` - Cache pattern
2. `IotModbusTcpClientConfigService` - Cache pattern
3. `IotDeviceTokenService` - Factory pattern
4. `IotDeviceMessageService` - Strategy pattern
5. `IotDeviceService`

### Server Services (yudao-module-iot-server)
1. `IotAlertRecordService`
2. `IotAlertConfigService`
3. `IotProductCategoryService`
4. `IotProductService` - Cache pattern
5. `IotSceneRuleService` - Cache pattern
6. `IotDataRuleService`
7. `IotDataSinkService` - Cache pattern
8. `IotDeviceModbusPointService`
9. `IotDevicePropertyService`
10. `IotDeviceModbusConfigService`
11. `IotDeviceMessageService` - Template Method
12. `IotDeviceService` - Cache pattern
13. `IotDeviceGroupService`
14. `IotOtaFirmwareService`
15. `IotOtaTaskRecordService`
16. `IotOtaTaskService`
17. `IotThingModelService` - Cache pattern
18. `ThingModelService` - Data model (not a service)

---
*Generated from analysis of 24 Service files in yudao-module-iot*
