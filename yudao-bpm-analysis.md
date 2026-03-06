# Yudao BPM Module - Service Analysis

## Overview
This document analyzes the `*Service*.java` files in the `yudao-module-bpm` module, focusing on design patterns and key methods.

## Service Implementations Analyzed

### 1. Message Service
- **File:** `BpmMessageServiceImpl.java`
- **Pattern:** Template Method (Messaging Template)
- **Key Methods:**
  - `sendMessageWhenProcessInstanceApprove()`
  - `sendMessageWhenProcessInstanceReject()`
  - `sendMessageWhenTaskAssigned()`
  - `sendMessageWhenTaskTimeout()`

### 2. Process Expression Service
- **File:** `BpmProcessExpressionServiceImpl.java`
- **Pattern:** CRUD Service (Standard)
- **Key Methods:**
  - `createProcessExpression()`
  - `updateProcessExpression()`
  - `deleteProcessExpression()`
  - `getProcessExpression()`

### 3. User Group Service
- **File:** `BpmUserGroupServiceImpl.java`
- **Pattern:** CRUD Service + Validation
- **Key Methods:**
  - `createUserGroup()`, `updateUserGroup()`, `deleteUserGroup()`
  - `validUserGroups()` - validates group status

### 4. Category Service
- **File:** `BpmCategoryServiceImpl.java`
- **Pattern:** CRUD Service + Business Rules
- **Key Methods:**
  - `createCategory()`, `updateCategory()`, `deleteCategory()`
  - `updateCategorySortBatch()` - batch sorting

### 5. Process Listener Service
- **File:** `BpmProcessListenerServiceImpl.java`
- **Pattern:** Strategy (Dynamic Class Loading)
- **Key Methods:**
  - `createProcessListener()` - validates listener class implementation
  - Supports both `JavaDelegate` and `TaskListener` types

### 6. Process Definition Service
- **File:** `BpmProcessDefinitionServiceImpl.java`
- **Pattern:** **Workflow** (Flowable Integration) + State Machine
- **Key Methods:**
  - `createProcessDefinition()` - deploys BPMN
  - `updateProcessDefinitionState()` - activate/suspend
  - `getActiveProcessDefinition()`
  - `canUserStartProcessDefinition()` - authorization

### 7. Model Service
- **File:** `BpmModelServiceImpl.java`
- **Pattern:** **Workflow** (Model Management) + **Template Method** (Save/Deploy)
- **Key Methods:**
  - `createModel()`, `updateModel()`, `deployModel()`
  - `saveModel()` - template for different model types
  - `validateBpmnXml()` - validation template

### 8. Form Service
- **File:** `BpmFormServiceImpl.java`
- **Pattern:** CRUD Service
- **Key Methods:**
  - `createForm()`, `updateForm()`, `deleteForm()`

### 9. Task Service
- **File:** `BpmTaskServiceImpl.java`
- **Pattern:** **Workflow** (Task Management) + **Strategy** (Candidate)
- **Key Methods:**
  - `getTaskTodoPage()` - query todo tasks
  - `getTaskDonePage()` - query completed tasks
  - Uses `BpmTaskCandidateInvoker` for candidate strategies

### 10. Process Instance Service
- **File:** `BpmProcessInstanceServiceImpl.java`
- **Pattern:** **Workflow** (Process Instance) + **State Machine**
- **Key Methods:**
  - `createProcessInstance()` - starts process
  - `getApprovalDetail()` - approval workflow
  - `getNextApprovalNodes()` - next node prediction
  - State management via `BpmProcessInstanceStatusEnum`

### 11. Process Instance Copy Service
- **File:** `BpmProcessInstanceCopyServiceImpl.java`
- **Pattern:** CRUD Service
- **Key Methods:**
  - `createProcessInstanceCopy()` - copy to users

### 12. OA Leave Service
- **File:** `BpmOALeaveServiceImpl.java`
- **Pattern:** **Template Method** (Business Process)
- **Key Methods:**
  - `createLeave()` - creates leave record + starts BPM process

---

## Design Patterns Summary

| Pattern | Found In |
|---------|----------|
| **Workflow** | `BpmProcessDefinitionServiceImpl`, `BpmModelServiceImpl`, `BpmTaskServiceImpl`, `BpmProcessInstanceServiceImpl` |
| **State Machine** | `BpmProcessDefinitionServiceImpl` (suspend/activate), `BpmProcessInstanceServiceImpl` (status) |
| **Strategy** | `BpmProcessListenerServiceImpl` (class vs expression), `BpmTaskServiceImpl` (candidate strategies) |
| **Template Method** | `BpmModelServiceImpl` (saveModel), `BpmOALeaveServiceImpl` (createLeave) |
| **Standard CRUD** | Most services |
