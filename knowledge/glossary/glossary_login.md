---
title: "目标系统 登录体系术语"
version: "2.0.0"
last_updated: "2026-03-30"
domain: "目标系统"
doc_type: "glossary"
parent: "project_glossary.md"
tags:
  - targetsys
  - 登录
  - 短信验证码
  - 企业密码
  - JWT免登
  - IDP
  - LDAP
  - SAML
  - 邮箱登录
  - 握手
  - 激活
keywords:
  - 登录
  - verificationSessionId
  - state_token
  - next.type
  - accountOptions
  - handshakeId
  - handshakeIncomplete
  - credential
  - reset_token
  - notificationType
  - handshake
  - JWT_INSTANCE_ID
  - idp_instance
  - domain
  - LOGIN_SUCCESS
  - ACCOUNT_OPTIONS
  - ACCOUNT_RESET_PASSWORD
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
      note: "本文中 state_token 是登录流程中短信验证码验证后返回的临时令牌，用于后续选择企业等操作；与智能助手体系中的 state_token（授权流程临时令牌）不同，见 glossary_assistant_app.md"
---

# 目标系统 登录体系术语

> **所属词典**：[目标系统 业务术语词典](project_glossary.md)
> **本文覆盖**：登录方式总览、登录流程核心概念、企业密码、握手激活、JWT 免登、IDP 认证源、企业域名、登录接口速查、登录测试场景

---

## 一、登录方式总览

> 🏷️ **业务域**：`login` | **子域**：`sms-login / pwd-login / jwt-login / idp-login / email-login / handshake` | **适用场景**：需求分析、登录流程测试、登录方式识别

| 登录方式 | 说明 | 适用场景 | 核心接口 |
|---------|------|---------|--------|
| **短信验证码登录** | 手机号 + 短信验证码 | C端/B端通用 | `POST /v1/authn/sms` |
| **企业密码登录** | 用户名/邮箱 + 企业密码 | B端企业用户 | `POST /v1/authn/enterprise_pwd` |
| **邮箱验证码登录** | 邮箱 + 邮箱验证码 | B端邮箱用户 | `POST /v1/authn/email` |
| **JWT 免登** | 企业私钥签名的 JWT | 企业 SSO 免登 | `GET /v1/sso/jwtp/...` |
| **IDP SSO 登录** | 第三方认证源（LDAP/SAML）账号密码 | 企业配置了 IDP 的场景 | `POST /v1/authn/idp` |
| **邀请链接激活** | 点击邀请链接 + 验证码/邮箱激活 | 新用户首次激活 | `POST /v1/authn/handshakes` |

---

## 二、登录流程核心概念

> 🏷️ **业务域**：`login` | **子域**：`verification-session / next-type / account-options / handshake / credential` | **适用场景**：登录流程测试、登录状态识别、需求分析

### 2.1 verificationSessionId（验证会话ID）

```
定义：发送短信/邮箱验证码后，服务端返回的会话标识符
用途：后续验证验证码时，需要携带此 ID 以关联验证码会话
生命周期：验证码有效期内有效（通常 5 分钟）
获取方式：调用发送验证码接口后，从响应 content.verificationSessionId 中获取
使用方式：在验证验证码接口中作为参数传入
```

### 2.2 next.type（登录下一步类型）

```
定义：登录接口响应中的 next.type 字段，指示登录流程的下一步操作
常见值：
  - LOGIN_SUCCESS：登录成功，流程结束
  - ACCOUNT_OPTIONS：需要选择企业（用户在多个企业有账号）
  - ACCOUNT_RESET_PASSWORD：需要重置密码（首次登录或密码已失效）
  - HANDSHAKE_INCOMPLETE：需要完成握手（接受邀请）
```

### 2.3 accountOptions（账号选项）

```
定义：当用户在多个企业有账号时，登录接口返回的可选企业列表
结构：
  {
    "type": "ACCOUNT_OPTIONS",
    "accountOptions": {
      "accounts": [
        {"id": "企业ID", "name": "企业名称", "handshakeIncomplete": false, ...}
      ]
    }
  }
触发场景：手机号绑定了多个企业账号时
后续操作：调用 choose_account 接口选择企业
```

### 2.4 handshakeId（握手ID）

```
定义：企业邀请用户时生成的唯一标识符，用于关联邀请和被邀请用户
获取方式：
  - 从邀请短信链接中解析（?handshakeId=xxx）
  - 从邀请邮件链接中解析（invitation?handshakeId=xxx）
生命周期：邀请链接有效期内有效（通常 7 天）
使用方式：调用 accept_handshakes 接口时传入
```

### 2.5 handshakeIncomplete（握手未完成）

```
定义：账号选项中的字段，标识该企业账号是否还未完成握手（接受邀请）
值：
  - true：账号已创建但用户未接受邀请（未激活）
  - false：账号已正常激活
影响：handshakeIncomplete=true 时，需要先完成握手才能正常登录
```

### 2.6 credential（凭证）

```
定义：登录时传递的加密凭证，包含用户名/邮箱和密码的加密信息
加密方式：
  - 企业密码登录：encrypt_password_with_email(email, pwd)
  - SSO 密码登录：encrypt_password_with_sso(username, pwd)
  - IDP 登录：encrypt_password_for_idp(user, pwd)
注意：credential 是加密后的字符串，不是明文密码
```

---

## 三、企业密码（Enterprise Password）

> 🏷️ **业务域**：`login` | **子域**：`enterprise-password / password-policy / reset-password` | **适用场景**：企业密码登录测试、密码重置测试

```
生成方式：管理员调用 generate_enterprise_password 接口为用户生成
特点：
  - 系统随机生成，用户首次登录后必须重置
  - 首次登录后 next.type 为 ACCOUNT_RESET_PASSWORD
  - 重置后才能正常使用
密码策略：
  - 长度要求：通常 8-20 位
  - 复杂度要求：包含大小写字母、数字、特殊字符
  - 示例合法密码："!Tencent目标系统1"
相关接口：
  - 生成密码：generate_enterprise_password(union_id)
  - 重置密码（管理员）：reset_password_admin_v3(union_id, credential)
  - 重置密码（链接）：url_reset_for_password(reset_token, credential)
  - 获取密码策略：get_user_password_policy
```

---

## 四、reset_token（密码重置令牌）

> 🏷️ **业务域**：`login` | **子域**：`reset-token / password-reset / email-notification` | **适用场景**：密码重置测试、邮件通知测试

```
获取方式：
  1. 管理员调用 notify_user_v2 发送 PasswordResetUrl 类型通知
  2. 用户收到邮件，邮件中包含重置链接
  3. 从链接中解析 reset_token（链接格式：.../resetPwd/{reset_token}）
有效期：通常 24 小时
使用方式：
  - 验证有效性：password_reset_url_check(reset_token)
  - 执行重置：url_reset_for_password(reset_token, credential)
注意：reset_token 是一次性的，使用后立即失效
```

---

## 五、通知类型（notificationType）

> 🏷️ **业务域**：`login` | **子域**：`notification / invitation / password-reset-url` | **适用场景**：激活邀请测试、密码重置测试

```
常见类型：
  - Invitation：激活邀请（新用户加入企业的邀请通知）
  - PasswordResetUrl：密码重置链接（包含 reset_token 的邮件）
  - Password：密码通知（已废弃，调用返回 400）
使用接口：notify_user_v2(union_id, notificationType=["Invitation"])
触发场景：
  - 新用户创建后发送激活邀请
  - 用户忘记密码时发送重置链接
```

---

## 六、握手（Handshake）

> ⚠️ **消歧**：本文中「握手」指**登录体系中用户接受企业邀请并激活账号的过程**；文档体系中的握手见 [glossary_doc.md](glossary_doc.md)；智能助手体系中的 handshake 关系见 [glossary_assistant_app.md](glossary_assistant_app.md)；企业部门邀请中的握手见 [glossary_enterprise.md](glossary_enterprise.md)。

> 🏷️ **业务域**：`login` | **子域**：`handshake / invitation / activation / email-handshake` | **适用场景**：新用户激活测试、邀请流程测试

```
握手方式：
  - 手机号握手：通过短信验证码接受邀请
  - 邮箱握手：通过邮箱链接接受邀请
握手流程（手机号）：
  1. 管理员发送 Invitation 通知
  2. 用户收到短信，获取邀请链接中的 handshakeId
  3. 用户发送短信验证码（event="invitation"）
  4. 用户验证验证码获取 state_token
  5. 调用 accept_handshakes 接口完成握手
  6. 选择企业（choose_account）完成登录
握手流程（邮箱）：
  1. 管理员发送 Invitation 通知
  2. 用户收到邮件，获取邀请链接中的 handshakeId
  3. 调用 take_handshake_with_mail 接口激活邮箱
  4. 向邮箱发送验证码
  5. 使用邮箱验证码登录
相关接口：
  - 接受握手：accept_handshakes(handshakes, app)
  - 邮箱握手：take_handshake_with_mail(handshake_id, email)
```

---

## 七、JWT 免登（JWT Free Login）

> ⚠️ **消歧**：本文中「 JWT 免登」指登录体系中企业私鑰签名 JWT 实现免密登录；Token 体系中的 JWT 概念见 [glossary_token_auth.md](glossary_token_auth.md)。

> 🏷️ **业务域**：`login` | **子域**：`jwt-free-login / sso / signer / id-token` | **适用场景**： JWT 免登测试、SSO 越权场景识别

```
核心组件：
  - Signer：JWT 签名器，使用企业私钥（RSA/ES256）初始化
  - UserInfo：用户信息对象，包含 uuid、name、username、email、mobile
  - login_base_url：免登 URL 前缀，格式：/v1/sso/jwtp/{account_id}/{instance_id}/kit/{app}
  - JWT_INSTANCE_ID：JWT 实例 ID，企业在 目标系统 中配置的 JWT 实例标识
JWT 免登 URL 格式：
  {login_base_url}?id_token={企业签名的JWT}
免登流程：
  1. 企业使用 Signer.new_login_url(user_info, app) 生成免登 URL
  2. 用户访问免登 URL（GET 请求）
  3. 目标系统 验证 JWT，返回 302 重定向
  4. 重定向 Location 中包含 id_token_hint（目标系统 签发的 id_token）
  5. 用户携带 id_token_hint 完成最终登录
越权场景：
  - 租户越权：使用其他企业的 account_id 构造 login_base_url
  - 实例越权：使用其他企业的 JWT_INSTANCE_ID 构造 login_base_url
相关接口：
  - 获取 JWT SDK：get_sdks_of_jwt
  - 生成免登 URL：Signer.new_login_url(user_info, app)
```

---

## 八、IDP 认证源（Identity Provider）

> ⚠️ **消歧**：本文中 IDP 指登录体系中的认证源配置详情（LDAP/SAML 流程）；Token 体系中的 IDP 通用概念见 [glossary_token_auth.md](glossary_token_auth.md)。

> 🏷️ **业务域**：`login` | **子域**：`idp / ldap / saml / sso-login` | **适用场景**： IDP 登录测试、企业 SSO 配置验证

```
支持类型：
  - LDAP（轻量级目录访问协议）：如 OpenLDAP、Active Directory
  - SAML（安全断言标记语言）：企业 SSO 标准协议
IDP 配置参数（以 LDAP 为例）：
  - extra：LDAP 连接配置（baseDN、uri、usernameAttrs 等）
  - credentials：LDAP 管理员密码
  - uniqueName：IDP 唯一名称（如 OPENLDAP_V1）
  - agent：代理 ID
IDP 登录流程：
  1. 获取企业 IDP 列表（get_identities_for_idp）
  2. 启用 IDP（enable_idp）
  3. 检查 IDP 连通性（check_idp）
  4. 获取企业域名（get_admin_account_v3）
  5. 根据域名获取登录方式（get_sso_uri_by_domain_name）
  6. 加密 IDP 用户密码（encrypt_password_for_idp）
  7. 调用 IDP 登录接口（login_by_idp）
相关接口：
  - 获取 IDP 列表：get_identities_for_idp
  - 启用 IDP：enable_idp(idp_id)
  - 检查 IDP：check_idp(idp_id, extra, credentials, uniqueName, agent)
  - IDP 登录：login_by_idp(idp_instance_id, credential, account_id)
```

---

## 九、企业域名（Domain）

> ⚠️ **消歧**：本文中「域名」指**企业在 目标系统 中的唯一登录入口标识**（如 `xxx.account.tencent.com`）；与网络域名或 DNS 域名概念不同；企业注册中的域名配置见 [glossary_enterprise.md](glossary_enterprise.md)。

> 🏷️ **业务域**：`login` | **子域**：`domain / sso-entry / idp-entry` | **适用场景**： SSO 登录入口测试、IDP 登录配置验证

```
格式：{domain_prefix}.{domain_suffix}
  - 正式环境：{domain}.account.tencent.com
  - 预发环境：{domain}.pre-account.tencent.com
  - CI 环境：{domain}.{TEST_ENV}-account.tencent.com
获取方式：调用 get_admin_account_v3 接口，从响应 content.domain 中获取
用途：
  - 根据域名获取企业登录方式（get_sso_uri_by_domain_name）
  - IDP SSO 登录入口
```

---

## 十、登录相关接口速查

> 🏷️ **业务域**：`login` | **子域**：`api-path / quick-reference` | **适用场景**：登录接口速查、测试用例生成、RAG 召回增强

| 功能 | 接口方法 | 接口路径 | 说明 |
|------|---------|---------|------|
| 发送短信验证码 | `send_verification_code` | `POST /v1/authn/credentials/sms:send` | event="login" |
| 短信验证码登录 | `login_sms` | `POST /v1/authn/sms` | 需携带 cookie |
| 选择企业 | `choose_account` | `POST /v1/authn/account` | 需携带 state_token |
| 企业密码登录 | `login_by_enterprise_pwd` | `POST /v1/authn/enterprise_pwd` | 需加密 credential |
| 邮箱验证码登录 | `login_by_email_with_code` | `POST /v1/authn/email` | 需携带 state_token |
| IDP 登录 | `login_by_idp` | `POST /v1/authn/idp` | 需 idp_instance_id |
| 接受握手 | `accept_handshakes` | `POST /v1/authn/handshakes` | 需携带 state_token |
| 邮箱握手激活 | `take_handshake_with_mail` | `POST /v1/authn/handshakes/{id}/mail` | 邮箱激活 |
| 生成企业密码 | `generate_enterprise_password` | `POST /api/v1/accounts/users/{id}/password` | 管理员操作 |
| 重置密码（管理员）| `reset_password_admin_v3` | `PUT /api/v1/accounts/users/{id}/password` | 管理员操作 |
| 重置密码（链接）| `url_reset_for_password` | `POST /v1/authn/password/reset` | 用户自助操作 |
| 验证重置链接 | `password_reset_url_check` | `GET /v1/authn/password/reset/{token}` | 验证 reset_token |
| 发送通知 | `notify_user_v2` | `POST /admin/v2/accounts/users/{id}/notify` | 发送邀请/重置密码 |
| 获取 SSO URI | `get_sso_uri_by_domain_name` | `GET /v1/authn/sso_uri` | 根据域名获取登录方式 |
| 获取用户信息 | `get_self_v3` | `GET /api/v1/accounts/users/self` | 需携带登录 cookie |
| 获取 IDP 列表 | `get_identities_for_idp` | `GET /admin/v1/idp/instances` | 获取企业 IDP 配置 |
| 启用 IDP | `enable_idp` | `PUT /admin/v1/idp/instances/{id}/enable` | 启用认证源 |
| 检查 IDP | `check_idp` | `POST /admin/v1/idp/instances/{id}/check` | 验证 IDP 连通性 |

---

## 十一、登录测试场景分类

> 🏷️ **业务域**：`login` | **子域**：`test-scenario / positive / unauthorized` | **适用场景**：登录测试场景识别、越权场景识别

### 正向场景

| 场景 | 说明 | 关键验证点 |
|------|------|----------|
| 短信验证码登录（单企业）| 手机号只绑定一个企业 | next.type=LOGIN_SUCCESS |
| 短信验证码登录（多企业）| 手机号绑定多个企业，需选择 | next.type=ACCOUNT_OPTIONS → 选择企业 → LOGIN_SUCCESS |
| 短信验证码登录（含握手未完成）| 账号有 handshakeIncomplete=true | 需先完成握手 |
| 企业密码登录（首次）| 首次使用系统生成密码登录 | next.type=ACCOUNT_RESET_PASSWORD |
| 企业密码登录（重置后）| 重置密码后再次登录 | next.type=LOGIN_SUCCESS |
| 邮箱验证码登录 | 邮箱用户通过邮箱验证码登录 | 需先激活邮箱 |
| JWT 免登 | 企业私钥签名 JWT 免登 | URL 包含 id_token，302 重定向 |
| IDP SSO 登录 | LDAP 账号密码登录 | next.type=LOGIN_SUCCESS |
| 手机号握手激活 | 新用户通过短信接受邀请 | 握手完成后可正常登录 |
| 邮箱握手激活 | 新用户通过邮件接受邀请 | 邮箱激活后可正常登录 |
| 邮件重置密码 | 通过邮件链接重置密码 | reset_token 有效，重置后可登录 |

### 越权场景

| 场景 | 说明 | 预期结果 |
|------|------|--------|
| 无权限越权 | 清空 cookie 调用需鉴权接口 | 返回 401 |
| 租户越权 | 使用其他企业 Token 操作本企业数据 | 返回 403 |
| 角色越权 | 普通成员执行管理员操作 | 返回 403 |
| JWT 租户越权 | 使用其他企业 account_id 构造免登 URL | URL 前缀不匹配 |
| JWT 实例越权 | 使用其他企业 JWT_INSTANCE_ID | URL 前缀不匹配 |

---

## 十二、登录状态流转图

> 🏷️ **业务域**：`login` | **子域**：`state-flow / next-type / flow-diagram` | **适用场景**：登录流程理解、测试用例设计

```
用户输入手机号
    │
    ▼
发送验证码 → 获取 verificationSessionId + cookie
    │
    ▼
验证验证码 → 获取 state_token
    │
    ▼
调用登录接口
    │
    ├─ next.type = LOGIN_SUCCESS ──────────────────→ 登录完成
    │
    ├─ next.type = ACCOUNT_OPTIONS ───────────────→ 选择企业（choose_account）
    │                                                      │
    │                                                      ▼
    │                                               next.type = LOGIN_SUCCESS
    │
    ├─ next.type = ACCOUNT_RESET_PASSWORD ────────→ 重置密码（reset_password_admin_v1）
    │                                                      │
    │                                                      ▼
    │                                               重新登录
    │
    └─ handshakeIncomplete = true ────────────────→ 完成握手（accept_handshakes）
                                                           │
                                                           ▼
                                                    选择企业 → 登录完成
```

---

## 十三、登录术语速查表

> 🏷️ **业务域**：`login` | **子域**：`quick-reference` | **适用场景**：术语速查、RAG 召回增强

| 术语 | 英文 / 代码 | 一句话解释 |
|------|------------|----------|
| 验证会话ID | `verificationSessionId` | 发送验证码后返回的会话标识，验证时需携带 |
| 登录下一步类型 | `next.type` | 登录接口返回的流程指示字段 |
| 账号选项 | `accountOptions` | 多企业账号时返回的可选企业列表 |
| 握手ID | `handshakeId` | 企业邀请的唯一标识，从邀请链接中解析 |
| 握手未完成 | `handshakeIncomplete` | 账号已创建但用户未接受邀请的状态标识 |
| 凭证 | `credential` | 加密后的用户名/邮箱+密码组合 |
| 企业密码 | `enterprise_password` | 系统为用户生成的随机密码，首次登录需重置 |
| 密码重置令牌 | `reset_token` | 邮件重置密码链接中的一次性令牌 |
| 通知类型 | `notificationType` | 管理员发送通知的类型（Invitation/PasswordResetUrl）|
| 握手 | `handshake` | 用户接受企业邀请并激活账号的过程 |
| JWT 免登 | `JWT free login` | 企业私钥签名 JWT 实现无密码登录 |
| JWT 签名器 | `Signer` | 使用企业私钥初始化的 JWT 生成工具 |
| JWT 实例ID | `JWT_INSTANCE_ID` | 企业在 目标系统 中配置的 JWT 实例标识 |
| IDP 认证源 | `idp_instance` | 企业配置的第三方身份认证系统实例 |
| 企业域名 | `domain` | 企业在 目标系统 中的唯一域名标识 |
| 登录成功 | `LOGIN_SUCCESS` | next.type 值，表示登录流程完成 |
| 需选择企业 | `ACCOUNT_OPTIONS` | next.type 值，表示需要选择企业 |
| 需重置密码 | `ACCOUNT_RESET_PASSWORD` | next.type 值，表示首次登录需重置密码 |
| 邀请激活 | `Invitation` | notificationType 值，发送激活邀请邮件/短信 |
| 密码重置链接 | `PasswordResetUrl` | notificationType 值，发送密码重置邮件 |
| state_token | `state_token` | 登录流程中短信验证码验证后的临时令牌；通用定义见 [glossary_token_auth.md](glossary_token_auth.md) |

---

## 十四、反向索引：场景 → 术语映射

> 🏷️ **业务域**：`login` | **子域**：`reverse-index` | **适用场景**：RAG 召回增强、场景驱动术语查询
>
> **使用方式**：当你知道登录相关测试场景但不确定涉及哪些术语时，从场景出发查找对应术语。

| 测试场景 | 涉及术语 | 关键字段/接口 |
|---------|---------|-------------|
| 手机号验证码登录（单企业） | verificationSessionId、state_token、next.type | `LOGIN_SUCCESS`、`/v1/authn/sms` |
| 手机号验证码登录（多企业选择） | accountOptions、state_token、choose_account | `ACCOUNT_OPTIONS`、`/v1/authn/account` |
| 新用户首次登录需重置密码 | reset_token、credential、next.type | `ACCOUNT_RESET_PASSWORD`、`/v1/authn/password/reset` |
| 新用户通过短信邀请激活账号 | 握手、handshakeId、handshakeIncomplete | `accept_handshakes`、`/v1/authn/handshakes` |
| 新用户通过邮件邀请激活账号 | 握手（邮箱）、handshakeId | `take_handshake_with_mail`、`/v1/authn/handshakes/{id}/mail` |
| 企业密码登录（首次） | credential、企业密码、next.type | `ACCOUNT_RESET_PASSWORD`、`generate_enterprise_password` |
| 企业密码登录（重置后） | credential、企业密码 | `LOGIN_SUCCESS`、`/v1/authn/enterprise_pwd` |
| JWT 免登（企业 SSO） | JWT 免登、Signer、JWT_INSTANCE_ID | `login_base_url`、`id_token`、`/v1/sso/jwtp/` |
| LDAP/SAML 第三方认证登录 | IDP 认证源、credential、企业域名 | `idp_instance`、`login_by_idp`、`/v1/authn/idp` |
| 通过邮件链接重置密码 | reset_token、notificationType、credential | `PasswordResetUrl`、`notify_user_v2`、`url_reset_for_password` |
| 发送激活邀请邮件/短信 | notificationType、握手 | `Invitation`、`notify_user_v2` |
| 根据企业域名获取登录方式 | 企业域名、IDP、SSO | `get_sso_uri_by_domain_name`、`domain` |
| 越权：使用其他企业 Token 操作 | 租户越权、角色越权 | `403`、`corp_id`、`account_id` |
| 越权：JWT 租户/实例越权 | JWT 租户越权、JWT 实例越权 | `account_id`、`JWT_INSTANCE_ID` |
| 登录后获取当前用户信息 | credential、next.type、accountOptions | `get_self_v3`、`/api/v1/accounts/users/self` |
| 账号有未完成握手时的登录流程 | handshakeIncomplete、握手 | `handshakeIncomplete=true`、`accept_handshakes` |

---

*最后更新时间：2026-03-30*
