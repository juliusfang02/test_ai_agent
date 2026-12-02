---
title: "目标系统 接口体系术语"
version: "2.0.0"
last_updated: "2026-03-30"
domain: "目标系统"
doc_type: "glossary"
parent: "project_glossary.md"
tags:
  - targetsys
  - 接口体系
  - OpenAPI
  - CGI
  - 内部接口
  - 越权
  - 接口路径
  - 北极星
keywords:
  - OpenAPI
  - CGI
  - 内部接口
  - 越权
  - 接口路径
  - request_domain
  - request_polaris
  - u-token
  - t-token
  - internal_openapi_header
  - 北极星
  - polaris
scope:
  - 需求分析
  - 接口影响范围分析
  - 越权场景识别
  - 术语查询
rag_hints:
  chunk_strategy: "按章节（##）切割，每章节作为独立 chunk"
  primary_key_fields: [title, tags, keywords]
---

# 目标系统 接口体系术语

> **所属词典**：[目标系统 业务术语词典](project_glossary.md)
> **本文覆盖**：接口类型与鉴权方式、核心业务模块与接口文件映射、常见接口路径速查、北极星服务名

---

## 一、接口类型与鉴权方式

> 🏷️ **业务域**：`interface` | **子域**：`openapi / internal-openapi / cgi / collab_app / oauth2` | **适用场景**：接口影响范围分析、越权场景识别、测试用例生成

| 接口类型 | URL 前缀 | 鉴权方式 | 请求方法 |
|---------|---------|---------|---------|
| **OpenAPI** | `/openapi/` | u-token / t-token | `request_domain(domain_type=1)` |
| **Internal OpenAPI** | `/internal/openapi/` | internal_openapi_header | `request_polaris` |
| **Internal Meeting** | `/internal/meeting/` | internal_openapi_header | `request_polaris` |
| **WeMeet API** | `/collab_app/v1/` | internal_openapi_header | `request_polaris` |
| **CGI Admin** | `/admin/` | Cookie | `request_domain(domain_type=2)` |
| **CGI Person** | `/v1/person/` | Cookie / Token | `request_domain` |
| **OAuth2** | `/v1/token` | client_id + client_secret | `request_domain(domain_type=3)` |

---

## 二、核心业务模块与接口文件映射

> 🏷️ **业务域**：`interface` | **子域**：`module-mapping / file-location` | **适用场景**：接口影响范围分析、代码定位

| 模块编号 | 模块名称 | 接口文件位置 |
|---------|---------|------------|
| M01 | 账号管理 | `libs/interfaces/api_function/openapi_function/accounts.py` |
| M02 | 通讯录用户 | `libs/interfaces/api_function/openapi_function/contacts_users.py` |
| M03 | 通讯录部门 | `libs/interfaces/api_function/openapi_function/contacts_departments.py` |
| M04 | 权限管理 | `libs/interfaces/api_function/openapi_function/permissions.py` |
| M05 | License管理 | `libs/interfaces/api_function/openapi_function/licenses.py` |
| M06 | 个人账户管理 | `libs/interfaces/api_function/internal_meeting_function/collab_app.py` |
| M07 | 用户组管理 | `libs/interfaces/api_function/openapi_function/user_group.py` |
| M08 | 认证授权 | `libs/interfaces/cgi_function/cgi_admin/login.py` |
| M09 | 应用管理 | `libs/interfaces/api_function/internal_openapi_function/accounts.py` |
| M10 | 会议集成 | `libs/interfaces/api_function/internal_meeting_function/` |
| M11 | 智能助手集成 | `testcases/openapi_testcase/internal_assistant_app_testcase/` |
| M12 | 文档集成 | `testcases/openapi_testcase/internal_doc_testcase/` |
| M13 | 通讯录隐藏规则 | `libs/interfaces/api_function/internal_openapi_function/contacts_hide_rule.py` |

---

## 三、常见接口路径速查

> 🏷️ **业务域**：`interface` | **子域**：`api-path / quick-reference` | **适用场景**：接口路径速查、测试用例生成、RAG 召回增强

| 功能 | 接口路径 | HTTP方法 |
|------|---------|---------|
| 发送短信验证码 | `/v1/notification/sms_code:get` | POST |
| 校验短信验证码 | `/v1/authn/credentials/sms:verify` | POST |
| 获取Token | `/v1/token` | POST |
| 获取个人账户Token | `/v1/person/token` | POST |
| 创建通讯录用户 | `/openapi/v2/contacts/users` | POST |
| 查询通讯录用户 | `/openapi/v2/contacts/users` | GET |
| 更新通讯录用户 | `/openapi/v2/contacts/users` | PATCH |
| 删除通讯录用户 | `/openapi/v2/contacts/users` | DELETE |
| 搜索用户 | `/openapi/v1/contacts/users/search` | GET |
| 批量查询用户 | `/openapi/v1/contacts/users/batch_query_condition` | POST |
| 创建部门 | `/openapi/v2/contacts/departments` | POST |
| 删除部门 | `/openapi/v2/contacts/departments/{id}` | DELETE |
| 创建角色 | `/openapi/v2/permissions/roles` | POST |
| 绑定用户角色 | `/openapi/v2/permissions/users/role` | POST |
| 分配License | `/openapi/v2/licenses/dispatch` | POST |
| 个人账户绑定手机号 | `/collab_app/v1/person:bindMobile` | POST |
| 个人账户绑定微信 | `/collab_app/v1/person:bindWeChat` | POST |
| 个人账户解绑手机号 | `/collab_app/v1/person:unbindMobile` | POST |
| 个人账户解绑微信 | `/collab_app/v1/person:unbindWeChat` | POST |
| 统一用户手机号 | `/collab_app/v1/user:unifyMobile` | POST |
| 批量查询个人账户 | `/collab_app/v1/person:batchGetByCondition` | POST |
| 创建企业 | `/internal/openapi/v1/accounts` | POST |
| 开通应用 | `/internal/openapi/v1/accounts/applications/open_by_channel` | POST |
| 生成企业注册码 | `/internal/openapi/v1/accounts/applications/registration_code` | POST |
| 用户重新入职 | `/internal/openapi/v2/contacts/users/re_entry_user` | POST |
| 解散团队 | `/admin/v2/account/dismiss` | DELETE |

---

## 四、北极星服务名参考

> 🏷️ **业务域**：`interface` | **子域**：`polaris / service-discovery` | **适用场景**：内部接口调用、服务路由配置

| 接口路径前缀 | 北极星服务名 |
|-------------|-------------|
| `/internal/meeting/` | `"http.toa.openapi-v2.openapi-v2"` |
| `/internal/openapi/v2/` | `"http.toa.openapi-v2.openapi-v2"` |
| `/internal/openapi/v1/accounts/` | `"http.toa.targetsys-gateway.targetsys-gateway"` |
| `/collab_app/v1/` | `"http.toa.openapi-v2.openapi-v2"` |

---

## 五、接口体系术语速查表

> 🏷️ **业务域**：`interface` | **子域**：`quick-reference` | **适用场景**：术语速查、RAG 召回增强

| 术语 | 英文 / 代码 | 一句话解释 |
|------|------------|----------|
| 北极星 | `polaris` | 腾讯内部服务发现与路由系统 |
| 七彩石 | `rainbow` | 腾讯内部配置管理系统 |
| OpenAPI | `/openapi/` | 对外开放的标准接口，使用 u-token/t-token 鉴权 |
| Internal OpenAPI | `/internal/openapi/` | 内部接口，使用 internal_openapi_header 鉴权 |
| CGI Admin | `/admin/` | 管理后台接口，使用 Cookie 鉴权 |
| WeMeet API | `/collab_app/v1/` | 会议相关接口，使用 internal_openapi_header 鉴权 |

---

## 六、反向索引：场景 → 术语映射

> 🏷️ **业务域**：`interface` | **子域**：`reverse-index` | **适用场景**：RAG 召回增强、场景驱动术语查询
>
> **使用方式**：当你知道要测试的功能场景但不确定调用哪类接口、用什么鉴权方式、代码在哪个文件时，从场景出发查找对应术语。

| 测试场景 | 接口类型 | 鉴权方式 | 模块编号 / 文件 |
|---------|---------|---------|--------------|
| 企业管理员管理通讯录用户 | OpenAPI | u-token / t-token | M02 `contacts_users.py` |
| 账号管理（创建/查询/更新/删除） | OpenAPI | u-token / t-token | M01 `accounts.py` |
| 通讯录部门管理 | OpenAPI | u-token / t-token | M03 `contacts_departments.py` |
| 角色与权限管理 | OpenAPI | u-token / t-token | M04 `permissions.py` |
| License 分配与管理 | OpenAPI | u-token / t-token | M05 `licenses.py` |
| 用户组管理 | OpenAPI | u-token / t-token | M07 `user_group.py` |
| 个人账户绑定/解绑/换绑 | WeMeet API | internal_openapi_header | M06 `collab_app.py` |
| 批量查询个人账户信息 | WeMeet API | internal_openapi_header | M06 `collab_app.py` |
| 内部服务调用企业账号接口 | Internal OpenAPI | internal_openapi_header | M09 `internal/.../accounts.py` |
| 应用管理（开通/注册码） | Internal OpenAPI v3 | internal_openapi_header | M09 `internal_openapi_function/accounts.py` |
| 创建企业并开通应用 | Internal OpenAPI v3 | internal_openapi_header | `request_polaris`（targetsys-gateway） |
| 用户重新入职 | Internal OpenAPI v2 | internal_openapi_header | `request_polaris`（openapi-v2） |
| 通讯录隐藏规则 | Internal OpenAPI v2 | internal_openapi_header | M13 `contacts_hide_rule.py` |
| 登录认证（CGI） | CGI Admin | Cookie | M08 `cgi_admin/login.py` |
| 管理后台 CGI 操作（如注销企业） | CGI Admin | Cookie | `request_domain(domain_type=2)` |
| 发送短信验证码 | CGI Person | Cookie / Token | `request_domain` |
| 获取 Token（OAuth2.0） | OAuth2 | client_id + client_secret | `request_domain(domain_type=3)` |
| 智能助手集成测试 | Internal OpenAPI v3 | internal_openapi_header | M11 `internal_assistant_app_testcase/` |
| 文档集成测试 | Internal OpenAPI v3 | internal_openapi_header | M12 `internal_doc_testcase/` |

---

*最后更新时间：2026-03-30*
