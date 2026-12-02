---
title: "目标系统 智能助手（YuanBao）体系术语"
version: "2.0.0"
last_updated: "2026-03-30"
domain: "目标系统"
doc_type: "glossary"
parent: "project_glossary.md"
tags:
  - targetsys
  - 智能助手
  - YuanBao
  - Team
  - 团队
  - YuanBaoClient
  - state_token
  - session_code
  - MFA
keywords:
  - 智能助手
  - YuanBaoClient
  - assistant_app-biz
  - app_type=6
  - Team
  - account_uid
  - state_token
  - session_code
  - auth_code
  - interlink_relation_info_items
  - a-token
  - t-token
  - u-token
  - dismiss_team
  - join_team
  - logoff_team
  - get_team_authorize_uri
  - get_team_authorize
  - create_team_for_assistant_app
  - login_team
  - reject_to_join_team
  - Initialized
  - Enabled
  - rand_phone_num_for_assistant_app
scope:
  - 需求分析
  - 测试用例生成
  - 越权场景识别
  - 术语查询
rag_hints:
  chunk_strategy: "按章节（##）切割，每章节作为独立 chunk"
  primary_key_fields: [title, tags, keywords]
  disambiguation:
    - term: "state_token"
      note: "本文中 state_token 是智能助手授权流程中的临时状态令牌，由 get_team_authorize_uri 或 get_team_authorize 返回，用于创建/加入/登录团队；与登录体系中的 state_token（短信验证码验证后的临时令牌）不同，见 glossary_login.md"
    - term: "auth_code"
      note: "本文中 auth_code 是智能助手生成的授权码，用于跳转 目标系统 页面触发 MFA 验证；文档体系中同名术语见 glossary_doc.md"
    - term: "session_code"
      note: "本文中 session_code 是创建/加入团队后返回的一次性 code，用于换取 u-token，只能使用一次"
---

# 目标系统 智能助手（YuanBao）体系术语

> **所属词典**：[目标系统 业务术语词典](project_glossary.md)
> **本文覆盖**：智能助手业务概述、核心实体、Token 体系、YuanBaoClient 客户端、团队创建/加入/解散流程、用户状态体系、handshake 关系体系、图片安全审核、角色体系、越权测试场景、测试数据规范、接口速查

---

## 一、智能助手业务概述

> 🏷️ **业务域**：`assistant_app` | **子域**：`assistant_app-overview / team / app-type` | **适用场景**：需求分析、智能助手场景理解、应用标识查询

智能助手（YuanBao）是腾讯旗下的 AI 产品，通过 目标系统 提供企业团队管理能力。智能助手场景下，用户可以创建企业团队（Team），邀请成员加入，并通过 目标系统 的 Token 体系完成身份认证与授权。

**核心特征：**
- 应用标识：`app = "assistant_app"`，`app_type = 6`（智能助手企业版）
- 专用客户端：`YuanBaoClient`，封装所有智能助手相关接口
- 应用名称：`assistant_app-biz`（智能助手业务应用）
- 测试账号类型：`account_type="assistant_app_team"`

---

## 二、核心实体

> 🏷️ **业务域**：`assistant_app` | **子域**：`team / account-uid / state-token / session-code / auth-code` | **适用场景**：术语查询、需求分析、智能助手核心概念理解

> ⚠️ **消歧**：智能助手体系中多个术语与其他业务域同名：
> - `state_token`：智能助手授权流程中的临时状态令牌；登录体系中同名术语见 [glossary_login.md](glossary_login.md)；Token 体系中同名术语见 [glossary_token_auth.md](glossary_token_auth.md)
> - `auth_code`：智能助手生成的授权码，用于跳转 目标系统 页面触发 MFA 验证；文档体系中同名术语见 [glossary_doc.md](glossary_doc.md)
> - `session_code`：智能助手中创建/加入团队后返回的一次性 code；与文档体系中的 `session_token`（Cookie 中的会话标识）不同

| 实体 | 说明 |
|------|------|
| **Team（团队/企业）** | 智能助手中的企业组织单元，等同于 目标系统 中的租户（account），由创建人（owner）管理 |
| **account_uid** | 团队/企业的唯一标识，即 目标系统 中的 `account_id`，创建团队后返回 |
| **union_id** | 用户在某个团队内的唯一标识，加入团队后分配 |
| **state_token** | 智能助手授权流程中的临时状态令牌，用于标识一次授权会话，由 `get_team_authorize_uri` 或 `get_team_authorize` 返回 |
| **session_code** | 创建团队或加入团队后返回的一次性 code，用于换取 u-token，**只能使用一次** |
| **auth_code** | 智能助手生成的授权码，用于跳转 目标系统 页面（redirect_by_auth_code），触发 MFA 验证流程 |
| **interlink_relation_info_items** | 企业关联信息列表，包含用户与各企业的关联关系，每项含 `account`（企业信息）、`ext_id`（union_id）、`ext_status`（用户状态）等字段 |

---

## 三、Token 体系

> 🏷️ **业务域**：`assistant_app` | **子域**：`a-token / t-token / u-token / state-token / token-flow` | **适用场景**：智能助手 Token 获取流程测试、接口鉴权验证

智能助手场景下有四种 Token，各有不同用途：

| Token 类型 | 获取方式 | 用途 |
|-----------|---------|------|
| **a-token**（应用级 Token） | `get_v1_team_atoken()` | 应用级别的访问令牌，用于查询手机号关联的企业列表（`get_relations_by_mobile`、`get_team_list_by_mobile`） |
| **t-token**（租户级 Token） | `get_v1_team_ttoken(account_id)` | 租户级别的访问令牌，用于管理员操作（如获取根部门、管理用户），**只有智能助手应用的租户才能获取** |
| **u-token**（用户级 Token） | `get_v1_team_utoken(account_uid, union_id)` 或 `get_v1_team_utoken_by_code(session_code)` | 用户级别的访问令牌，用于用户操作（如获取用户信息、修改昵称、退出企业） |
| **state_token**（状态令牌） | `get_team_authorize_uri(mobile)` 或 `get_team_authorize(phone)` | 授权流程中的临时令牌，用于创建团队或选择企业，**不是标准 Bearer Token** |

**Token 获取流程说明：**
- `get_v1_team_utoken_by_code`：通过 `session_code` 换取 u-token，code 只能使用一次，再次使用返回 400
- `get_v1_team_utoken`：直接通过 `account_uid + union_id` 获取 u-token（内部接口）

---

## 四、YuanBaoClient 客户端

> 🏷️ **业务域**：`assistant_app` | **子域**：`assistant_app-client / test-client / api-wrapper` | **适用场景**：智能助手测试用例生成、接口方法查询

`YuanBaoClient` 是智能助手场景的专用测试客户端，继承自 目标系统 基础客户端。

**初始化方式：**
```python
assistant_app_serv = YuanBaoClient(acc=self.super_acc, auth_type=["all"], app="assistant_app-biz")
```

**核心方法分类：**

| 方法 | 说明 |
|------|------|
| `get_team_authorize_uri(mobile)` | 获取创建团队的授权 URI，返回 `state_token`（用于创建团队） |
| `get_team_authorize(phone)` | 选择账号申请，返回 `state_token`（用于加入/登录团队） |
| `create_team_for_assistant_app(state_token, name, company_name, logo)` | 创建智能助手团队，返回 `code`（session_code）和 `account_uid` |
| `get_account_info(state_token, account_id)` | 获取企业关联详情（组件前端使用），`account_id` 为空时返回所有关联企业 |
| `login_team(account_id, state_token)` | 进入选择的企业（登录），返回 `code`（session_code） |
| `join_team(account_id, state_token)` | 加入邀请企业（未激活用户激活并加入） |
| `reject_to_join_team(account_id, state_token)` | 拒绝加入邀请企业 |
| `logoff_team(headers)` | 个人退出企业 |
| `dismiss_team(cookie, account_id, union_id, verification_code, verification_session_id)` | 解散团队（需要 MFA 验证 + 解散验证码） |
| `gen_auth_code(account_id, union_id)` | 生成授权码（用于跳转 目标系统 页面） |
| `redirect_by_auth_code(auth_code)` | 通过授权码跳转 目标系统 页面，返回 302 和 `session_token` Cookie |
| `get_user_detail(headers)` | 获取用户详情（account_user 信息） |
| `modify_username(headers, user_name)` | 修改个人昵称 |
| `modify_mobile(headers, mobile)` | 修改个人手机号 |
| `get_relations_by_mobile(headers, aud, mobile)` | 通过手机号查询 B 端账号列表及 handshake 列表 |
| `get_team_list_by_mobile(headers, aud, mobile)` | 通过手机号查询团队列表（切换企业场景） |
| `get_initialized_users(headers, union_id)` | 查询未激活企业账号详情 |
| `init_internal_headers_of_assistant_app(token, account_id, union_id)` | 初始化智能助手内部请求头 |

---

## 五、团队创建流程

> 🏷️ **业务域**：`assistant_app` | **子域**：`team-create / create-flow / session-code` | **适用场景**：团队创建测试、创建流程验证

**完整创建流程（10步）：**

```
1. get_team_authorize_uri(mobile)       → 获取 state_token（创建用）
2. create_team_for_assistant_app(state_token) → 创建团队，返回 code + account_uid
3. get_v1_team_ttoken(account_id)       → 获取 t-token（租户级）
4. get_v1_team_utoken_by_code(code)     → 通过 code 换取 u-token（用户级）
5. get_team_authorize(phone)            → 获取 state_token（选择企业用）
6. get_account_info(account_id, state_token) → 获取企业关联详情
7. login_team(account_id, state_token)  → 进入企业，返回新 code
8. get_v1_team_utoken_by_code(code)     → 再次换取 u-token
9. init_internal_headers_of_assistant_app(token, account_id, union_id) → 初始化请求头
10. get_user_detail(headers)            → 获取用户信息，验证状态为 Enabled
```

**关键约束：**
- `session_code` 只能使用一次，重复使用返回 400
- 创建团队时 `name`（团队名）和 `company_name`（企业名）不能为空，否则返回 400
- `state_token` 为空时创建团队返回 400
- 只有智能助手应用的租户（`app_type=6`）才能获取 t-token，非智能助手租户返回 400

---

## 六、团队加入与激活流程

> 🏷️ **业务域**：`assistant_app` | **子域**：`join-team / activate / initialized / enabled` | **适用场景**：团队加入测试、用户激活流程验证

**未激活用户加入团队流程：**

```
1. 管理员通过 create_user_v2 创建用户（状态为 Initialized）
2. get_team_authorize(phone)            → 获取 state_token
3. get_account_info(account_id, state_token) → 查看企业关联详情
4. join_team(account_id, state_token)   → 加入邀请企业（激活并加入），返回 code
5. get_team_authorize(phone)            → 重新获取 state_token
6. login_team(account_id, state_token)  → 进入企业
7. get_v1_team_utoken_by_code(code)     → 换取 u-token
8. get_user_detail(headers)             → 验证状态变为 Enabled
```

**拒绝加入流程：**
- 调用 `reject_to_join_team` 后，用户状态保持 `Initialized`
- 拒绝后直接调用 `join_team` 返回 400（需要重新发送激活邀请）
- 拒绝后调用 `login_team` 返回 400（未激活用户无法直接登录）

---

## 七、团队解散流程（含 MFA 验证）

> 🏷️ **业务域**：`assistant_app` | **子域**：`dismiss-team / mfa / admin-auth / account-dismiss` | **适用场景**：团队解散测试、MFA 验证流程验证

解散团队需要两步验证：先完成 MFA 管理员认证，再发送解散验证码。

```
1. gen_auth_code(account_id, union_id)  → 生成授权码
2. redirect_by_auth_code(auth_code)     → 跳转 目标系统 页面，获取 session_token Cookie
3. send_sms_code_for_mfa(event="admin_auth", mobile) → 发送 MFA 验证码
4. get_verify_sms_code(event="admin_auth", mobile)   → 获取 MFA 验证码
5. verify_sms_code_for_mfa(cookie, event, verification_code, verification_session_id) → MFA 验证
6. send_verification_code_for_dismiss(event="account_dismiss", mobile) → 发送解散验证码
7. get_verify_sms_code(event="account_dismiss", mobile) → 获取解散验证码
8. dismiss_team(cookie, account_id, union_id, verification_code, verification_session_id) → 解散团队
```

**关键字段：**
- `event="admin_auth"`：MFA 管理员认证事件
- `event="account_dismiss"`：账号解散事件
- `verificationSessionId`：验证会话 ID，由发送验证码接口返回
- `session_token`：从 `redirect_by_auth_code` 响应的 `Set-Cookie` 中提取

---

## 八、用户状态体系

> 🏷️ **业务域**：`assistant_app` | **子域**：`user-status / initialized / enabled / account-status` | **适用场景**：用户状态验证、激活流程测试

| 状态值 | 含义 | 触发条件 |
|--------|------|---------|
| `Initialized` | 未激活 | 管理员创建用户后的初始状态；用户拒绝加入后保持此状态 |
| `Enabled` | 已激活/正常 | 用户通过 `join_team` 加入企业后变为此状态 |

**状态相关字段：**
- `account_status`：企业账号状态，值为 `2` 表示创建人（owner）状态
- `ext_status`：用户在企业中的扩展状态，`Enabled` 表示正常，`Initialized` 表示未激活

---

## 九、handshake 关系体系

> ⚠️ **消歧**：智能助手体系中的 `handshake` 指**用户与企业的关联关系数据结构**（通过 `get_relations_by_mobile` 查询）；登录体系中的 `handshake` 指用户接受企业邀请并激活账号的过程，见 [glossary_login.md](glossary_login.md)；文档体系中的 `handshake` 见 [glossary_doc.md](glossary_doc.md)。

> 🏷️ **业务域**：`assistant_app` | **子域**：`handshake / relations / interlink / get-account-info` | **适用场景**：企业关联关系查询、邀请处理测试

handshake 是智能助手中描述用户与企业关联关系的核心概念。

**`get_relations_by_mobile` 返回结构：**
```json
{
  "data": {
    "relations": [
      {
        "ext_id": "union_id",
        "ext_status": "Enabled",
        "account": {
          "id": "account_id",
          "name": "企业名称"
        }
      }
    ]
  }
}
```

**`get_account_info` 返回结构：**
```json
{
  "interlink_relation_info_items": [
    {
      "account": {"id": "account_id", "account_status": 2},
      "ext_id": "union_id",
      "ext_status": "Enabled"
    }
  ],
  "person": {
    "mobile": "+86 13800138000"
  }
}
```

**使用场景区分：**
- `get_account_info`（有 `account_id`）：处理邀请场景，查看特定企业的邀请详情
- `get_account_info`（无 `account_id`）：登录场景，查看用户所有关联企业
- `get_relations_by_mobile`：通过手机号查询 B 端账号列表（需要 a-token）
- `get_team_list_by_mobile`：切换企业场景，查询用户所属团队列表

---

## 十、图片安全审核体系

> 🏷️ **业务域**：`assistant_app` | **子域**：`image-audit / cos / avatar / safe-check` | **适用场景**：头像上传测试、图片安全审核验证

| 接口 | 说明 |
|------|------|
| `get_img_auth_of_account(state_token)` | 获取团队头像上传的 COS 授权信息，返回 `cos_url` |
| `get_safe_check_status(state_token, img_url)` | 获取图片安全审核状态，返回 `status`（0=待审核，1=通过） |
| `upload_avatar_for_person(state_token, avatar_url)` | 上传个人头像，返回 `cos_id` |
| `get_async_status(async_type, entity_id)` | 查询异步任务状态（如头像上传结果），`async_type="avatar_upload"` |

**注意：** 使用 u-token 调用 `get_img_auth_of_account` 返回 400，需使用 `state_token`。

---

## 十一、角色体系

> 🏷️ **业务域**：`assistant_app` | **子域**：`role / assistant_app-admin / role-id` | **适用场景**：角色权限测试、管理员角色验证

| 角色 ID | 角色名称 | 说明 |
|---------|---------|------|
| `1` | 目标系统 超级管理员 | 目标系统 平台的超级管理员角色 |
| `300000` | 智能助手管理员 | 智能助手应用的管理员角色 |

**角色操作接口：**
- `get_role_list(with_role_belong=True)`：查询租户角色列表
- `add_member_for_role(role_id, union_ids)`：为角色添加成员

---

## 十二、越权测试场景

> 🏷️ **业务域**：`assistant_app` | **子域**：`unauthorized / cross-tenant / security` | **适用场景**：越权场景识别、安全测试用例生成

| 场景 | 预期结果 |
|------|---------|
| 创建人用自己的 state_token 调用 `get_account_info(account_id=自己的企业)` | 返回 400（创建人已在企业中，不能再处理邀请） |
| 用租户 A 的 state_token 查询租户 B 的企业信息 | 返回 400 |
| 用租户 B 的 state_token 加入租户 A 的企业 | 返回 400 |
| 用租户 A 的 state_token 加入租户 B 的企业 | 返回 400 |
| 未激活用户直接调用 `login_team` | 返回 400 |
| 非智能助手应用租户获取 t-token | 返回 400 |
| u-token 为空时查询企业信息 | 返回 401 |

---

## 十三、测试数据规范

> 🏷️ **业务域**：`assistant_app` | **子域**：`test-data / virtual-phone / test-account` | **适用场景**：智能助手测试数据准备、测试账号初始化

**智能助手专用手机号生成：**
```python
from libs.function.tools import rand_phone_num_for_assistant_app
phone = rand_phone_num_for_assistant_app()  # 生成智能助手专用测试手机号（虚拟号）
```

**注意：** 智能助手场景中创建团队时需使用虚拟手机号（`rand_phone_num_for_assistant_app`），真实手机号不能创建，因为私钥为拨测私钥。

**测试账号初始化：**
```python
super_acc = self.get_account_new(account_type="assistant_app_team", app_type=6, role=1)
# super_acc[0] = phone
# super_acc[2] = account_id
# super_acc[3] = union_id
```

---

## 十四、接口速查表

> 🏷️ **业务域**：`assistant_app` | **子域**：`api-path / quick-reference` | **适用场景**：智能助手接口速查、测试用例生成、RAG 召回增强

| 接口方法 | 说明 | 所需 Token |
|---------|------|-----------|
| `get_team_authorize_uri(mobile)` | 获取创建团队授权 URI | 无 |
| `get_team_authorize(phone)` | 选择账号申请 | 无 |
| `create_team_for_assistant_app(state_token, ...)` | 创建团队 | state_token |
| `get_v1_team_ttoken(account_id)` | 获取 t-token | 无（内部接口） |
| `get_v1_team_utoken(account_uid, union_id)` | 获取 u-token | 无（内部接口） |
| `get_v1_team_utoken_by_code(session_code)` | 通过 code 换取 u-token | 无 |
| `get_v1_team_atoken()` | 获取 a-token | 无（内部接口） |
| `get_account_info(state_token, account_id)` | 获取企业关联详情 | state_token |
| `login_team(account_id, state_token)` | 进入企业 | state_token |
| `join_team(account_id, state_token)` | 加入邀请企业 | state_token |
| `reject_to_join_team(account_id, state_token)` | 拒绝加入企业 | state_token |
| `logoff_team(headers)` | 个人退出企业 | u-token |
| `dismiss_team(cookie, ...)` | 解散团队 | u-token + cookie |
| `gen_auth_code(account_id, union_id)` | 生成授权码 | 无（内部接口） |
| `redirect_by_auth_code(auth_code)` | 通过授权码跳转 目标系统 | 无 |
| `get_user_detail(headers)` | 获取用户详情 | u-token |
| `modify_username(headers, user_name)` | 修改个人昵称 | u-token |
| `modify_mobile(headers, mobile)` | 修改个人手机号 | u-token |
| `get_relations_by_mobile(headers, aud, mobile)` | 查询手机号关联企业列表 | a-token |
| `get_team_list_by_mobile(headers, aud, mobile)` | 查询团队列表（切换企业） | a-token |
| `get_initialized_users(headers, union_id)` | 查询未激活账号详情 | t-token |
| `get_account_info_of_team(headers, mobile)` | 查询企业信息 | u-token |
| `get_img_auth_of_account(state_token)` | 获取头像上传 COS 授权 | state_token |
| `get_safe_check_status(state_token, img_url)` | 获取图片安全审核状态 | state_token |
| `upload_avatar_for_person(state_token, avatar_url)` | 上传个人头像 | u-token |
| `get_async_status(async_type, entity_id)` | 查询异步任务状态 | u-token |
| `get_role_list(with_role_belong)` | 查询角色列表 | 无 |
| `add_member_for_role(role_id, union_ids)` | 为角色添加成员 | 无 |
| `send_sms_code_for_mfa(event, mobile)` | 发送 MFA 验证码 | u-token |
| `verify_sms_code_for_mfa(cookie, event, ...)` | 校验 MFA 验证码 | cookie |
| `send_verification_code_for_dismiss(event, mobile)` | 发送解散验证码 | u-token |

---

## 十五、智能助手术语速查表

> 🏷️ **业务域**：`assistant_app` | **子域**：`quick-reference` | **适用场景**：术语速查、RAG 召回增强

| 术语 | 英文/代码 | 一句话解释 |
|------|----------|----------|
| 智能助手客户端 | `YuanBaoClient` | 智能助手场景专用测试客户端，封装所有智能助手相关接口 |
| 智能助手应用标识 | `app="assistant_app"` / `app_type=6` | 智能助手企业版的应用类型标识 |
| 智能助手业务应用 | `assistant_app-biz` | 智能助手业务应用名称，用于初始化客户端 |
| 团队 | `Team` | 智能助手中的企业组织单元，等同于 目标系统 租户 |
| 团队 ID | `account_uid` | 团队/企业的唯一标识，即 目标系统 的 account_id |
| 状态令牌 | `state_token` | 授权流程中的临时令牌，用于创建/加入/登录团队；登录体系中同名术语见 [glossary_login.md](glossary_login.md) |
| 会话码 | `session_code` | 创建/加入团队后返回的一次性 code，用于换取 u-token |
| Token 体系 | `a-token` / `t-token` / `u-token` | 智能助手场景：a-token 查企业列表，t-token 管理员操作，u-token 用户操作；通用定义见 [glossary_token_auth.md](glossary_token_auth.md) |
| 企业关联详情 | `interlink_relation_info_items` | 用户与各企业关联关系的列表 |
| 未激活状态 | `Initialized` | 管理员创建用户后或用户拒绝邀请后的状态 |
| 已激活状态 | `Enabled` | 用户加入企业后的正常状态 |
| 创建人状态 | `account_status=2` | 企业创建人的账号状态值 |
| 加入企业 | `join_team` | 未激活用户接受邀请并激活加入企业 |
| 拒绝加入 | `reject_to_join_team` | 用户拒绝企业邀请，状态保持 Initialized |
| 退出企业 | `logoff_team` | 用户主动退出企业 |
| 解散团队 | `dismiss_team` | 创建人解散整个团队，需要 MFA + 解散验证码 |
| MFA 管理员认证 | `event="admin_auth"` | 解散团队前的管理员身份验证事件 |
| 解散事件 | `event="account_dismiss"` | 解散团队时的验证码事件类型 |
| 智能助手管理员角色 | `role_id="300000"` | 智能助手应用的管理员角色 ID |
| 虚拟手机号 | `rand_phone_num_for_assistant_app()` | 智能助手测试专用虚拟手机号生成函数 |
| COS 授权 | `cos_url` / `cos_id` | 腾讯云对象存储的上传授权信息 |
| 图片审核状态 | `status=0/1` | 0=待审核，1=通过 |
| 切换企业 | `get_team_list_by_mobile` | 查询用户所属团队列表，用于企业间切换 |
| handshake 列表 | `relations` | 通过手机号查询的用户与企业关联关系列表 |

---

## 十六、反向索引：场景 → 术语映射

> 🏷️ **业务域**：`assistant_app` | **子域**：`reverse-index` | **适用场景**：RAG 召回增强、场景驱动术语查询
>
> **使用方式**：当你知道智能助手相关测试场景但不确定涉及哪些术语时，从场景出发查找对应术语。

| 测试场景 | 涉及术语 | 关键字段/接口 |
|---------|---------|-------------|
| 创建智能助手企业团队 | Team、state_token、session_code、create_team_for_assistant_app | `get_team_authorize_uri`、`create_team_for_assistant_app`、`account_uid` |
| 未激活用户接受邀请加入团队 | join_team、Initialized → Enabled、state_token | `join_team`、`ext_status=Enabled`、`get_account_info` |
| 用户拒绝加入团队邀请 | reject_to_join_team、Initialized | `reject_to_join_team`、`ext_status=Initialized` |
| 用户登录已有团队 | login_team、state_token、session_code | `get_team_authorize`、`login_team`、`get_v1_team_utoken_by_code` |
| 解散智能助手团队（含 MFA 验证） | dismiss_team、MFA、auth_code、session_token | `gen_auth_code`、`redirect_by_auth_code`、`admin_auth`、`account_dismiss` |
| 获取智能助手应用级 Token | a-token、YuanBaoClient | `get_v1_team_atoken()`、`app_type=6` |
| 获取智能助手租户级 Token | t-token、account_uid | `get_v1_team_ttoken(account_id)`、只有 app_type=6 可获取 |
| 获取智能助手用户级 Token | u-token、session_code | `get_v1_team_utoken_by_code(session_code)`、code 只能用一次 |
| 通过手机号查询用户关联企业 | handshake 关系、get_relations_by_mobile | `a-token`、`get_relations_by_mobile`、`interlink_relation_info_items` |
| 查询用户所有关联企业（切换企业） | get_team_list_by_mobile、handshake 关系 | `a-token`、`get_team_list_by_mobile` |
| 上传团队/个人头像 | COS 授权、图片安全审核 | `get_img_auth_of_account`、`get_safe_check_status`、`status=1` |
| 为用户分配智能助手管理员角色 | 角色体系、智能助手管理员 | `role_id="300000"`、`add_member_for_role` |
| 越权：用 A 的 state_token 操作 B 的企业 | 越权测试场景 | 返回 400 |
| 越权：未激活用户直接登录 | 越权测试场景、Initialized | `login_team` → 返回 400 |
| 越权：非智能助手租户获取 t-token | 越权测试场景、t-token | `get_v1_team_ttoken` → 返回 400 |
| 准备智能助手测试账号 | 测试数据规范、虚拟手机号 | `rand_phone_num_for_assistant_app()`、`account_type="assistant_app_team"` |
| 修改用户昵称/手机号 | modify_username、modify_mobile | `u-token`、`modify_username`、`modify_mobile` |
| 用户主动退出企业 | logoff_team | `u-token`、`logoff_team` |

---

*最后更新时间：2026-03-30*
