# SSO 企业账号密码登录规则文档

> 模板版本：v1.0
> 更新时间：2026-03-23
> 适用场景：SSO 企业账号用户名密码登录

---

## 一、SSO 登录前置条件

### 1.1 租户 SSO 登录密码功能开启

SSO 企业账号密码登录的核心前置条件是：**租户必须开启 SSO 登录密码功能**。

| 前置条件 | 说明 |
|---------|------|
| 租户已开启 SSO 密码登录 | 管理员在租户设置中启用企业账号密码登录功能 |
| 用户已设置企业账号密码 | 用户拥有有效的企业账号（username）和密码 |
| 用户账号处于激活状态 | 用户账号未被禁用或删除 |
| 应用已配置 OAuth2 授权 | 应用（如 doc）已在 目标系统 平台完成 OAuth2 应用注册，拥有 `client_id` 和 `client_secret` |

### 1.2 用户账号前置条件

- 用户在租户下存在有效的企业账号（`username`）
- 用户账号已设置密码（首次登录需要重置密码）
- 用户账号所属租户已开启 SSO 密码登录

### 1.3 密码策略说明

- 首次使用管理员生成的随机密码登录时，系统会要求用户**重置密码**（返回 `ACCOUNT_RESET_PASSWORD`）
- 重置后的密码需符合租户密码策略（如：`!Tencent目标系统1` 格式：含大小写字母、数字、特殊字符）
- 重置密码后，使用新密码重新登录才能成功

---

## 二、SSO 登录步骤

SSO 企业账号密码登录流程分为以下几个阶段：

### 阶段一：获取加密密钥并加密密码

**步骤 1：获取加密密钥**

```
GET /v1/authn/encrypt_setting
```

- 返回公钥 `key` 和密钥 ID `kid`
- 用于后续密码加密

**步骤 2：加密密码（RSA + PKCS1_v1_5）**

明文格式：
```json
{
    "subject": "<username>",
    "password": "<password>",
    "nonce": "<随机nonce>"
}
```

加密方式：
1. 将明文 JSON 序列化为字节
2. 使用 RSA 公钥（PKCS1_v1_5）加密
3. Base64 编码后拼接 `kid`：`<base64_cipher>.<kid>`

> ⚠️ **注意**：SSO 企业账号密码登录时，`subject` 字段填写**用户名（username）**，而非手机号。

---

### 阶段二：企业账号密码登录

**步骤 3：调用企业密码登录接口**

```
POST /v1/authn/enterprise
```

请求体：
```json
{
    "credential": "<加密后的credential>",
    "accountId": "<租户ID>"
}
```

响应情况：

| 响应类型 | 说明 | 处理方式 |
|---------|------|---------|
| `LOGIN_SUCCESS` | 登录成功 | 从 `Set-Cookie` 中提取 `session_token` |
| `ACCOUNT_RESET_PASSWORD` | 需要重置密码 | 从 `Set-Cookie` 中提取 `state_token`，调用重置密码接口 |
| `ACCOUNT_OPTIONS` | 需要选择租户 | 调用登录租户接口 |

---

### 阶段三：首次登录重置密码（如需要）

**步骤 4：重置密码（仅首次登录时需要）**

```
POST /v1/authn/enterprise/password:reset
```

请求头：
```
Cookie: state_token=<state_token>
```

请求体：
```json
{
    "credential": "<新密码加密后的credential>"
}
```

重置成功后，使用新密码重新执行步骤 3。

---

### 阶段四：获取 SSO 授权 Code（OAuth2 流程）

**步骤 5：获取 OAuth2 授权 Code**

```
GET /v1/authorize?client_id=<client_id>&response_type=code&redirect_uri=<redirect_uri>&scope=<scope>
```

请求头：
```
Cookie: session_token=<session_token>
```

- 返回 HTTP 302 重定向
- 从 `Location` 响应头中提取 `code` 参数

---

### 阶段五：用 Code 换取 u-token

**步骤 6：用授权 Code 换取用户级 u-token**

```
POST /v1/token
Content-Type: application/x-www-form-urlencoded
```

请求体：
```
client_id=<client_id>&client_secret=<client_secret>&grant_type=authorization_code&code=<code>&redirect_uri=<redirect_uri>
```

响应：
```json
{
    "access_token": "u-xxxxxxxx",
    "token_type": "Bearer",
    "expires_in": 3600
}
```

---

### 完整流程图

```mermaid
sequenceDiagram
    participant Client as 客户端
    participant Account as account.tencent.com
    participant OAuth2 as oauth2.account.tencent.com

    Client->>Account: GET /v1/authn/encrypt_setting（获取加密密钥）
    Account-->>Client: 返回 pubkey + kid

    Note over Client: RSA加密(username + password + nonce)

    Client->>Account: POST /v1/authn/enterprise（企业密码登录）
    Account-->>Client: 返回 ACCOUNT_RESET_PASSWORD（首次登录）

    Client->>Account: POST /v1/authn/enterprise/password:reset（重置密码）
    Account-->>Client: 返回 session_token

    Client->>Account: POST /v1/authn/enterprise（使用新密码登录）
    Account-->>Client: 返回 LOGIN_SUCCESS + session_token

    Client->>OAuth2: GET /v1/authorize（获取授权code）
    OAuth2-->>Client: 302 重定向，返回 code

    Client->>OAuth2: POST /v1/token（code换u-token）
    OAuth2-->>Client: 返回 u-token（Bearer）
```

---

## 三、如何验证 SSO 登录成功

### 3.1 登录接口验证

**验证点 1：企业密码登录接口返回 `LOGIN_SUCCESS`**

```python
rsp = self.super_user.login_by_enterprise_pwd(
    account_id=self.account_id, credential=credential)
option_type = rsp["content"]["next"]["type"]
assert option_type == "LOGIN_SUCCESS", f"期望 LOGIN_SUCCESS，实际 {option_type}"
```

**验证点 2：响应头中包含有效的 `session_token`**

```python
set_cookie = rsp["headers"]["Set-Cookie"]
assert "session_token=" in set_cookie, "未获取到 session_token"
```

### 3.2 u-token 验证

**验证点 3：获取 OAuth2 授权 Code 返回 302**

```python
rsp = self.get_v1_authorize_code(cookie=session_token, check_code=302)
location = rsp.headers["Location"]
assert "code=" in location, "未获取到授权 code"
```

**验证点 4：用 Code 换取 u-token 成功**

```python
u_token = self.get_u_access_token(client_id=client_id, client_secret=client_secret, code=code)
assert u_token.startswith("u-"), f"u-token 格式错误：{u_token}"
```

### 3.3 业务接口验证（使用 u-token 调用业务接口）

**验证点 5：使用 u-token 调用业务接口，验证用户身份正确**

```python
rsp = self.super_user.get_self_v3(cookie=set_cookie)
name = rsp["content"]["data"]["accountUser"]["name"]
assert name == self.new_user_name, f"用户名不一致，期望 {self.new_user_name}，实际 {name}"
```

### 3.4 验证清单

| 验证项 | 验证方式 | 期望结果 |
|-------|---------|---------|
| 企业密码登录 | 检查 `next.type` 字段 | `LOGIN_SUCCESS` |
| session_token 获取 | 检查 `Set-Cookie` 响应头 | 包含 `session_token=xxx` |
| OAuth2 授权 Code | 检查 302 重定向 Location | 包含 `code=xxx` |
| u-token 格式 | 检查 token 前缀 | 以 `u-` 开头 |
| 用户信息一致性 | 调用 `/v3/contacts/users/me` | 返回用户名与创建时一致 |

---

## 四、推荐模板：SSO 用户名和密码登录场景用例模板

> 文件：`sso_login_template.md`

---

### 模板说明

本模板适用于 **SSO 企业账号用户名密码登录** 场景的测试用例编写，覆盖正常场景、越权场景和异常场景。

---

### 用例模板

#### 用例 1：SSO 企业账号密码登录-正常场景

| 字段 | 内容 |
|-----|------|
| **用例名称** | SSO 企业账号密码登录-正常场景 |
| **用例编号** | LoginBySSOOP01Test |
| **优先级** | Normal |
| **标签** | sso, login, password |
| **前置条件** | 1. 租户已开启 SSO 密码登录功能<br>2. 超管账号已登录，持有有效 u-token<br>3. 测试用户已创建并分配到部门 |

**测试步骤：**

```
pre_test（前置准备）：
  Step 1: 获取超管账号，实例化 ApiClientBase（app=doc, auth_type=[cgi, openapi, u-openapi]）
  Step 2: 【u-token】获取根部门 ID
  Step 3: 【u-token】创建测试部门

run_test（测试执行）：
  Step 4: 【u-token】创建测试用户（username 随机生成，无手机号/邮箱）
  Step 5: 为用户生成企业账号随机密码（POST /user/v1/user/enterprise/password:generate）
  Step 6: 加密密码（RSA + PKCS1_v1_5，subject=username）
  Step 7: 使用企业密码登录（POST /v1/authn/enterprise）
         → 期望返回 ACCOUNT_RESET_PASSWORD（首次登录需重置密码）
  Step 8: 加密新密码（新密码如 !Tencent目标系统1）
  Step 9: 重置用户密码（POST /v1/authn/enterprise/password:reset）
  Step 10: 使用新密码再次企业密码登录
          → 期望返回 LOGIN_SUCCESS
  Step 11: 获取用户信息（GET /v3/contacts/users/me）
          → 验证返回用户名与创建时一致

post_test（清理数据）：
  Step 12: 【u-token】删除测试用户
  Step 13: 【u-token】删除测试部门
```

**断言：**
- `next.type == "ACCOUNT_RESET_PASSWORD"`（首次登录）
- `next.type == "LOGIN_SUCCESS"`（重置密码后登录）
- `accountUser.name == new_user_name`（用户信息一致）

---

#### 用例 2：SSO 企业账号密码登录-租户越权

| 字段 | 内容 |
|-----|------|
| **用例名称** | SSO 企业账号密码登录-租户越权 |
| **用例编号** | LoginBySSOOP02Test |
| **优先级** | Normal |
| **标签** | sso, login, overpermission |
| **前置条件** | 1. 租户 A 已开启 SSO 密码登录<br>2. 租户 B 为另一个独立租户<br>3. 测试用户属于租户 A |

**测试步骤：**

```
pre_test（前置准备）：
  Step 1: 获取租户 A 超管账号（group=doc, role=1）
  Step 2: 获取租户 B 超管账号（group=sogou, role=1）
  Step 3: 【u-token】在租户 A 下创建测试部门和测试用户

run_test（测试执行）：
  Step 4: 为租户 A 用户生成并设置密码
  Step 5: 使用租户 A 用户的 credential，以租户 B 的 accountId 调用企业密码登录
         → 期望返回 400 错误（越权失败）

post_test（清理数据）：
  Step 6: 删除租户 A 下的测试用户和部门
```

**断言：**
- 接口返回状态码 `400`（越权被拒绝）

---

#### 用例 3：SSO 企业账号密码登录-角色越权（普通用户可登录）

| 字段 | 内容 |
|-----|------|
| **用例名称** | SSO 企业账号密码登录-角色越权（普通用户） |
| **用例编号** | LoginBySSOOP03Test |
| **优先级** | Normal |
| **标签** | sso, login, overpermission |
| **前置条件** | 1. 租户已开启 SSO 密码登录<br>2. 普通用户（role=0）已存在于同一租户 |

**测试步骤：**

```
pre_test（前置准备）：
  Step 1: 获取超管账号（role=1）
  Step 2: 获取普通用户账号（role=0）
  Step 3: 【u-token】创建测试部门和测试用户

run_test（测试执行）：
  Step 4: 为测试用户生成并设置密码
  Step 5: 使用普通用户（role=0）的 accountId 调用企业密码登录
         → 期望返回 200，普通用户也可以 SSO 登录

post_test（清理数据）：
  Step 6: 删除测试用户和部门
```

**断言：**
- 接口返回状态码 `200`（普通用户允许 SSO 登录）

---

### 代码模板

```python
# -*- coding: utf-8 -*-
# @File    : test_sso_login_template.py
import time
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase
from libs.function.tools import timestamp, generate_random_string
from settings import TEST_ENV


class SSOLoginTemplateTest(ApiTestCaseBase):
    """
    SSO 企业账号密码登录-正常场景模板
    """

    owner = "your_name"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "sso,login"

    super_acc, super_user = [None] * 2
    account_id = ""
    new_department_id = ""
    new_union_id = ""

    def pre_test(self):
        # Step 1: 获取超管账号
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        self.super_user = ApiClientBase(
            acc=self.super_acc, app="doc",
            auth_type=["cgi", "openapi", "u-openapi"]
        )
        self.account_id = self.super_acc[2]

        # Step 2: 获取根部门
        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(
            headers=self.super_user.u_openapi_header)
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        # Step 3: 创建测试部门
        self.start_step("【u-token】创建测试部门")
        rsp = self.super_user.create_department_openapi_v3(
            department_name=f"sso_test_dept_{timestamp('MS')}",
            parent_id=self.root_department_id
        )
        self.new_department_id = rsp["content"]["data"]["department_id"]

    def run_test(self):
        # Step 4: 创建测试用户
        self.new_user_name = f"sso_test_{generate_random_string(5)}"
        self.start_step("【u-token】创建测试用户")
        rsp = self.super_user.create_user_openapi_v3(
            name=self.new_user_name,
            department_ids=[self.new_department_id],
            username=self.new_user_name,
            mobile="",
            email="",
            join_time=time.strftime('%Y-%m-%d', time.localtime()),
            alias_id=generate_random_string(10)
        )
        self.new_union_id = rsp["content"]["data"]["union_id"]

        # Step 5: 生成随机密码
        self.start_step("生成企业账号随机密码")
        rsp = self.super_user.generate_enterprise_password(union_id=self.new_union_id)
        generated_password = rsp["content"]["pwd"]

        # Step 6: 加密密码（使用 username 作为 subject）
        self.start_step("加密密码")
        credential = self.super_user.encrypt_password_with_sso(
            username=self.new_user_name, pwd=generated_password)

        # Step 7: 首次登录（期望需要重置密码）
        self.start_step("首次企业密码登录（期望 ACCOUNT_RESET_PASSWORD）")
        rsp = self.super_user.login_by_enterprise_pwd(
            account_id=self.account_id, credential=credential)
        self.assert_equal(
            "首次登录应返回 ACCOUNT_RESET_PASSWORD",
            rsp["content"]["next"]["type"] == "ACCOUNT_RESET_PASSWORD"
        )
        state_token = rsp["headers"]["Set-Cookie"]

        # Step 8: 重置密码
        new_password = "!Tencent目标系统1"
        self.start_step("加密新密码")
        credential = self.super_user.encrypt_password_with_sso(
            username=self.new_user_name, pwd=new_password)

        self.start_step("重置用户密码")
        self.super_user.reset_password_admin_v1(cookie=state_token, credential=credential)

        # Step 9: 使用新密码登录（期望成功）
        self.start_step("使用新密码企业密码登录（期望 LOGIN_SUCCESS）")
        rsp = self.super_user.login_by_enterprise_pwd(
            account_id=self.account_id, credential=credential)
        self.assert_equal(
            "登录应返回 LOGIN_SUCCESS",
            rsp["content"]["next"]["type"] == "LOGIN_SUCCESS"
        )
        set_cookie = rsp["headers"]["Set-Cookie"]

        # Step 10: 验证用户信息
        self.start_step("获取用户信息验证登录成功")
        rsp = self.super_user.get_self_v3(cookie=set_cookie)
        name = rsp["content"]["data"]["accountUser"]["name"]
        self.assert_equal("用户名称一致", name == self.new_user_name)

    def post_test(self):
        self.start_step("清理测试数据")
        if self.new_union_id:
            self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
        if self.new_department_id:
            self.super_user.delete_department_openapi_v3(
                department_id=self.new_department_id)


if __name__ == "__main__":
    SSOLoginTemplateTest().debug_run()
```

---

## 五、关键接口汇总

| 接口 | 方法 | 说明 |
|-----|------|------|
| `/v1/authn/encrypt_setting` | GET | 获取加密密钥（pubkey + kid） |
| `/user/v1/user/enterprise/password:generate` | POST | 生成企业账号随机密码 |
| `/v1/authn/enterprise` | POST | 企业账号密码登录 |
| `/v1/authn/enterprise/password:reset` | POST | 重置企业账号密码（首次登录） |
| `/v1/authorize` | GET | 获取 OAuth2 授权 Code（302 重定向） |
| `/v1/token` | POST | 用 Code 换取 u-token |
| `/v3/contacts/users/me` | GET | 获取当前登录用户信息（验证登录成功） |
| `/admin/v2/certify/check` | GET | 验证二次认证状态（超管 role=1 需要） |

---

## 六、常见问题与注意事项

### 6.1 密码加密注意事项

- SSO 企业账号密码登录时，`subject` 字段填写**用户名（username）**，不是手机号
- 手机号密码登录时，`subject` 字段填写 `+86 手机号`（有空格）
- 邮箱密码登录时，`subject` 字段填写邮箱地址

### 6.2 首次登录必须重置密码

- 管理员通过 `/user/v1/user/enterprise/password:generate` 生成的随机密码，用户首次登录时必须重置
- 重置密码需要使用 `state_token`（从 `Set-Cookie` 中提取）
- 重置成功后，使用新密码重新登录

### 6.3 超管二次认证

- 超级管理员（role=1）登录后，需要通过 `/admin/v2/certify/check` 验证二次认证
- 普通用户（role=0）无需二次认证

### 6.4 越权场景

- **租户越权**：使用 A 租户用户的 credential，以 B 租户的 `accountId` 登录，期望返回 400
- **角色越权**：普通用户（role=0）也可以使用 SSO 密码登录，不存在角色限制
