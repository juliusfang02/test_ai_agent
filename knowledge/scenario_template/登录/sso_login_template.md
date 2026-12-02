# SSO 用户名和密码登录场景用例模板

> 模板版本：v1.0
> 更新时间：2026-03-23
> 适用场景：SSO 企业账号用户名密码登录

---

## 模板概述

本模板提供 SSO 企业账号用户名密码登录的标准测试用例结构，包含：
- **正常场景**：完整的 SSO 密码登录流程
- **越权场景**：租户越权、角色越权
- **异常场景**：密码错误、账号不存在等

---

## 用例一：SSO 密码登录-正常场景（首次登录需重置密码）

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | SSO 企业账号密码登录-正常场景 |
| **用例编号** | SSO_LOGIN_001 |
| **优先级** | P0（核心场景） |
| **标签** | `sso`, `login`, `password`, `normal` |

### 前置条件

1. 租户已开启 SSO 密码登录功能
2. 超管账号已登录，持有有效 u-token
3. 应用（如 doc）已完成 OAuth2 注册，拥有 `client_id` 和 `client_secret`

### 测试步骤

| 步骤 | 操作 | 接口 | 期望结果 |
|-----|------|------|---------|
| 1 | 获取超管账号，实例化客户端 | - | 账号获取成功 |
| 2 | 获取根部门 ID | `GET /openapi/v1/contacts/departments/roots` | 返回根部门 ID |
| 3 | 创建测试部门 | `POST /openapi/v1/contacts/departments` | 部门创建成功 |
| 4 | 创建测试用户（无手机号/邮箱） | `POST /openapi/v1/contacts/users` | 用户创建成功，返回 union_id |
| 5 | 生成企业账号随机密码 | `POST /user/v1/user/enterprise/password:generate` | 返回随机密码 |
| 6 | 获取加密密钥 | `GET /v1/authn/encrypt_setting` | 返回 pubkey + kid |
| 7 | RSA 加密密码（subject=username） | - | 生成 credential |
| 8 | 企业密码登录（首次） | `POST /v1/authn/enterprise` | 返回 `ACCOUNT_RESET_PASSWORD` |
| 9 | 加密新密码 | - | 生成新 credential |
| 10 | 重置密码 | `POST /v1/authn/enterprise/password:reset` | 重置成功 |
| 11 | 企业密码登录（新密码） | `POST /v1/authn/enterprise` | 返回 `LOGIN_SUCCESS` + session_token |
| 12 | 获取用户信息 | `GET /v3/contacts/users/me` | 返回用户名与创建时一致 |

### 断言

```python
# 断言 1：首次登录需要重置密码
assert rsp["content"]["next"]["type"] == "ACCOUNT_RESET_PASSWORD"

# 断言 2：重置密码后登录成功
assert rsp["content"]["next"]["type"] == "LOGIN_SUCCESS"

# 断言 3：session_token 存在
assert "session_token=" in rsp["headers"]["Set-Cookie"]

# 断言 4：用户信息一致
assert rsp["content"]["data"]["accountUser"]["name"] == new_user_name
```

### 清理数据

- 删除测试用户
- 删除测试部门

---

## 用例二：SSO 密码登录-租户越权

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | SSO 企业账号密码登录-租户越权 |
| **用例编号** | SSO_LOGIN_002 |
| **优先级** | P1（安全场景） |
| **标签** | `sso`, `login`, `overpermission`, `tenant` |

### 前置条件

1. 租户 A（如 doc）已开启 SSO 密码登录
2. 租户 B（如 sogou）为另一个独立租户
3. 测试用户属于租户 A

### 测试步骤

| 步骤 | 操作 | 期望结果 |
|-----|------|---------|
| 1 | 获取租户 A 超管账号 | 成功 |
| 2 | 获取租户 B 超管账号 | 成功 |
| 3 | 在租户 A 下创建测试用户并设置密码 | 成功 |
| 4 | 使用租户 A 用户的 credential，以**租户 B 的 accountId** 调用企业密码登录 | 返回 400 |

### 断言

```python
# 越权登录应返回 400
rsp = other_user.login_by_enterprise_pwd(
    account_id=other_account_id,  # 租户 B 的 ID
    credential=credential,         # 租户 A 用户的 credential
    check_code=400
)
```

---

## 用例三：SSO 密码登录-普通用户可登录（角色验证）

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | SSO 企业账号密码登录-普通用户可登录 |
| **用例编号** | SSO_LOGIN_003 |
| **优先级** | P1 |
| **标签** | `sso`, `login`, `role`, `normal_user` |

### 前置条件

1. 租户已开启 SSO 密码登录
2. 普通用户（role=0）存在于同一租户

### 测试步骤

| 步骤 | 操作 | 期望结果 |
|-----|------|---------|
| 1 | 获取超管账号（role=1）和普通用户账号（role=0） | 成功 |
| 2 | 在租户下创建测试用户并设置密码 | 成功 |
| 3 | 使用**普通用户（role=0）的 accountId** 调用企业密码登录 | 返回 200，登录成功 |

### 断言

```python
# 普通用户也可以 SSO 登录，返回 200
rsp = other_user.login_by_enterprise_pwd(
    account_id=other_account_id,  # 普通用户所在租户 ID
    credential=credential,
    check_code=200
)
```

---

## 代码模板

```python
# -*- coding: utf-8 -*-
# @Time    : 2026-03-23
# @File    : test_sso_login_<场景名>.py
import time
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase
from libs.function.tools import timestamp, generate_random_string


class SSOLogin<场景名>Test(ApiTestCaseBase):
    """
    SSO 企业账号密码登录-<场景描述>
    """

    owner = "<your_name>"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "sso,login"

    # 类变量初始化
    super_acc, super_user = [None] * 2
    account_id = ""
    new_department_id = ""
    new_union_id = ""

    def pre_test(self):
        """前置准备：获取账号、创建测试数据"""
        # ① 获取超管账号
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        self.super_user = ApiClientBase(
            acc=self.super_acc,
            app="doc",
            auth_type=["cgi", "openapi", "u-openapi"]
        )
        self.account_id = self.super_acc[2]

        # ② 获取根部门
        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(
            headers=self.super_user.u_openapi_header)
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        # ③ 创建测试部门
        self.start_step("【u-token】创建测试部门")
        rsp = self.super_user.create_department_openapi_v3(
            department_name=f"sso_test_dept_{timestamp('MS')}",
            parent_id=self.root_department_id
        )
        self.new_department_id = rsp["content"]["data"]["department_id"]

    def run_test(self):
        """测试执行：SSO 密码登录核心流程"""
        # ① 创建测试用户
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

        # ② 生成随机密码
        self.start_step("生成企业账号随机密码")
        rsp = self.super_user.generate_enterprise_password(union_id=self.new_union_id)
        generated_password = rsp["content"]["pwd"]

        # ③ 加密密码（SSO 登录使用 username 作为 subject）
        self.start_step("加密密码（subject=username）")
        credential = self.super_user.encrypt_password_with_sso(
            username=self.new_user_name, pwd=generated_password)

        # ④ 首次登录（期望需要重置密码）
        self.start_step("首次企业密码登录")
        rsp = self.super_user.login_by_enterprise_pwd(
            account_id=self.account_id, credential=credential)
        self.assert_equal(
            "首次登录应返回 ACCOUNT_RESET_PASSWORD",
            rsp["content"]["next"]["type"] == "ACCOUNT_RESET_PASSWORD"
        )
        state_token = rsp["headers"]["Set-Cookie"]

        # ⑤ 重置密码
        new_password = "!Tencent目标系统1"
        self.start_step("加密新密码并重置")
        credential = self.super_user.encrypt_password_with_sso(
            username=self.new_user_name, pwd=new_password)
        self.super_user.reset_password_admin_v1(cookie=state_token, credential=credential)

        # ⑥ 使用新密码登录（期望成功）
        self.start_step("使用新密码登录（期望 LOGIN_SUCCESS）")
        rsp = self.super_user.login_by_enterprise_pwd(
            account_id=self.account_id, credential=credential)
        self.assert_equal(
            "登录应返回 LOGIN_SUCCESS",
            rsp["content"]["next"]["type"] == "LOGIN_SUCCESS"
        )
        set_cookie = rsp["headers"]["Set-Cookie"]

        # ⑦ 验证用户信息
        self.start_step("获取用户信息验证登录成功")
        rsp = self.super_user.get_self_v3(cookie=set_cookie)
        name = rsp["content"]["data"]["accountUser"]["name"]
        self.assert_equal("用户名称一致", name == self.new_user_name)

    def post_test(self):
        """清理测试数据"""
        self.start_step("清理测试数据")
        if self.new_union_id:
            self.start_step(f"【u-token】删除用户 {self.new_union_id}")
            self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
        if self.new_department_id:
            self.start_step("【u-token】删除部门")
            self.super_user.delete_department_openapi_v3(
                department_id=self.new_department_id)


if __name__ == "__main__":
    SSOLogin<场景名>Test().debug_run()
```

---

## 关键注意事项

### 密码加密规则

| 登录方式 | `subject` 字段值 | 加密方法 |
|---------|----------------|---------|
| SSO 企业账号密码登录 | `username`（用户名） | `encrypt_password_with_sso()` |
| 手机号密码登录 | `+86 手机号`（有空格） | `encrypt_password()` |
| 邮箱密码登录 | `邮箱地址` | `encrypt_password_with_email()` |

### 登录响应类型

| 响应类型 | 含义 | 处理方式 |
|---------|------|---------|
| `LOGIN_SUCCESS` | 登录成功 | 提取 `session_token` |
| `ACCOUNT_RESET_PASSWORD` | 需要重置密码 | 提取 `state_token`，调用重置接口 |
| `ACCOUNT_OPTIONS` | 需要选择租户 | 调用 `/v1/authn/account` 选择租户 |

### 测试数据规范

- 用户名使用随机字符串，避免冲突：`f"sso_test_{generate_random_string(5)}"`
- 部门名使用时间戳，避免冲突：`f"sso_test_dept_{timestamp('MS')}"`
- 测试完成后必须清理数据（`post_test` 中删除用户和部门）
