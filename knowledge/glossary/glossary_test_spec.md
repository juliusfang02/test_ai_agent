---
title: "目标系统 测试规范与场景分类术语"
version: "2.0.0"
last_updated: "2026-03-30"
domain: "目标系统"
doc_type: "glossary"
parent: "project_glossary.md"
tags:
  - targetsys
  - 测试规范
  - 测试数据
  - 测试场景
  - UI交互
  - 需求描述
  - Playwright
  - E2E
keywords:
  - 测试手机号
  - 测试账号
  - 虚拟号
  - Playwright
  - E2E
  - 端到端
  - 正向
  - 越权
  - 跨企业越权
  - 角色越权
  - 数据范围越权
  - Token失效
  - Token伪造
  - 未授权访问
  - 403
  - 401
  - 边界
  - 异常
  - 需求
  - PRD
  - 场景描述
  - 置灰
  - 倒计时
  - 区号
scope:
  - 测试用例生成
  - 需求分析
  - 越权场景识别
  - 越权场景汇总
  - 安全测试
rag_hints:
  chunk_strategy: "按章节（##）切割，每章节作为独立 chunk"
  primary_key_fields: [title, tags, keywords]
  disambiguation:
    - term: "倒计时"
      note: "本文中倒计时指 UI 交互中获取验证码后的 59 秒等待时间；Token 体系中同名术语含义相同，见 glossary_token_auth.md"
    - term: "激活"
      note: "本文中激活指未激活账号完成首次登录的通用概念；登录体系中的激活流程见 glossary_login.md；智能助手体系中的激活见 glossary_assistant_app.md"
---

# 目标系统 测试规范与场景分类术语

> **所属词典**：[目标系统 业务术语词典](project_glossary.md)
> **本文覆盖**：测试数据规范（一）、UI 交互术语（二）、测试场景分类（三）、需求描述模式（四）、**越权场景汇总（五）**、测试术语速查表（六）、反向索引（七）

---

## 一、测试数据规范

> 🏷️ **业务域**：`test-spec` | **子域**：`test-account / test-data / app-identifier` | **适用场景**：测试用例生成、测试数据准备

### 1.1 测试账号类型

| 账号类型 | 说明 | 获取方式 |
|---------|------|---------|
| `phone` 账号 | 绑定手机号的账号（含个人账户） | `get_account(account_type="phone")` |
| `new` 账号 | 新创建的测试账号（无历史数据） | `get_account(account_type="new")` |
| `email` 账号 | 绑定邮箱的账号 | `get_account(account_type="email")` |
| `sso` 账号 | SSO登录账号 | `get_account(account_type="sso")` |
| `pwd` 账号 | 密码登录账号 | `get_account(account_type="pwd")` |
| 超管账号 | 企业超级管理员账号 | `get_account(app_type=1, role=1)` |
| 普通成员账号 | 企业普通成员账号 | `get_account(app_type=1, role=0)` |

### 1.2 账号参数说明

| 参数 | 说明 | 常用值 |
|------|------|-------|
| `role` | 账号角色 | 0=普通成员，1=超级管理员 |
| `tenant_type` | 租户类型 | 1=企业账号，2=个人账号 |
| `account_option` | 账号选项 | 0=仅个人租户，1=仅企业租户，2=个人+企业租户 |
| `app_type` | 应用类型（位掩码） | 0=未开通，1=会议，2=文档，3=会议+文档，4=搜狗输入法，5=会议+搜狗，7=会议+文档+搜狗，8=CodeDesign；详见 [glossary_enterprise.md](glossary_enterprise.md) |

### 1.3 测试应用标识

| 应用标识 | 说明 |
|---------|------|
| `collab_app` | 协作平台 |
| `doc-c` | 在线文档 C 端 |
| `assistant_app-biz` | 智能助手企业版 |
| `sogouinput` | 搜狗输入法 |
| `mock-lexiang` | 乐享（测试用） |
| `mock-ioa` | IOA（测试用） |

---

## 二、UI 交互术语

> 🏷️ **业务域**：`test-spec` | **子域**：`ui-interaction / e2e / playwright` | **适用场景**：端到端测试用例生成、UI 交互验证

### 2.1 界面状态术语

| 术语 | 含义 | 测试场景 |
|------|------|---------|
| **置灰** | 按钮/控件不可点击的视觉状态 | 未填写必填项时按钮置灰 |
| **倒计时** | 获取验证码后的等待时间（通常 59 秒） | 点击获取验证码后显示倒计时 |

> ⚠️ **消歧**：「倒计时」在 Token 体系文件中同样出现，含义相同，见 [glossary_token_auth.md](glossary_token_auth.md)。
| **hover** | 鼠标悬停在元素上的交互状态 | 长文本 hover 显示完整内容 |
| **省略号** | 文本超长时的截断显示 | 昵称较长时显示省略号 |
| **默认勾选** | 列表项默认被选中的状态 | 企业列表默认勾选第一项 |

### 2.2 界面元素标注规范

在测试用例中，界面元素必须用【】标注：

```
✅ 正确：点击【获取验证码】按钮
✅ 正确：【确定】按钮置灰不可点击
✅ 正确：【重新发送59s】（置灰）
❌ 错误：点击获取验证码按钮
```

### 2.3 区号（Country Code）

```
定义：手机号前的国家/地区代码
常见区号：
  - +86（中国大陆）
  - +852（香港）
  - +886（台湾）
  - +1（美国/加拿大）
测试场景：
  - 默认区号（+86）
  - 切换区号（+86 → +852）
  - 不同区号下的手机号格式校验
```

---

## 三、测试场景分类

> 🏷️ **业务域**：`test-spec` | **子域**：`scenario-classification / person / enterprise / bind / permission` | **适用场景**：测试场景识别、越权场景识别、测试用例生成

### 3.1 个人账户相关测试场景（10 大类）

| 分类 | 典型场景 |
|------|---------|
| **1. 个人账户创建与提炼** | 手动/自动提炼、手机号/微信创建个人账户 |
| **2. 个人账户绑定** | 手机号绑定、微信绑定、冲突检测 |
| **3. 个人账户换绑** | 手机号换绑、微信换绑、冲突处理 |
| **4. 个人账户解绑** | 手机号解绑、微信解绑、强制解绑 |
| **5. 个人账户自动删除** | 注销触发删除、换绑导致删除 |
| **6. 未激活用户处理** | 未激活用户提炼规则、激活后挂靠 |
| **7. 应用认证授权（智能助手/文档/会议）** | 文档授权、会议授权、账号冲突处理 |
| **8. 个人账户查询** | 手机号查询、微信查询、批量查询 |
| **9. 个人账户移动** | 账号移动、强制绑定 |
| **10. 邮箱用户绑定** | 邮箱绑定手机/微信 |

### 3.2 企业注册相关测试场景

| 场景类型 | 说明 |
|---------|------|
| **B端账号已挂靠个人账户** | 通过 u-token 创建企业（最常见场景） |
| **C端个人账号注册企业** | 通过 p-token 创建新企业 |
| **企业注册码注册** | 使用注册码创建企业并开通应用 |
| **分步更新注册码信息** | 分两次分别传 enterprise_name 和 creator_name |
| **企业数量限制** | 创建企业数 < 5，加入企业数 < 10 |

### 3.3 账号绑定相关测试场景

| 场景类型 | 说明 |
|---------|------|
| **绑定场景** | 创建新虚拟用户，C端是个人账号，绑定手机号 |
| **解绑场景** | 解绑手机号，验证解绑后状态 |
| **换绑冲突** | 新手机号已被其他账号绑定时的处理 |
| **企业账号绑定到个人账户** | 通过手机号将企业账号挂靠到个人账户 |

### 3.4 权限相关测试场景

| 场景类型 | 说明 |
|---------|------|
| **越权访问** | 使用其他企业的 Token 操作本企业数据 |
| **认证失败** | 使用无效或过期的 Token |
| **权限不足** | 普通用户执行管理员操作 |
| **数据范围越权** | 访问超出数据范围的数据 |

---

## 四、需求描述模式

> 🏷️ **业务域**：`test-spec` | **子域**：`prd-pattern / trigger-condition / boundary` | **适用场景**：需求分析、PRD 解读、测试场景识别

### 4.1 需求文档中的触发条件描述

| 需求描述 | 对应测试场景 |
|---------|------------|
| "无权限点" | 用户无应用权限，直接进注册流程 |
| "已开通应用" | 用户已有应用权限，直接进注册流程 |
| "白名单应用" | 应用在白名单中，跳过权限检查 |
| "多个企业有权限" | 用户在多个企业有权限，进入企业选择界面 |
| "账号已挂靠个人账户" | B端账号已关联个人账户，可直接操作 |
| "账号未挂靠个人账户" | B端账号未关联个人账户，需先完成挂靠 |
| "未激活账号" | 账号已创建但未完成首次登录 |

### 4.2 需求文档中的边界条件描述

| 需求描述 | 对应测试场景 |
|---------|------------|
| "创建企业数 < 5" | 企业数量上限测试 |
| "加入企业数 < 10" | 加入企业数量上限测试 |
| "验证码有效期 5 分钟" | 验证码过期测试 |
| "倒计时 59 秒" | 倒计时结束后重新获取验证码 |
| "手机号格式校验" | 各种格式的手机号输入测试 |
| "企业名称长度限制" | 超长企业名称测试 |

---

## 五、越权场景汇总

> 🏷️ **业务域**：`test-spec` | **子域**：`permission / unauthorized / security` | **适用场景**：越权测试用例生成、安全测试、接口鉴权验证

### 5.1 越权类型分类

| 越权类型 | 定义 | 典型场景 | 预期结果 |
|---------|------|---------|---------|
| **跨企业越权** | 使用 A 企业的 Token 操作 B 企业的数据 | 用 corp_id_A 的 u-token 查询 corp_id_B 的通讯录 | HTTP 403 / 业务错误码 |
| **角色越权** | 普通成员执行仅管理员可操作的接口 | 普通成员调用创建角色、分配 License 等接口 | HTTP 403 / 权限不足错误 |
| **数据范围越权** | 访问超出自身数据范围的数据 | 子管理员查询不在其管理范围内的部门成员 | HTTP 403 / 数据范围限制 |
| **Token 失效越权** | 使用过期或无效的 Token 发起请求 | 使用已过期的 u-token / t-token 调用接口 | HTTP 401 / Token 无效 |
| **Token 伪造越权** | 使用伪造或篡改的 Token 发起请求 | 手动修改 Token 字段后调用接口 | HTTP 401 / 签名校验失败 |
| **接口未授权访问** | 未携带任何鉴权信息直接调用接口 | 不带 Cookie/Token 调用 CGI Admin 接口 | HTTP 401 / 未登录 |
| **t-token 越权** | 使用 t-token 调用仅 u-token 可访问的接口 | 用 t-token 调用需要用户身份的接口 | HTTP 403 / 鉴权类型不匹配 |

---

### 5.2 各接口类型的越权测试方法

| 接口类型 | 鉴权方式 | 越权测试方法 | 关键参数 |
|---------|---------|------------|---------|
| **OpenAPI** | u-token / t-token | 替换为其他企业的 u-token | `corp_id`、`u-token` |
| **OpenAPI** | u-token / t-token | 使用普通成员 token 调用管理员接口 | `role=0` 的账号 token |
| **CGI Admin** | Cookie | 替换为其他企业的 Cookie | `Cookie` 中的 `corp_id` |
| **CGI Admin** | Cookie | 使用普通成员 Cookie 调用超管接口 | `role=0` 的账号 Cookie |
| **Internal OpenAPI** | internal_openapi_header | 替换 `corp_id` 为其他企业 ID | `corp_id` 字段 |
| **WeMeet API** | internal_openapi_header | 替换 `account_id` 为其他企业账号 | `account_id` 字段 |
| **OAuth2** | client_id + client_secret | 使用错误的 client_secret | `client_secret` 字段 |

---

### 5.3 越权场景与预期错误码

| 场景描述 | 接口路径示例 | 预期 HTTP 状态码 | 预期业务错误码 |
|---------|------------|----------------|-------------|
| 跨企业查询通讯录用户 | `GET /openapi/v2/contacts/users` | 403 | `RetCode != 0` |
| 普通成员创建角色 | `POST /openapi/v2/permissions/roles` | 403 | 权限不足 |
| 普通成员分配 License | `POST /openapi/v2/licenses/dispatch` | 403 | 权限不足 |
| 无效 Token 调用接口 | 任意 OpenAPI 接口 | 401 | Token 无效 |
| 不带 Cookie 访问 CGI Admin | `POST /admin/v2/account/dismiss` | 401 | 未登录 |
| 跨企业操作通讯录部门 | `POST /openapi/v2/contacts/departments` | 403 | 无权限 |
| 跨企业分配用户角色 | `POST /openapi/v2/permissions/users/role` | 403 | 无权限 |
| 跨企业查询个人账户 | `POST /collab_app/v1/person:batchGetByCondition` | 403 | 无权限 |
| 跨企业解散企业 | `DELETE /admin/v2/account/dismiss` | 403 | 无权限 |
| 跨企业开通应用 | `POST /internal/openapi/v1/accounts/applications/open_by_channel` | 403 | 无权限 |

---

### 5.4 越权测试用例编写规范

**用例命名规范**：

```
test_<接口功能>_with_<越权类型>
示例：
  test_query_contacts_users_with_cross_corp_token
  test_create_role_with_normal_member_token
  test_dismiss_enterprise_without_cookie
```

**用例结构模板**：

```python
def test_query_contacts_users_with_cross_corp_token(self):
    """
    越权场景：使用 A 企业 token 查询 B 企业通讯录用户
    预期：返回 403 或业务错误码（RetCode != 0）
    """
    # 1. 准备 A 企业账号（越权方）
    account_a = self.get_account(app_type=1, role=1)  # A 企业超管

    # 2. 准备 B 企业账号（被越权方）
    account_b = self.get_account(app_type=1, role=1)  # B 企业超管

    # 3. 使用 A 企业 token 查询 B 企业数据
    result = self.query_contacts_users(
        corp_id=account_b["corp_id"],   # B 企业 corp_id
        token=account_a["u_token"]      # A 企业 token（越权）
    )

    # 4. 断言：应返回错误
    self.assertNotEqual(result["RetCode"], 0, "越权访问应被拒绝")
```

---

### 5.5 越权场景与个人账户操作的交叉测试

| 个人账户操作 | 越权场景 | 测试要点 |
|---------|---------|---------|
| 绑定手机号 | 使用其他账号的 token 绑定手机号 | 只能绑定自己账号的手机号 |
| 解绑手机号 | 使用其他账号的 token 解绑手机号 | 只能解绑自己账号的手机号 |
| 查询个人账户 | 使用 A 企业 token 查询 B 企业个人账户 | 个人账户查询需在同一企业范围内 |
| 强制解绑 | 普通成员调用强制解绑接口 | 强制解绑需要管理员权限 |
| 批量查询个人账户 | 跨企业批量查询 | 批量查询结果不应包含其他企业数据 |

---

## 六、测试术语速查表

> 🏷️ **业务域**：`test-spec` | **子域**：`quick-reference` | **适用场景**：术语速查、RAG 召回增强

| 术语 | 英文 / 代码 | 一句话解释 |
|------|------------|----------|
| 置灰 | `disabled` | 控件不可点击状态 |
| 倒计时 | `countdown` | 验证码等待时间（59秒）；通用定义见 [glossary_token_auth.md](glossary_token_auth.md) |
| 区号 | `country code` | 手机号国家/地区代码 |
| 越权访问 | `unauthorized access` | 使用其他企业 Token 操作本企业数据 |
| 边界测试 | `boundary test` | 测试数量上限、长度限制等边界条件 |
| 正向场景 | `positive scenario` | 正常流程下的测试场景 |
| 异常场景 | `negative scenario` | 异常输入或错误操作的测试场景 |

---

## 七、反向索引：场景 → 术语映射

> 🏷️ **业务域**：`test-spec` | **子域**：`reverse-index` | **适用场景**：RAG 召回增强、场景驱动术语查询
>
> **使用方式**：当你知道要编写哪类测试用例但不确定涉及哪些测试术语/规范时，从场景出发查找对应术语。

| 测试场景 | 涉及术语 | 关键字段/方法 |
|---------|---------|-------------|
| 准备手机号绑定账号的测试数据 | phone 账号、测试账号类型 | `get_account(account_type="phone")` |
| 准备全新无历史数据的测试账号 | new 账号、测试账号类型 | `get_account(account_type="new")` |
| 准备企业超管账号 | 超管账号、app_type、role | `get_account(app_type=1, role=1)` |
| 准备同时开通会议和文档的账号 | app_type、测试应用标识 | `app_type=3`（会议+文档） |
| 编写 UI 端到端测试（E2E） | Playwright、E2E、置灰、倒计时 | `PlaywrightBase`、`disabled`、`countdown` |
| 验证按钮在未填写时不可点击 | 置灰 | `disabled`（按钮置灰状态） |
| 验证获取验证码后的等待逻辑 | 倒计时 | `countdown`（59秒）、`【重新发送59s】` |
| 验证手机号格式校验 | 区号、手机号格式 | `country_code`、`+86`、`+852` |
| 编写个人账户提炼相关用例 | 个人账户创建与提炼（分类1） | `merge`、`extract`、`person_id` |
| 编写账号绑定/解绑/换绑用例 | 个人账户绑定/换绑/解绑（分类2/3/4） | `bind`、`rebind`、`unbind` |
| 编写未激活用户相关用例 | 未激活用户处理（分类6） | `handshakeIncomplete`、`Initialized` |
| 编写智能助手/文档/会议授权相关用例 | 应用认证授权（分类7） | `auth_code`、`state_token`、`session_code` |
| 编写跨企业越权测试用例 | 跨企业越权、u-token、corp_id | `corp_id`、`u-token`、HTTP 403 |
| 编写角色越权测试用例 | 角色越权、普通成员、管理员接口 | `role=0`、`role=1`、权限不足 |
| 编写 Token 失效/伪造越权用例 | Token 失效越权、Token 伪造越权 | `u-token`、`t-token`、HTTP 401 |
| 编写未鉴权访问 CGI 接口用例 | 接口未授权访问、Cookie | `Cookie`、HTTP 401、未登录 |
| 编写个人账户操作越权用例 | 越权与个人账户操作交叉测试 | `bindMobile`、`unbindMobile`、`person_id` |
| 解读 PRD 中"无权限点"描述 | 需求描述模式 | 用户无应用权限 → 进注册流程 |
| 解读 PRD 中"账号已挂靠个人账户"描述 | 需求描述模式 | B端账号已关联个人账户 → 可直接操作 |
| 测试企业数量上限边界 | 边界条件 | 创建企业数 < 5，加入企业数 < 10 |
| 测试验证码过期场景 | 边界条件 | 验证码有效期 5 分钟 |
| 界面元素标注规范（用例描述） | 界面元素标注 | 使用【】标注，如【获取验证码】 |

---

*最后更新时间：2026-03-30（新增：五、越权场景汇总章节）*
