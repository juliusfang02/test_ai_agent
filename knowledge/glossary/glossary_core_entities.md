---
title: "目标系统 核心实体与操作术语"
version: "2.0.0"
last_updated: "2026-03-30"
domain: "目标系统"
doc_type: "glossary"
parent: "project_glossary.md"
tags:
  - targetsys
  - 核心实体
  - 个人账户
  - 账号
  - 企业
  - 操作术语
keywords:
  - 个人账户
  - 账号
  - 企业
  - 部门
  - 角色
  - 用户组
  - person_id
  - account_id
  - corp_id
  - 提炼
  - 绑定
  - 换绑
  - 解绑
  - 注销
  - 激活
  - account_type
  - union_id
  - open_id
  - ext_id
  - source_ext_id
scope:
  - 需求分析
  - 术语查询
  - 测试用例生成
rag_hints:
  chunk_strategy: "按章节（##）切割，每章节作为独立 chunk"
  primary_key_fields: [title, tags, keywords]
  disambiguation:
    - term: "注销"
      note: "本文中注销指账号级别的删除操作；企业注销（解散整个企业）见 glossary_enterprise.md；智能助手团队解散见 glossary_assistant_app.md"
    - term: "激活"
      note: "本文中激活指未激活账号完成首次登录的通用概念；登录体系中的激活流程（握手激活）见 glossary_login.md；智能助手体系中的激活（join_team）见 glossary_assistant_app.md"
    - term: "source_ext_id"
      note: "本文中 source_ext_id 是通用的外部来源标识符；文档场景中 source_ext_id 有特定格式要求，见 glossary_doc.md"
    - term: "account_id"
      note: "本文中 account_id 是账号的通用标识；智能助手体系中同名字段 account_uid 等同于 account_id，见 glossary_assistant_app.md"
---

# 目标系统 核心实体与操作术语

> **所属词典**：[目标系统 业务术语词典](project_glossary.md)
> **本文覆盖**：核心实体（个人账户/账号/企业/部门/角色/用户组）、核心操作（提炼/绑定/换绑/解绑/注销/激活）、账号类型与标识符

---

## 一、核心实体术语

> 🏷️ **业务域**：`core-entity` | **子域**：`person / account / enterprise / department / role / group` | **适用场景**：需求分析、术语查询、测试用例生成

### 1.1 个人账户（Person）

| 属性 | 说明 |
|------|------|
| **定义** | 目标系统 中代表真实用户的核心实体，是账号的"上层抽象" |
| **标识符** | `person_id`（全局唯一） |
| **关联关系** | 一个个人账户可关联多个账号（企业账号、个人账号） |
| **创建方式** | 手动提炼、自动提炼、绑定手机号/微信时自动创建 |
| **删除条件** | 个人账户下所有账号均被注销时，个人账户自动删除 |
| **常见需求场景** | 个人账户提炼、个人账户绑定、个人账户查询、个人账户合并 |

> ⚠️ **注意**：个人账户不等于账号，一个手机号可能对应多个账号，但只对应一个个人账户。

---

### 1.2 账号（Account）

| 属性 | 说明 |
|------|------|
| **定义** | 用户在某个应用中的身份标识 |
| **标识符** | `account_id`（企业内唯一）、`union_id`（跨应用唯一） |
| **账号类型** | 企业账号（B端）、个人账号（C端） |
| **状态** | 激活态、未激活态、注销态 |
| **常见需求场景** | 账号绑定、账号换绑、账号解绑、账号注销 |

---

### 1.3 企业（Enterprise / Corp）

| 属性 | 说明 |
|------|------|
| **定义** | 目标系统 中的组织实体，企业下可有多个成员账号 |
| **标识符** | `corp_id`（企业唯一标识）、`account_id`（企业账号ID） |
| **企业类型** | 普通企业（account_type=1）、个人版企业（account_type=2） |
| **成员角色** | 超级管理员（role=1）、管理员、普通成员（role=0） |
| **常见需求场景** | 企业注册、企业成员管理、企业注销、企业迁移 |

---

### 1.4 应用（App）

| 属性 | 说明 |
|------|------|
| **定义** | 接入 目标系统 的第三方应用 |
| **常见应用** | `doc-c`（在线文档C端）、`assistant_app-biz`（智能助手企业版）、`collab_app`（协作平台）、`sogouinput`（搜狗输入法） |
| **测试用应用** | `mock-lexiang`（乐享）、`mock-ioa`（IOA） |
| **应用类型** | C端应用（个人用户）、B端应用（企业用户） |
| **常见需求场景** | 应用授权、应用接入、应用白名单、开通应用 |

---

### 1.5 租户（Tenant）

| 属性 | 说明 |
|------|------|
| **定义** | 企业在某个应用中的实例，一个企业可在多个应用中有租户 |
| **标识符** | `tenant_id`（租户唯一标识） |
| **关系** | 企业 → 租户（1:N），租户 → 应用（N:1） |
| **常见需求场景** | 租户创建、租户管理、租户迁移 |

---

### 1.6 部门（Department）

| 属性 | 说明 |
|------|------|
| **定义** | 企业内的组织架构单元，支持多级嵌套 |
| **标识符** | `department_id` |
| **特殊部门** | 根部门（Root Department）：企业的顶级部门 |
| **常见需求场景** | 部门创建、部门搜索、部门用户管理、部门邀请 |

---

### 1.7 角色（Role）

| 属性 | 说明 |
|------|------|
| **定义** | 企业内的权限集合，用于控制用户的操作权限 |
| **标识符** | `role_id` |
| **内置角色** | 超级管理员、管理员、普通成员 |
| **自定义角色** | 企业可创建自定义角色，分配特定权限 |
| **常见需求场景** | 角色创建、角色绑定、角色解绑、权限校验 |

---

### 1.8 用户组（User Group）

| 属性 | 说明 |
|------|------|
| **定义** | 企业内的用户集合，用于批量管理权限和应用可见性 |
| **标识符** | `group_id` |
| **常见需求场景** | 用户组创建、成员管理、权限分配 |

---

## 二、核心操作术语

> 🏷️ **业务域**：`core-operation` | **子域**：`bind / unbind / rebind / merge / assign / activate / deactivate` | **适用场景**：需求分析、测试用例生成、接口影响范围分析

### 2.1 提炼（Merge / Extract）

```
定义：从已有账号中识别并创建个人账户的过程
触发方式：
  - 手动提炼：管理员主动触发，将多个账号关联到同一个人账户
  - 自动提炼：系统根据手机号/微信等标识符自动识别并创建个人账户
前置条件：账号必须处于激活态（未激活账号有特殊处理规则）
结果：账号与个人账户建立关联关系
相关接口：perfect_create_phone_user（创建手机号用户并触发提炼）
```

**与"挂靠"的区别**：
- 提炼 = 创建新个人账户 + 关联账号
- 挂靠 = 将账号关联到**已存在**的个人账户（不创建新个人账户）

**测试场景分类**：
- 手机号关联的用户都是激活态 → 手动提炼成功
- 手机号关联的用户有未激活态 → 特殊处理规则
- 微信关联的用户提炼 → 微信提炼场景
- 多个账号提炼到同一个人账户 → 合并场景

---

### 2.2 挂靠（Assign）

```
定义：将账号关联到已存在的个人账户（不创建新个人账户）
常见接口：assign_account_user_to_person_by_mobile
触发场景：企业账号绑定到手机号所属个人账户
```

---

### 2.3 绑定（Bind）

```
定义：将手机号/微信等标识符与账号或个人账户建立关联
前置条件：需验证手机号/微信所有权（发送验证码）
绑定类型：
  - 手机号绑定：账号绑定手机号（/collab_app/v1/person:bindMobile）
  - 微信绑定：账号绑定微信（通过 union_id）（/collab_app/v1/person:bindWeChat）
  - 企业账号绑定：B端账号绑定到个人账户
冲突场景：目标手机号/微信已被其他账号绑定时触发冲突检测
```

---

### 2.4 换绑（Rebind）

```
定义：更换账号绑定的手机号或微信，旧绑定关系解除
触发条件：用户主动更换手机号或微信
相关接口：/collab_app/v1/user:unifyMobile（统一用户手机号）
副作用：换绑可能触发个人账户合并或拆分
  - 新手机号已有个人账户 → 个人账户合并
  - 旧手机号只有该账号 → 旧个人账户可能被删除
测试重点：换绑冲突处理、换绑后个人账户状态
```

---

### 2.5 解绑（Unbind）

```
定义：解除账号与手机号/微信的绑定关系
解绑类型：
  - 普通解绑：用户主动解绑（/collab_app/v1/person:unbindMobile）
  - 强制解绑：管理员强制解除绑定关系
解绑后状态：账号变为"未绑定"状态
副作用：解绑可能导致个人账户失去唯一标识符
```

---

### 2.6 注销（Logout / Deactivate）

> ⚠️ **消歧**：本文中「注销」指**账号级别**的删除操作；「企业注销/解散」（删除整个企业）见 [glossary_enterprise.md](glossary_enterprise.md)；智能助手「解散团队」（`dismiss_team`）见 [glossary_assistant_app.md](glossary_assistant_app.md)。

```
定义：用户主动删除账号，触发相关个人账户关系清理
注销类型：
  - 账号注销：删除单个账号
  - 企业注销：删除整个企业及其所有账号（/admin/v2/account/dismiss）
副作用：
  - 个人账户下只有该账号时 → 个人账户自动删除
  - 个人账户下有多个账号时 → 仅删除该账号，个人账户保留
```

---

### 2.7 激活（Activate）

> ⚠️ **消歧**：本文中「激活」是通用概念；登录体系中的激活通过「握手（Handshake）」完成，见 [glossary_login.md](glossary_login.md)；智能助手体系中激活通过 `join_team` 完成，见 [glossary_assistant_app.md](glossary_assistant_app.md)。

```
定义：未激活账号完成首次登录或验证的过程
未激活账号特征：账号已创建但用户从未登录
在提炼规则中的特殊处理：
  - 手机号关联的用户都是激活态 → 正常提炼
  - 手机号关联的用户有未激活态 → 需要特殊处理（通常跳过未激活账号）
```

---

### 2.8 重新入职（Re-entry）

```
定义：已离职用户重新加入企业的操作
相关接口：/internal/openapi/v2/contacts/users/re_entry_user
副作用：
  - 权限恢复
  - 个人账户重新绑定
  - 会议通讯录同步
```

---

### 2.9 开通应用（Open App）

```
定义：企业在某个应用中创建租户，使企业成员可以使用该应用
触发场景：
  - 企业注册时同时开通应用（open_app=True）
  - 企业注册后单独开通应用
  - 通过企业注册码开通应用
相关接口：POST /internal/openapi/v1/accounts/applications/open_by_channel
```

---

### 2.10 禁用/启用（Disable / Enable）

```
定义：临时禁止或恢复用户的账号访问权限
相关接口：
  - 批量禁用：/openapi/v1/contacts/users/batch_disable
  - 启用：enable_user_op
禁用后状态：用户无法登录，但账号数据保留
```

---

## 三、账号类型与标识符

> 🏷️ **业务域**：`core-entity` | **子域**：`account-type / identifier` | **适用场景**：术语查询、需求分析、越权场景识别

### 3.1 账号类型

| 类型 | 说明 | 标识 |
|------|------|------|
| **C端个人账号** | 用户在个人应用中的账号 | `person_b` 类型 |
| **B端企业账号** | 用户在企业应用中的账号 | `account_type=1` |
| **超级管理员账号** | 企业的最高权限账号 | `role=1` |
| **普通成员账号** | 企业的普通权限账号 | `role=0` |
| **个人版企业账号** | 个人版企业的账号 | `account_type=2` |

---

### 3.2 关键标识符

| 标识符 | 全称 | 说明 |
|--------|------|------|
| `person_id` | 个人账户ID | 全局唯一，标识一个真实用户 |
| `account_id` | 账号ID | 企业内唯一，也称 `uid`、`tenant_id`；智能助手体系中等同于 `account_uid`，见 [glossary_assistant_app.md](glossary_assistant_app.md) |
| `union_id` | 联合ID | 跨应用唯一，微信生态中的用户标识 |
| `corp_id` | 企业ID | 企业唯一标识 |
| `open_id` | 开放ID | 应用内唯一的用户标识 |
| `source_ext_id` | 外部来源ID | 第三方系统的用户标识（如微信 union_id）；文档场景有特定格式，见 [glossary_doc.md](glossary_doc.md) |
| `department_id` | 部门ID | 部门唯一标识 |
| `role_id` | 角色ID | 角色唯一标识 |
| `group_id` | 用户组ID | 用户组唯一标识 |

---

## 四、核心实体术语速查表

> 🏷️ **业务域**：`core-entity` | **子域**：`quick-reference` | **适用场景**：术语速查、RAG 召回增强

| 术语 | 英文 / 代码 | 一句话解释 |
|------|------------|----------|
| 个人账户 | `person` / `person_id` | 代表真实用户的核心实体 |
| 账号 | `account` / `account_id` | 用户在某应用中的身份 |
| 企业 | `enterprise` / `corp_id` | 组织实体 |
| 租户 | `tenant` / `tenant_id` | 企业在某应用中的实例 |
| 部门 | `department` / `department_id` | 企业内的组织架构单元 |
| 角色 | `role` / `role_id` | 权限集合 |
| 用户组 | `user_group` / `group_id` | 用户集合，用于批量管理权限 |
| 提炼 | `merge` / `extract` | 从账号创建个人账户 |
| 挂靠 | `assign` | 账号关联到已有个人账户 |
| 绑定 | `bind` | 标识符与账号建立关联 |
| 换绑 | `rebind` | 更换绑定的标识符 |
| 解绑 | `unbind` | 解除绑定关系 |
| 注销 | `deactivate` / `logout` | 删除账号 |
| 激活 | `activate` | 未激活账号完成首次登录 |
| 禁用 | `disable` | 临时禁止账号访问 |
| 重新入职 | `re_entry` | 已离职用户重新加入企业 |
| 开通应用 | `open_app` | 企业在某应用中创建租户；详细定义见 [glossary_enterprise.md](glossary_enterprise.md) |
| union_id | `union_id` | 跨应用唯一用户标识 |
| open_id | `open_id` | 应用内唯一用户标识 |
| corp_id | `corp_id` | 企业唯一标识 |
| account_id | `account_id` | 账号/租户唯一标识 |
| person_id | `person_id` | 个人账户全局唯一标识 |
| 根部门 | `root_department` | 企业的顶级部门 |

---

## 五、反向索引：场景 → 术语映射

> 🏷️ **业务域**：`core-entity` | **子域**：`reverse-index` | **适用场景**：RAG 召回增强、场景驱动术语查询
>
> **使用方式**：当你知道测试场景但不确定涉及哪些术语时，从场景出发查找对应术语。

| 测试场景 | 涉及术语 | 关键字段/接口 |
|---------|---------|-------------|
| 新用户首次注册，手机号绑定账号 | 个人账户、账号、绑定、激活 | `person_id`、`account_id`、`bind`、`activate` |
| 用户更换手机号 | 换绑、个人账户合并/拆分、解绑 | `rebind`、`person_id`、`union_id` |
| 用户注销账号 | 注销、个人账户自动删除 | `deactivate`、`person_id`、`account_id` |
| 管理员批量导入用户 | 账号、部门、角色、激活 | `account_id`、`department_id`、`role_id` |
| 查询某手机号对应的个人账户 | 个人账户、绑定、source_ext_id | `person_id`、`union_id`、`bindMobile` |
| 企业成员权限管理 | 角色、用户组、数据范围 | `role_id`、`group_id`、`data_scope` |
| 企业组织架构调整 | 部门、根部门、账号 | `department_id`、`root_department`、`account_id` |
| 第三方系统用户同步到 目标系统 | 账号、source_ext_id、挂靠 | `source_ext_id`、`assign`、`person_id` |
| 用户离职后重新入职 | 重新入职、账号、个人账户 | `re_entry`、`account_id`、`person_id` |
| 企业开通新应用 | 租户、开通应用、应用 | `tenant_id`、`open_app`、`corp_id` |
| 账号临时禁用/恢复 | 禁用、启用、账号 | `disable`、`enable`、`account_id` |
| 多账号合并到同一个人账户 | 提炼、挂靠、个人账户 | `merge`、`assign`、`person_id` |
| 未激活账号的特殊处理 | 激活、未激活账号、提炼规则 | `activate`、`handshakeIncomplete`、`merge` |
| 微信账号绑定到企业账号 | 绑定、union_id、个人账户 | `bindWeChat`、`union_id`、`person_id` |
| 越权访问其他企业数据 | 账号、corp_id、u-token | `corp_id`、`account_id`、`union_id` |

---

*最后更新时间：2026-03-30*
