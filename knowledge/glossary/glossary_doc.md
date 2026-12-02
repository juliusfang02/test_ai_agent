---
title: "目标系统 文档（Doc）B端/C端体系术语"
version: "2.0.0"
last_updated: "2026-03-30"
domain: "目标系统"
doc_type: "glossary"
parent: "project_glossary.md"
tags:
  - targetsys
  - 文档
  - Doc
  - B端
  - C端
  - DocClient
  - doc-c
  - social_type
  - source_ext_id
keywords:
  - 文档
  - DocClient
  - doc-c
  - doc
  - social_type
  - social_value
  - source_ext_id
  - client_id
  - is_client_id_of_c
  - get_accounts_for_doc
  - select_account
  - run_handshake_for_doc
  - get_v1_person_token_for_doc
  - get_utoken_for_b
  - introspect_token_for_doc
  - gen_auth_code_for_doc
  - session_token
  - auth_code
  - in_handshake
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
      note: "文档场景中不直接使用 state_token 术语，而是通过 bind_phone_for_doc/verify_sms_code_for_doc 等接口返回的 token 来驱动流程"
    - term: "auth_code"
      note: "本文中 auth_code 是文档 B 端授权码免登场景中生成的一次性授权码；智能助手体系中同名术语见 glossary_assistant_app.md"
---

# 目标系统 文档（Doc）B端/C端体系术语

> **所属词典**：[目标系统 业务术语词典](project_glossary.md)
> **本文覆盖**：文档场景概述、DocClient 客户端、client_id 判断、文档登录流程（C端/B端）、握手处理、授权码免登、换绑手机号、验证码 event 类型、接口速查、测试场景分类

---

## 一、文档场景概述

> 🏷️ **业务域**：`doc` | **子域**：`doc-overview / b-end / c-end / client-id` | **适用场景**：需求分析、文档场景理解、B端/C端身份区分

文档（Doc）是 目标系统 接入的一类应用，其特殊性在于**同一用户可能同时具有 B 端企业身份和 C 端个人身份**，登录后需要根据 `client_id` 判断返回哪种类型的 token。

| 维度 | B 端（企业版） | C 端（个人版） |
|------|------------|------------|
| 身份类型 | 企业员工（enterprise） | 个人用户（personal） |
| 账号来源 | 企业管理员创建并邀请 | 手机号绑定自动创建 |
| Token 获取 | `get_utoken_for_b(session_code)` | `get_v1_person_token_for_doc(app, code)` |
| 用户标识 | `union_id`（企业内唯一） | `person_id`（个人账户唯一） |
| 典型 app 值 | `doc`（B 端） | `doc-c`（C 端） |
| 账号类型字段 | `account_type = "enterprise"` | `account_type = "personal"` |

---

## 二、DocClient（文档客户端）

> 🏷️ **业务域**：`doc` | **子域**：`doc-client / test-client / api-wrapper` | **适用场景**：文档测试用例生成、接口方法查询

```
定义：专为文档场景封装的测试客户端，继承自 ApiClientBase
初始化方式：
  - 无账号（C 端匿名）：DocClient(auth_type=[])
  - 有账号（B 端管理员）：DocClient(acc=super_acc, auth_type=["cgi", "openapi", "u-openapi"], app="doc")
  - 完整权限：DocClient(acc=super_acc, auth_type=["cgi", "openapi", "u-openapi", "internal"], app="doc")
核心方法：
  - bind_phone_for_doc：绑定手机号（C 端注册/绑定）
  - unbind_phone_for_doc：解绑手机号
  - rebind_phone_for_doc：换绑手机号
  - send_sms_code_for_doc：发送验证码（绑定/解绑/换绑场景）
  - send_sms_code_for_doc_login：发送登录验证码
  - verify_sms_code_for_doc：校验短信验证码，返回 state_token
  - get_accounts_for_doc：获取企业列表（含 code/client_id/accounts）
  - select_account：选择企业账号，返回 code
  - run_handshake_for_doc：处理邀请（accept/reject）
  - get_v1_person_token_for_doc：获取 C 端用户 u-token
  - get_utoken_for_b：获取 B 端用户 u-token
  - introspect_token_for_doc：校验 token 有效性
  - gen_auth_code_for_doc：生成 B 端授权码（免登）
  - redirect_by_auth_code_for_doc：通过授权码跳转 目标系统 页面
  - delete_test_person_of_doc：删除测试产生的个人账户
  - is_client_id_of_c：判断 client_id 是否属于 C 端
```

---

## 三、client_id 与 is_client_id_of_c

> 🏷️ **业务域**：`doc` | **子域**：`client-id / b-end / c-end / token-routing` | **适用场景**：登录后 token 类型判断、测试用例生成

```
定义：get_accounts_for_doc 接口返回的字段，标识当前登录用户所属的客户端类型
判断方法：is_client_id_of_c(client_id)
  - 返回 True：client_id 属于 C 端（个人账号），应使用 get_v1_person_token_for_doc 获取 token
  - 返回 False：client_id 属于 B 端（企业账号），应使用 get_utoken_for_b 获取 token
  - client_id 为空时：默认视为 C 端
使用场景：
  - 登录后根据 client_id 决定调用哪个 token 接口
  - 校验 token 时，C 端 active=True，B 端 active=False（doc-c 场景）
```

---

## 四、doc_app（文档应用标识）

> 🏷️ **业务域**：`doc` | **子域**：`doc-app / app-identifier / b-end / c-end` | **适用场景**：文档应用标识查询、token 校验

```
定义：文档场景下的应用标识，用于区分 B 端和 C 端
常见值：
  - "doc-c"：C 端个人版文档应用
  - "doc"：B 端企业版文档应用
使用场景：
  - 获取 C 端 token 时作为 app 参数传入：get_v1_person_token_for_doc(doc_app, code, redirect_uri)
  - 校验 token 时，响应中 client_code 应与 doc_app 一致
校验逻辑：
  - introspect_token_for_doc 返回 client_code == doc_app
```

---

## 五、source_ext_id（外部来源标识）

> 🏷️ **业务域**：`doc` | **子域**：`source-ext-id / wechat / external-id` | **适用场景**：文档绑定测试、外部账号关联验证

```
定义：文档场景中标识用户来源的外部 ID，通常为微信 unionId 的测试替代值
格式：test_wechat_unionid_{union_id} 或 {account_id}@{union_id}
使用场景：
  - 绑定手机号时传入，关联个人账户与外部账号
  - 换绑手机号时传入，格式为 {account_id}@{union_id}
  - 解绑手机号时传入，用于验证解绑权限
注意：source_ext_id 是文档场景特有参数，普通 目标系统 场景不需要
```

---

## 六、social_type / social_value（社交账号类型/值）

> 🏷️ **业务域**：`doc` | **子域**：`social-type / social-value / mobile / wechat` | **适用场景**：文档绑定接口测试、社交账号参数查询

```
定义：文档绑定接口中标识社交账号类型和值的参数
social_type 常见值：
  - "mobile"：手机号
  - "wechat"：微信账号
social_value 格式：
  - 手机号："+86 {phone}"（含国家码和空格）
  - 微信：union_id 字符串
使用场景：
  - bind_phone_for_doc(social_type, social_value, source_ext_id)
  - unbind_phone_for_doc(social_type, social_value, person_id, source_ext_id)
  - rebind_phone_for_doc(social_type, social_value, source_ext_id)
```

---

## 七、文档登录流程（C 端个人，登录即注册）

> 🏷️ **业务域**：`doc` | **子域**：`c-end-login / register / bind-phone` | **适用场景**：C 端登录测试、登录即注册流程验证

```
场景：全新用户，手机号未绑定任何账号
流程：
  1. bind_phone_for_doc(social_type="mobile", social_value, source_ext_id)
     → 返回 state_token
  2. send_sms_code_for_doc(state_token, phone)  # event="bind"
  3. get_verify_sms_code(event="bind", mobile)
  4. verify_sms_code_for_doc(state_token, code)  # check_code=[400, 200]
  5. send_sms_code_for_doc_login(phone)
     → 返回新 state_token
  6. get_verify_sms_code(event="login", mobile)
  7. verify_sms_code_for_doc(state_token, code)
     → 返回新 state_token
  8. get_accounts_for_doc(state_token)
     → 返回 code（C 端直接返回）
  9. get_v1_person_token_for_doc(doc_app, code, redirect_uri)
     → 返回 access_token + person_id
  10. introspect_token_for_doc(token)
      → 验证 active=True, client_code=doc_app
```

---

## 八、文档登录流程（B 端企业员工）

> 🏷️ **业务域**：`doc` | **子域**：`b-end-login / enterprise-employee / select-account` | **适用场景**：B 端登录测试、企业员工登录流程验证

```
场景：企业管理员已创建用户，用户首次登录
流程：
  1. send_sms_code_for_doc_login(phone)
     → 返回 state_token
  2. get_verify_sms_code(event="login", mobile)
  3. verify_sms_code_for_doc(state_token, code)
     → 返回 state_token
  4. select_account(account_id, state_token)
     → 返回 code + client_id
  5. get_utoken_for_b(session_code=code)
     → 返回 access_token
  6. get_userinfo_v1(headers)
     → 验证 account_id, union_id, account_type="enterprise"
```

---

## 九、文档握手（run_handshake_for_doc）

> ⚠️ **消歧**：本文中「握手」指**文档场景中用户接受或拒绝企业邀请的操作**；登录体系中的握手指通过短信/邮箕验证激活账号，见 [glossary_login.md](glossary_login.md)；智能助手体系中的 handshake 关系见 [glossary_assistant_app.md](glossary_assistant_app.md)。

> 🏷️ **业务域**：`doc` | **子域**：`handshake / invitation / accept / reject` | **适用场景**：文档邀请激活测试、握手流程验证

```
定义：文档场景中处理企业邀请的接口，用户决定接受或拒绝加入企业
参数：
  - action：操作类型
    - "accept"：同意加入企业
    - "reject"：拒绝加入企业
  - account_id：目标企业 ID
  - state_token：当前登录会话 token
触发场景：
  - 企业管理员创建用户后，用户首次登录时触发
  - get_accounts_for_doc 返回的 accounts 列表中，in_handshake=True 时需要处理
处理结果：
  - accept：用户状态变为 Enabled，可正常使用企业功能
  - reject：用户状态保持 Initialized，无法使用企业功能
相关字段：
  - in_handshake：accounts 列表中的字段，True 表示该企业有待处理的邀请
```

---

## 十、文档 B 端授权码免登（gen_auth_code_for_doc）

> ⚠️ **消歧**：本文中 `auth_code` 是**文档 B 端免密登录场景中生成的一次性授权码**；智能助手体系中的 `auth_code` 是用于跳转 目标系统 页面触发 MFA 验证的授权码，见 [glossary_assistant_app.md](glossary_assistant_app.md)。

> 🏷️ **业务域**：`doc` | **子域**：`auth-code / b-end-free-login / session-token` | **适用场景**： B 端免登测试、授权码越权场景识别

```
定义：B 端管理员通过授权码实现免密登录 目标系统 的机制
流程：
  1. gen_auth_code_for_doc(account_id, union_id)
     → 返回 auth_code
  2. redirect_by_auth_code_for_doc(auth_code)
     → 返回 302 重定向，响应头包含 Set-Cookie(session_token) 和 Location
  3. 从 Cookie 中提取 session_token
  4. 使用 session_token 调用 get_account_user_api 获取用户详情
越权场景：
  - 使用 account_id_a 的 service 为 union_id_b（其他租户用户）生成授权码
  - 预期返回 400（越权拒绝）
```

---

## 十一、文档换绑手机号（rebind_phone_for_doc）

> 🏷️ **业务域**：`doc` | **子域**：`rebind / mobile / verify-origin / verify-new` | **适用场景**：换绑手机号测试、双验证流程验证

```
定义：文档场景中更换绑定手机号的操作，需要验证原手机号和新手机号
流程：
  1. rebind_phone_for_doc(social_type="mobile", social_value=新手机号, source_ext_id)
     → 返回 state_token
  2. send_sms_code_for_doc(state_token, 原手机号)  # event="rebind_verify_origin_mobile"
  3. get_verify_sms_code(event="rebind_verify_origin_mobile", mobile=原手机号)
  4. verify_sms_code_for_doc(state_token, code)  # 验证原手机号
  5. send_sms_code_for_doc(state_token, 新手机号)  # event="rebind_verify_new_mobile"
  6. get_verify_sms_code(event="rebind_verify_new_mobile", mobile=新手机号)
  7. verify_sms_code_for_doc(state_token, code)  # 验证新手机号
换绑 event 类型：
  - rebind_verify_origin_mobile：验证原手机号
  - rebind_verify_new_mobile：验证新手机号
```

---

## 十二、文档场景验证码 event 类型汇总

> 🏷️ **业务域**：`doc` | **子域**：`sms-event / verification-code / event-type` | **适用场景**：文档验证码场景识别、测试用例生成

| event 值 | 场景 | 说明 |
|---------|------|------|
| `login` | 登录 | 发送登录验证码 |
| `bind` | 绑定手机号 | 首次绑定手机号 |
| `unbind` | 解绑手机号 | 解除手机号绑定 |
| `rebind_verify_origin_mobile` | 换绑-验证原手机号 | 换绑第一步，验证原手机号 |
| `rebind_verify_new_mobile` | 换绑-验证新手机号 | 换绑第二步，验证新手机号 |
| `invitation` | 邀请激活 | 通过短信邀请链接激活账号 |

---

## 十三、文档场景接口速查

> 🏷️ **业务域**：`doc` | **子域**：`api-path / quick-reference` | **适用场景**：文档接口速查、测试用例生成、RAG 召回增强

| 功能 | 接口方法 | 说明 |
|------|---------|------|
| 绑定手机号 | `bind_phone_for_doc` | C 端注册/绑定，返回 state_token |
| 解绑手机号 | `unbind_phone_for_doc` | 需传 person_id，返回 state_token |
| 换绑手机号 | `rebind_phone_for_doc` | 需验证原手机号和新手机号 |
| 发送验证码（绑定/解绑） | `send_sms_code_for_doc` | 需传 state_token |
| 发送验证码（登录） | `send_sms_code_for_doc_login` | 直接传 phone，返回 state_token |
| 校验验证码 | `verify_sms_code_for_doc` | 返回新 state_token |
| 获取企业列表 | `get_accounts_for_doc` | 返回 code/client_id/accounts |
| 选择企业 | `select_account` | 返回 code + client_id |
| 处理邀请 | `run_handshake_for_doc` | action=accept/reject |
| 获取 C 端 token | `get_v1_person_token_for_doc` | 返回 access_token + person_id |
| 获取 B 端 token | `get_utoken_for_b` | 返回 access_token |
| 校验 token | `introspect_token_for_doc` | 返回 active + client_code |
| 生成 B 端授权码 | `gen_auth_code_for_doc` | 返回 auth_code |
| 授权码跳转 | `redirect_by_auth_code_for_doc` | 返回 302 + session_token |
| 获取 B 端用户信息 | `get_userinfo_v1` | 需传 Bearer token |
| 删除测试个人账户 | `delete_test_person_of_doc` | 清理测试数据 |
| 判断 C 端 client_id | `is_client_id_of_c` | 返回 True/False |

---

## 十四、文档测试场景分类

> 🏷️ **业务域**：`doc` | **子域**：`test-scenario / positive / unauthorized` | **适用场景**：文档测试场景识别、越权场景识别

### 正向场景

| 场景 | 说明 | 关键验证点 |
|------|------|----------|
| C 端登录即注册 | 全新手机号绑定后登录 | active=True, client_code=doc-c |
| B 端企业员工登录 | 已有企业账号，选择企业登录 | account_type=enterprise |
| B 端用户绑定手机号后 C 端登录 | B 端用户绑定手机号，从 C 端入口登录 | 根据 client_id 判断 token 类型 |
| B 端新用户激活（接受邀请） | 管理员创建用户，用户登录后接受邀请 | in_handshake=False, status=Enabled |
| B 端新用户拒绝邀请 | 管理员创建用户，用户登录后拒绝邀请 | status=Initialized |
| 换绑手机号 | 验证原手机号后绑定新手机号 | 新手机号可正常登录 |
| B 端授权码免登 | 管理员通过授权码免密登录 | 302 重定向，session_token 有效 |

### 越权场景

| 场景 | 说明 | 预期结果 |
|------|------|--------|
| 跨租户生成授权码 | 用 A 租户 service 为 B 租户用户生成授权码 | 返回 400 |
| 选择非本租户账号 | 登录后选择其他租户的企业 | 返回 400 |
| 解绑非本人手机号 | 传入错误的 social_value 解绑 | 返回 200（但实际无效） |

---

## 十五、文档术语速查表

> 🏷️ **业务域**：`doc` | **子域**：`quick-reference` | **适用场景**：术语速查、RAG 召回增强

| 术语 | 英文/代码 | 一句话解释 |
|------|----------|----------|
| 文档客户端 | `DocClient` | 文档场景专用测试客户端，封装了所有文档相关接口 |
| 文档应用标识 | `doc_app` | 区分 B 端（doc）和 C 端（doc-c）的应用标识 |
| 外部来源标识 | `source_ext_id` | 文档场景中关联外部账号（如微信）的唯一标识 |
| 社交账号类型 | `social_type` | 绑定的账号类型：mobile（手机号）或 wechat（微信） |
| 社交账号值 | `social_value` | 对应 social_type 的具体值，如 "+86 13800138000" |
| 客户端类型判断 | `is_client_id_of_c` | 判断 client_id 是否属于 C 端的方法 |
| 企业列表 | `get_accounts_for_doc` | 登录后获取用户所属企业列表的接口 |
| 处理邀请 | `run_handshake_for_doc` | 用户接受（accept）或拒绝（reject）企业邀请 |
| 邀请处理中 | `in_handshake` | accounts 列表字段，True 表示有待处理的企业邀请 |
| C 端 token | `get_v1_person_token_for_doc` | 获取 C 端个人用户 access_token 的接口 |
| B 端 token | `get_utoken_for_b` | 获取 B 端企业用户 access_token 的接口 |
| 授权码 | `auth_code` | B 端免登场景中生成的一次性授权码；智能助手体系中同名术语见 [glossary_assistant_app.md](glossary_assistant_app.md) |
| 会话 token | `session_token` | 授权码跳转后从 Cookie 中获取的会话标识；智能助手体系中同名术语见 [glossary_assistant_app.md](glossary_assistant_app.md) |
| 换绑原手机验证 | `rebind_verify_origin_mobile` | 换绑流程中验证原手机号的 event 类型 |
| 换绑新手机验证 | `rebind_verify_new_mobile` | 换绑流程中验证新手机号的 event 类型 |
| 企业类型 | `account_type` | B 端用户信息中的账号类型字段，值为 "enterprise" |
| 个人账户 ID | `person_id` | C 端用户的个人账户唯一标识，从 token 响应中获取；通用定义见 [glossary_core_entities.md](glossary_core_entities.md) |
| 用户状态已启用 | `status=Enabled` | 用户接受邀请后的正常状态 |
| 用户状态初始化 | `status=Initialized` | 用户拒绝邀请或未激活时的状态 |

---

## 十六、反向索引：场景 → 术语映射

> 🏷️ **业务域**：`doc` | **子域**：`reverse-index` | **适用场景**：RAG 召回增强、场景驱动术语查询
>
> **使用方式**：当你知道文档相关测试场景但不确定涉及哪些术语时，从场景出发查找对应术语。

| 测试场景 | 涉及术语 | 关键字段/接口 |
|---------|---------|-------------|
| 全新用户通过文档 C 端登录注册 | DocClient、C 端登录、bind_phone_for_doc | `social_type="mobile"`、`source_ext_id`、`get_v1_person_token_for_doc` |
| 企业员工通过文档 B 端登录 | DocClient、B 端登录、select_account | `get_utoken_for_b`、`client_id`、`account_type="enterprise"` |
| 判断登录用户是 B 端还是 C 端 | client_id、is_client_id_of_c | `is_client_id_of_c(client_id)`、`doc_app` |
| 新用户首次登录需处理企业邀请 | 文档握手、in_handshake、run_handshake_for_doc | `in_handshake=True`、`action="accept"`、`status=Enabled` |
| 用户拒绝企业邀请 | 文档握手、in_handshake | `action="reject"`、`status=Initialized` |
| 文档 B 端管理员免密登录 | auth_code、session_token、gen_auth_code_for_doc | `gen_auth_code_for_doc`、`redirect_by_auth_code_for_doc`、`session_token` |
| 用户更换绑定手机号 | 换绑手机号、rebind_phone_for_doc | `rebind_verify_origin_mobile`、`rebind_verify_new_mobile` |
| 用户解绑手机号 | 解绑手机号、unbind_phone_for_doc | `social_type`、`social_value`、`person_id` |
| 校验 token 是否有效 | introspect_token_for_doc、doc_app | `active=True`、`client_code=doc_app` |
| 越权：跨租户生成授权码 | auth_code 越权 | 用 A 租户 service 为 B 租户用户生成 → 返回 400 |
| 越权：选择非本租户账号 | select_account 越权 | 登录后选择其他租户企业 → 返回 400 |
| 文档场景绑定微信账号 | source_ext_id、social_type | `social_type="wechat"`、`source_ext_id` |
| 验证码 event 类型识别 | 验证码 event 类型 | `login`、`bind`、`unbind`、`rebind_verify_origin_mobile` |
| 清理文档测试产生的个人账户 | delete_test_person_of_doc | `delete_test_person_of_doc` |
| 获取文档 B 端用户详情 | get_userinfo_v1、account_type | `account_type="enterprise"`、`union_id` |

---

*最后更新时间：2026-03-30*
