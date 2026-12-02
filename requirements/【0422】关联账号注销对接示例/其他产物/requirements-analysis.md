# 需求分析报告：腾讯云关联账号注销对接

**需求来源**：REQ-20260410-shadow-account-cancel
**分析日期**：2026-04-22
**迭代版本**：26-04

---

## a) 需求概要

### 需求背景与目标

**背景**：
1. 腾讯云关联账号注销流程为统一流程——由腾讯云拉账号归属业务接口人在群里人工审核。
2. 腾讯云注销原则：只要费用结清，即允许注销。
3. 目标系统 关联账号注销与用户退订其他服务（如 iOA、CodeBuddy）无耦合关系。
4. 目前线上有 32 个应用通过 目标系统 关联账号开通。

**目标**：
- 监听腾讯云侧关联账号注销事件，自动完成 目标系统 侧的注销后处理（删除关联账号、清理相关应用、事件通知）。
- 扩展"通过关联账号免登腾讯云接口"的入参（`use_open_uin`），支持使用应用级关联账号免登。
- 管理后台（admin）对已注销关联账号的免登跳转做降级处理。

### 需求范围与边界

**包含范围：**
- F1：监听腾讯云关联账号注销 MQ 事件（CKafka Consumer）
- F2：注销后删除企业原关联账号（UnregisterAccountUin 聚合事务）
- F3：注销后清理通过已注销关联账号开通的 IOA 类应用（CleanupAppInstanceByType）
- F4：以事件方式通知使用已注销关联账号开通的应用（mcenter 事件推送）
- F5：openapi-v2 SSO 接口扩展 `use_open_uin` 参数
- F6：admin 已注销关联账号免登跳转降级处理

**排除范围（本期不做）：**
- CodeBuddy/文档/组学/ClawPro/乐享/腾讯设计等应用的 目标系统 侧处理（注销后不处理）
- 腾讯云侧注销审核流程本身

### 涉及用户角色

| 角色 | 描述 | 涉及场景 |
|------|------|---------|
| 腾讯云平台 | 发送关联账号注销 MQ 事件的上游系统 | F1：触发注销事件 |
| 目标系统 系统 | 消费注销事件，执行注销后编排处理 | F1-F4：注销编排全流程 |
| 企业管理员 | 管理后台的操作用户 | F6：免登跳转降级展示 |
| 应用开发者 | 通过 SSO 接口集成 目标系统 的第三方应用 | F5：SSO 接口扩展 |
| 下游应用（IOA 等） | 接收注销事件通知的应用 | F4：事件通知 |

---

## b) 需求涉及功能及验证点

### F1-F3：account-logic 关联账号注销编排（核心）

| 功能点 | 验证要点 |
|--------|---------|
| MQ 消费腾讯云注销事件 | 正常消费注销消息并解析；消息格式不符时降级处理（宽容 JSON 解析） |
| L1 幂等去重（Redis SetNX） | 重复消息被 Redis 去重过滤，不重复执行；Redis 异常时降级到 L2 |
| L2 数据兜底幂等 | UIN 已清空后再次收到消息，BatchGetAccountByUinId 返回空，直接跳过 |
| 查询关联账号关联企业 | BatchGetAccountByUinId 根据 uin 查到对应 accountUid |
| 删除关联账号（UnregisterAccountUin） | 聚合事务内完成：① 删 company_profile+uin 索引 ② 置空 uin ③ upsert tag 表注销标记 |
| tag 表注销标记写入 | resource_type=UNION, resource_id=accountUid, key=cloud_unregister_uin, value=uin, status=2 |
| IOA 应用清理（CleanupAppInstanceByType） | 仅清理 IOA 类应用（type='ioa'），其他应用不处理；部分删除失败不回滚 |
| 事件通知下游应用 | 通过 mcenter SaveAsyncNotify 发送注销事件通知；发送失败不阻塞主流程 |
| 异常流程 - 聚合事务失败 | 事务 ROLLBACK → MQ 重试 |
| 异常流程 - UIN 不存在 | BatchGetAccountByUinId 返回空，直接标记完成 |

### F4：mcenter 事件注册与推送

| 功能点 | 验证要点 |
|--------|---------|
| 新增事件类型注册 | 注册关联账号注销事件类型（cloud_shadow_account_cancel） |
| 事件数据结构 Builder | Builder.Build 正常构建事件数据；空 AccountIds 时处理正确 |
| 事件推送 | 推送到订阅了该事件类型的应用 |

### F5：openapi-v2 SSO 接口扩展

| 功能点 | 验证要点 |
|--------|---------|
| use_open_uin 参数扩展 | 不传或 false → 使用企业 uin（原逻辑）；true → 使用开通应用关联账号免登 |
| use_open_uin=true 且 openUin==uin | 免登成功 |
| use_open_uin=true 且 openUin!=uin | 返回错误码 |
| use_open_uin=true 且获取失败 | 返回服务错误 |
| use_open_uin=false 或不传 | 走原有逻辑 |
| 当前应用开通 uin 非 targetsys 关联账号 | 接口返回空 |

### F6：admin 已注销关联账号免登跳转降级

| 功能点 | 验证要点 |
|--------|---------|
| accountUid 查 uin 为空 + tag 表有注销标记 | 返回降级 URL + 提示文案"该腾讯云账号已注销，跳转后请使用其他账号登录" |
| accountUid 查 uin 为空 + tag 表无标记 | 正常返回（非注销场景） |
| accountUid 查 uin 不为空 | 走正常逻辑，不做额外处理 |
| tag 表查询失败 | 只打日志不中断（defer+recover 异常保护） |
| AdminSettings 或 AdminConfig 为 nil | 安全初始化，不 panic |

---

## c) 功能操作步骤

### F1-F3：关联账号注销编排流程

**主流程操作步骤：**

1. 腾讯云侧完成关联账号注销后，发送 MQ 消息到 CKafka
2. account-logic 消费 MQ 消息，解析消息体（宽容 JSON 解析）
3. L1 幂等检查：Redis SetNX（TTL=七彩石动态配置，默认 10min）
4. 若 L1 命中则跳过；否则继续
5. 调用 account-domain BatchGetAccountByUinId 查询 uin 关联的 accountUid
6. 若 accountUid 为空（L2 兜底），标记完成
7. 调用 account-domain UnregisterAccountUin 聚合事务（删索引 + 置空 uin + 写 tag 注销标记）
8. 事务成功后，调用 account-domain CleanupAppInstanceByType 清理 IOA 应用
9. 调用 mcenter SaveAsyncNotify 发送注销事件通知
10. 标记处理完成

**业务流程图：**

```mermaid
flowchart TD
    A[腾讯云发送注销MQ消息] --> B[account-logic 消费消息]
    B --> C{L1 Redis 幂等检查}
    C -->|命中| D[跳过处理]
    C -->|未命中| E[BatchGetAccountByUinId 查询企业]
    E --> F{accountUid 是否为空?}
    F -->|为空 L2兜底| D
    F -->|不为空| G[UnregisterAccountUin 聚合事务]
    G --> H{事务是否成功?}
    H -->|失败| I[ROLLBACK → MQ 重试]
    H -->|成功| J[CleanupAppInstanceByType 清理IOA应用]
    J --> K[mcenter 发送注销事件通知]
    K --> L[处理完成]
    D --> L
```

### F5：SSO 接口扩展流程

**GetAppSso 接口 use_open_uin 处理流程：**

1. 接收 SSO 请求，检查 `use_open_uin` 参数
2. 若不传或 false → 走原有企业 uin 免登逻辑
3. 若 true → 查询当前应用开通时的 openUin
4. 若 openUin 非 targetsys 关联账号 → 返回空
5. 若 openUin == 企业 uin → 免登成功
6. 若 openUin != 企业 uin → 返回错误码
7. 若查询 openUin 失败 → 返回服务错误

```mermaid
flowchart TD
    A[接收SSO请求] --> B{use_open_uin?}
    B -->|不传/false| C[原逻辑：企业uin免登]
    B -->|true| D[查询应用openUin]
    D --> E{openUin 是否为关联账号?}
    E -->|否| F[返回空]
    E -->|是| G{openUin == 企业uin?}
    G -->|是| H[免登成功]
    G -->|否| I[返回错误码]
    D -->|查询失败| J[返回服务错误]
```

### F6：admin 免登跳转降级流程

**GetAccountAppDetail 降级流程：**

1. 查询 accountUid 对应的 uin
2. 若 uin 不为空 → 走正常免登逻辑
3. 若 uin 为空 → 查询 tag 表是否有注销标记
4. 有注销标记 → 返回降级 URL + 提示文案
5. 无注销标记 → 正常返回（非注销场景）
6. tag 表查询失败 → 只打日志，不中断

---

## d) 用户使用场景

### 场景1：腾讯云关联账号正常注销

**用户角色**：腾讯云平台 + 目标系统 系统
**前置条件**：企业已通过 目标系统 关联账号开通了若干应用（含 IOA）
**触发条件**：腾讯云侧完成关联账号注销，发送 MQ 消息
**场景描述**：
1. 腾讯云发送注销 MQ 消息
2. 目标系统 接收消息，幂等检查通过
3. 查到关联企业，执行聚合事务（删索引+置空uin+写tag标记）
4. 清理 IOA 应用
5. 发送事件通知下游应用
6. 企业管理员进入管理后台，看到已注销关联账号对应的免登跳转显示降级提示

### 场景2：重复消息幂等处理

**用户角色**：目标系统 系统
**前置条件**：同一注销消息已成功处理过
**触发条件**：MQ 重复投递同一注销消息
**场景描述**：
1. L1 Redis 检查命中 → 直接跳过
2. 或 L1 过期后，L2 检查 uin 已清空 → 直接跳过

### 场景3：SSO 接口使用应用级关联账号免登

**用户角色**：应用开发者
**前置条件**：应用通过关联账号开通，且传入 use_open_uin=true
**触发条件**：调用 GetAppSso 接口
**场景描述**：
1. 传入 use_open_uin=true
2. 系统查询应用开通时的 openUin
3. 若 openUin 匹配，免登成功；否则返回错误

### 场景4：管理后台查看已注销账号应用

**用户角色**：企业管理员
**前置条件**：企业关联账号已被腾讯云注销
**触发条件**：管理员在管理后台点击应用免登跳转
**场景描述**：
1. 系统检测到 uin 为空 + tag 表有注销标记
2. 展示降级提示"该腾讯云账号已注销，跳转后请使用其他账号登录"
3. 提供降级 URL 跳转到腾讯云账号页

---

## e) 正向用例（主流程）

> 对应 P0 级别测试用例。

### F1-F3：注销编排核心流程

- **正常消费注销 MQ 消息**：消息体解析成功，提取 uin 字段正确
- **聚合事务执行成功**：UnregisterAccountUin 完成删索引+置空uin+写tag标记
- **IOA 应用清理成功**：CleanupAppInstanceByType 删除所有 IOA 类应用
- **事件通知发送成功**：mcenter SaveAsyncNotify 推送成功
- **三段式编排完整执行**：第一段聚合事务 → 第二段应用清理 → 第三段事件通知

### F4：事件通知

- **事件注册成功**：新事件类型注册到 mcenter
- **事件推送成功**：下游应用收到注销事件通知

### F5：SSO 接口扩展

- **use_open_uin=false（原逻辑）**：使用企业 uin 免登，返回正确结果
- **use_open_uin=true 且匹配**：使用 openUin 免登成功
- **不传 use_open_uin**：走原有逻辑，行为不变

### F6：admin 免登降级

- **uin 不为空**：走正常免登逻辑，不做额外处理
- **uin 为空 + 有注销标记**：返回降级 URL + 提示文案

---

## f) 负向用例（异常流程）

> 对应 P1 级别测试用例。

### 异常输入处理

| 异常场景 | 输入条件 | 预期提示/行为 |
|---------|---------|-------------|
| MQ 消息格式错误 | JSON 解析失败的消息体 | 宽容解析，记录错误日志，不阻塞 |
| uin 不存在 | BatchGetAccountByUinId 返回空 | 标记完成，不执行后续步骤 |
| Redis 异常 | L1 SetNX 执行失败 | 降级到 L2 数据兜底，继续处理 |
| 聚合事务失败 | UnregisterAccountUin 执行异常 | ROLLBACK → MQ 重试 |
| IOA 应用部分删除失败 | CleanupAppInstanceByType 部分失败 | 跳过失败的继续处理，不回滚第一段 |
| 事件通知发送失败 | SaveAsyncNotify 执行异常 | 只打日志，不阻塞主流程 |
| use_open_uin=true 且 openUin!=uin | 不匹配的 openUin | 返回错误码 |
| use_open_uin=true 且获取 openUin 失败 | 查询异常 | 返回服务错误 |
| use_open_uin=true 且非关联账号 | openUin 非 targetsys 关联账号 | 返回空 |
| tag 表查询失败 | GetTagResource 执行异常 | 只打日志不中断（defer+recover） |
| AdminSettings/AdminConfig 为 nil | 配置未初始化 | 安全初始化，不 panic |

### 边界条件验证

| 边界场景 | 边界值 | 预期行为 |
|---------|--------|---------|
| Redis 幂等锁 TTL 过期后重复消息 | L1 过期（默认10min后） | L2 数据兜底生效，不重复执行 |
| 企业无 IOA 应用 | IOA 应用数为 0 | CleanupAppInstanceByType 直接跳过，不报错 |
| 空 AccountIds | 事件通知无需发送 | Builder.Build 正常返回空事件 |
| gorm 零值更新 | UpdateByAccountUid 置空 uin | fields 必须传 "uin"，确保零值更新生效 |

### 错误提示验证

- 已注销账号免登跳转：提示文案应为"该腾讯云账号已注销，跳转后请使用其他账号登录"
- defer+recover 捕获 panic：只打日志不中断，不向前端暴露 panic 信息

---

## g) 涉及接口列表

| 接口名称 | 接口路径 | 请求方式 | 主要参数 | 响应说明 |
|---------|---------|---------|---------|---------|
| GetAppSso（SSO 免登扩展） | `/openapi/v2/apps/{appId}/sso` | GET | use_open_uin (bool) | 免登 URL 或错误码 |
| GetAccountAppDetail（免登降级） | `/api/v1/accounts/apps/{appId}` | GET | accountUid | 应用详情+降级 URL |
| BatchGetAccountByUinId | 内部 RPC | - | uin | 返回 accountUid 列表 |
| UnregisterAccountUin | 内部 RPC | - | accountUid, uin | 聚合事务结果 |
| CleanupAppInstanceByType | 内部 RPC | - | accountUid, type='ioa' | 应用清理结果 |
| SaveAsyncNotify | 内部 RPC | - | eventType, accountIds | 事件通知结果 |
| GetTagResource | 内部 RPC | - | resource_type, resource_id, key | tag 标记查询结果 |
| /api/v1/accounts | `/api/v1/accounts` | GET | - | 返回企业 uin（前端判断用） |
| /apps/accounts/uin | `/apps/accounts/uin` | POST | - | 生成新关联账号 |

### 接口详情

#### GetAppSso（SSO 免登扩展）

**路径**：`/openapi/v2/apps/{appId}/sso`
**方式**：`GET`

**请求参数：**

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| appId | string | 是 | 应用 ID |
| use_open_uin | bool | 否 | 不传或 false→使用企业 uin 免登（原逻辑）；true→使用开通应用关联账号免登 |

**响应结果：**

```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "sso_url": "https://console.cloud.tencent.com/..."
  }
}
```

**关键业务规则：**
- use_open_uin=true 时，若当前应用开通时的 uin 不是 targetsys 关联账号，接口返回空
- use_open_uin=true 且 openUin 与企业 uin 匹配时，免登成功
- use_open_uin=true 且 openUin 与企业 uin 不匹配时，返回错误码
- use_open_uin=false 或不传时，走原有逻辑

#### GetAccountAppDetail（admin 免登降级）

**路径**：`/api/v1/accounts/apps/{appId}`
**方式**：`GET`

**请求参数：**

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| appId | string | 是 | 应用 ID |

**关键业务规则：**
- accountUid 查询 uin 为空 + tag 表有注销标记 → 降级 URL + 提示文案
- accountUid 查询 uin 为空 + tag 表无标记 → 正常返回
- accountUid 查询 uin 不为空 → 正常逻辑不做额外处理
- tag 表查询失败 → 只打日志不中断
- defer+recover 捕获 panic → 只打日志不中断
- AdminSettings 或 AdminConfig 为 nil → 安全初始化

---

*报告生成时间：2026-04-22 11:57*
