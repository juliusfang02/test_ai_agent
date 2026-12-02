# 企业联系人场景用例模板

**用例生成模板：** main模块最后一行为空行

## 基于 CreateAccountContactsAPI3Test 的企业联系人场景模板

```python
# -*- coding: utf-8 -*-
# @Time    : {current_time}
# @Author  : {user_name}
# @File    : {test_case_name}.py
"""
{interface_description}

接口: {method} {uri}
功能: {function_description}

请求头:
    - Content-Type: application/json
    - Authorization: Bearer token

请求参数:
{request_params}

响应:
{response_format}

错误码:
{error_codes}

测试场景:
{test_scenarios}
"""
from function.tools.tool import gen_random_str
from libs.function.tools import get_random_email, rand_phone_num
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase


class {test_case_name}01Test(ApiTestCaseBase):
    """正常场景 - {test_description}"""

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc_a, super_user_a = [None] * 2
    super_acc_b, super_user_b = [None] * 2
    account_id_a = ""
    account_id_b = ""
    alias_contact_id = ""
    mobile_num = ""
    account_contact_id = ""

    def pre_test(self):
        """前置条件：获取两个不同租户的超管账号"""
        self.start_step("获取账号并实例化")
        self.super_acc_a = self.get_account_new(group_name="doc", role=1)
        auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user_a = ApiClientBase(acc=self.super_acc_a, auth_type=auth_type, app="doc")
        self.account_id_a = self.super_acc_a[2]

        self.start_step("获取账号并实例化")
        self.super_acc_b = self.get_account_new(group_name="permissions", role=1)
        self.super_user_b = ApiClientBase(acc=self.super_acc_b, auth_type=auth_type, app="meeting")
        self.account_id_b = self.super_acc_b[2]

    def run_test(self):
        """测试执行：创建企业联系人并验证"""
        self.start_step("创建企业联系人")
        alias_id = gen_random_str(str_len=10)
        self.alias_contact_id = f"{alias_id}"
        email = get_random_email()
        self.mobile_num = rand_phone_num()
        name = f"test_targetsys_{gen_random_str(str_len=5)}"
        params = {
            "account_contacts": [{
                "alias_contact_id": self.alias_contact_id,
                "name": name,
                "mobile": self.mobile_num,
                "email": email
            }]
        }
        rsp = self.super_user_a.batch_create_account_contact_api(check_code=200, **params)
        self.log_info(f"创建企业联系人{rsp}")
        data = rsp["content"]["data"]
        if "account_contacts" in data and len(data["account_contacts"]) != 0:
            account_contacts = data["account_contacts"]
            for account in account_contacts:
                if "mobile" in account or account["mobile"] == self.mobile_num:
                    self.account_contact_id = account["account_contact_id"]

        self.start_step("查询企业配置的联系人信息")
        rsp = self.super_user_a.get_account_contacts_api(
            account_contact_id=self.account_contact_id, check_code=200)
        self.logger_info(f"查询企业配置的联系人信息接口返回【{rsp}】")
        data = rsp["content"]["data"]
        has_account_contact = False
        if "account_contacts" in data:
            account_contacts = data["account_contacts"]
            for account_info in account_contacts:
                account_contact_id = account_info["account_contact_id"]
                if account_contact_id == f"{self.account_contact_id}":
                    has_account_contact = True
        self.assert_equal(f"企业{self.account_contact_id}获取用户列表，"
                          f"列表中预期不包含电话{self.mobile_num}联系人", has_account_contact is True)

        # TODO, 接口调用
        # 在此处添加具体的接口测试逻辑

    def post_test(self):
        """后置清理：删除创建的企业联系人"""
        if self.account_contact_id != "":
            self.start_step("通讯录删除企业联系人")
            params = {
                "account_contact_ids": [self.account_contact_id]
            }
            rsp = self.super_user_a.delete_account_contact_api(check_code=200, **params)
            self.log_info(f"删除企业联系人{rsp}")


class {test_case_name}02Test(ApiTestCaseBase):
    """越权验证 - header的auth为空"""

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super = [None] * 2
    alias_contact_id = ""
    mobile_num = ""

    def pre_test(self):
        """前置条件：获取超管账号"""
        self.start_step("获取账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        auth_type = ["cgi", "u-openapi"]
        self.super = ApiClientBase(acc=self.super_acc, auth_type=auth_type, app="doc")
        self.account_id = self.super_acc[2]

    def run_test(self):
        """测试执行：使用空的Authorization header（预期返回401）"""
        self.start_step("创建企业联系人")
        headers = {"Authorization": ""}
        alias_id = gen_random_str(str_len=10)
        self.alias_contact_id = f"{alias_id}"
        email = get_random_email()
        self.mobile_num = rand_phone_num()
        name = f"test_targetsys_{gen_random_str(str_len=5)}"
        params = {
            "account_contacts": [{
                "alias_contact_id": self.alias_contact_id,
                "name": name,
                "mobile": self.mobile_num,
                "email": email
            }]
        }
        # TODO, 接口调用
        # 在此处添加具体的接口测试逻辑
        rsp = self.super.batch_create_account_contact_api(headers=headers, check_code=401, **params)
        self.log_info(f"创建企业联系人{rsp}")

    def post_test(self):
        """后置清理"""
        pass


class {test_case_name}03Test(ApiTestCaseBase):
    """租户越权验证 - 使用不同租户的token创建企业联系人"""

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc_a, super_user_a = [None] * 2
    super_acc_b, super_user_b = [None] * 2
    account_id_a = ""
    account_id_b = ""
    alias_contact_id = ""
    mobile_num = ""
    account_contact_id = ""

    def pre_test(self):
        """前置条件：获取两个不同租户的超管账号"""
        self.start_step("获取账号并实例化")
        self.super_acc_a = self.get_account_new(group_name="doc", role=1)
        auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user_a = ApiClientBase(acc=self.super_acc_a, auth_type=auth_type, app="doc")
        self.account_id_a = self.super_acc_a[2]

        self.start_step("获取账号并实例化")
        self.super_acc_b = self.get_account_new(group_name="permissions", role=1)
        self.super_user_b = ApiClientBase(acc=self.super_acc_b, auth_type=auth_type, app="meeting")
        self.account_id_b = self.super_acc_b[2]

    def run_test(self):
        """测试执行：使用租户B的token操作租户A的企业联系人（预期返回401）"""
        self.start_step("创建企业联系人")
        alias_id = gen_random_str(str_len=10)
        self.alias_contact_id = f"{alias_id}"
        email = get_random_email()
        self.mobile_num = rand_phone_num()
        name = f"test_targetsys_{gen_random_str(str_len=5)}"
        params = {
            "account_contacts": [{
                "alias_contact_id": self.alias_contact_id,
                "name": name,
                "mobile": self.mobile_num,
                "email": email
            }]
        }
        # TODO, 接口调用
        # 在此处添加具体的接口测试逻辑
        rsp = self.super_user_a.batch_create_account_contact_api(headers=self.super_user_b.openapi_header,
                                                                 check_code=401, **params)
        self.log_info(f"创建企业联系人{rsp}")

    def post_test(self):
        """后置清理：尝试删除可能创建的联系人"""
        self.start_step("查询企业配置的联系人信息")
        rsp = self.super_user_a.get_account_contacts_api(account_contact_id=f"{self.account_contact_id}",
                                                         check_code=200)
        self.logger_info(f"查询企业配置的联系人信息接口返回【{rsp}】")
        data = rsp["content"]["data"]
        if "account_contacts" in data:
            account_contacts = data["account_contacts"]
            for account_info in account_contacts:
                account_contact_id = account_info["account_contact_id"]
                self.start_step("通讯录删除企业联系人")
                params = {
                    "account_contact_ids": [account_contact_id]
                }
                rsp = self.super_user_a.delete_account_contact_api(check_code=200, **params)
                self.log_info(f"删除企业联系人{rsp}")
        if self.account_contact_id != "":
            self.start_step("通讯录删除企业联系人")
            params = {
                "account_contact_ids": [self.account_contact_id]
            }
            rsp = self.super_user_a.delete_account_contact_api(check_code=200, **params)
            self.log_info(f"删除企业联系人{rsp}")


if __name__ == '__main__':
    {test_case_name}01Test().debug_run()
    {test_case_name}02Test().debug_run()
    {test_case_name}03Test().debug_run()

```

## 模板说明

### 1. 适用场景

该模板适用于企业联系人相关接口的测试，基于 `CreateAccountContactsAPI3Test` 设计，包含三种测试场景：

#### 1.1 Test01 - 正常场景测试
- **目的**：验证接口在正常情况下的功能
- **前置条件**：
  - 获取两个不同租户的超管账号（`group_name="doc"` 和 `group_name="permissions"`）
  - 实例化 `ApiClientBase` 客户端（支持多种认证方式）
- **测试执行**：
  - 创建企业联系人
  - 查询验证联系人是否创建成功
  - 在 `# TODO, 接口调用` 处添加具体接口测试逻辑
- **后置清理**：删除创建的企业联系人

#### 1.2 Test02 - 越权验证测试（空Authorization）
- **目的**：验证使用空的Authorization header无法访问接口
- **前置条件**：获取超管账号
- **测试执行**：使用空的Authorization header调用接口，预期返回401
- **预期结果**：`status_code=401`, 认证失败

#### 1.3 Test03 - 租户越权验证测试
- **目的**：验证不同租户之间的数据隔离
- **前置条件**：
  - 获取两个不同租户的超管账号
  - 租户A：`group_name="doc"`，app为"doc"
  - 租户B：`group_name="permissions"`，app为"meeting"
- **测试执行**：使用租户B的token操作租户A的企业联系人，预期返回401
- **后置清理**：清理可能创建的联系人

### 2. 模板特性

**完整的企业联系人生命周期管理：**
1. **pre_test 阶段**：获取测试账号和初始化客户端
2. **run_test 阶段**：创建联系人、验证创建结果、执行接口测试
3. **post_test 阶段**：清理创建的联系人

**客户端类型说明：**
- **ApiClientBase**：通用客户端，支持多种认证方式（`["cgi", "openapi", "u-openapi"]`）

**认证方式：**
- **OpenAPI认证**：使用 `self.super_user_a.openapi_header`
- **U-OpenAPI认证**：使用 `self.super_user_a.u_openapi_header`
- **空认证测试**：使用 `{"Authorization": ""}` 测试未授权访问

**租户隔离：**
- 使用不同的 `group_name` 和 `app` 来创建不同租户的账号
- 验证跨租户访问控制的有效性

### 3. 使用指南

#### 3.1 替换占位符

- `{current_time}`: 当前时间
- `{user_name}`: 测试用例作者
- `{test_case_name}`: 测试用例类名
- `{test_owner}`: 用例负责人
- `{interface_description}`: 接口说明
- `{method}`: HTTP方法（POST/GET/DELETE）
- `{uri}`: 接口URI
- `{function_description}`: 功能描述
- `{request_params}`: 请求参数说明
- `{response_format}`: 响应格式说明
- `{error_codes}`: 错误码说明
- `{test_scenarios}`: 测试场景描述
- `{test_description}`: 测试场景描述

#### 3.2 添加接口调用示例

**Test01 - 正常场景：**
```python
def run_test(self):
    """测试执行：创建企业联系人并验证"""
    self.start_step("创建企业联系人")
    alias_id = gen_random_str(str_len=10)
    self.alias_contact_id = f"{alias_id}"
    email = get_random_email()
    self.mobile_num = rand_phone_num()
    name = f"test_targetsys_{gen_random_str(str_len=5)}"
    params = {
        "account_contacts": [{
            "alias_contact_id": self.alias_contact_id,
            "name": name,
            "mobile": self.mobile_num,
            "email": email
        }]
    }
    rsp = self.super_user_a.batch_create_account_contact_api(check_code=200, **params)
    self.log_info(f"创建企业联系人{rsp}")
    
    # TODO, 接口调用
    # 示例：更新联系人信息
    self.start_step("更新企业联系人")
    update_params = {
        "account_contact_id": self.account_contact_id,
        "name": f"updated_{name}"
    }
    update_rsp = self.super_user_a.update_account_contact_api(check_code=200, **update_params)
    self.assert_equal("更新联系人成功", update_rsp["status_code"], 200)
```

**Test02 - 越权验证（空Authorization）：**
```python
def run_test(self):
    """测试执行：使用空的Authorization header（预期返回401）"""
    self.start_step("创建企业联系人")
    headers = {"Authorization": ""}
    params = {
        "account_contacts": [{
            "alias_contact_id": self.alias_contact_id,
            "name": f"test_targetsys_{gen_random_str(str_len=5)}",
            "mobile": rand_phone_num(),
            "email": get_random_email()
        }]
    }
    # TODO, 接口调用
    rsp = self.super.batch_create_account_contact_api(headers=headers, check_code=401, **params)
    self.log_info(f"创建企业联系人{rsp}")
    self.assert_equal("验证返回401", rsp["status_code"], 401)
```

**Test03 - 租户越权验证：**
```python
def run_test(self):
    """测试执行：使用租户B的token操作租户A的企业联系人（预期返回401）"""
    self.start_step("创建企业联系人")
    params = {
        "account_contacts": [{
            "alias_contact_id": self.alias_contact_id,
            "name": f"test_targetsys_{gen_random_str(str_len=5)}",
            "mobile": self.mobile_num,
            "email": get_random_email()
        }]
    }
    # TODO, 接口调用
    rsp = self.super_user_a.batch_create_account_contact_api(
        headers=self.super_user_b.openapi_header,
        check_code=401, 
        **params
    )
    self.log_info(f"创建企业联系人{rsp}")
    self.assert_equal("验证跨租户访问返回401", rsp["status_code"], 401)
```

### 4. 注意事项

1. **联系人创建**：使用随机生成的alias_id、email、mobile和name避免冲突
2. **联系人清理**：必须在 `post_test` 中删除创建的联系人，避免数据污染
3. **认证方式**：
   - 正常场景使用 `check_code=200`
   - 越权场景使用 `check_code=401`
4. **租户隔离**：
   - Test01和Test02使用 `group_name="doc"`
   - Test03使用 `group_name="doc"` 和 `group_name="permissions"` 验证租户隔离
5. **数据生成**：
   - 使用 `gen_random_str()` 生成随机字符串
   - 使用 `get_random_email()` 生成随机邮箱
   - 使用 `rand_phone_num()` 生成随机手机号
6. **延迟处理**：如有需要，可在接口调用间添加 `time.sleep()` 避免并发问题
7. **查询验证**：Test01中创建后需要查询验证联系人是否创建成功
8. **错误处理**：Test03的post_test需要检查联系人是否存在再删除

### 5. 权限说明

**所需权限：**
- 企业联系人创建权限
- 企业联系人查询权限
- 企业联系人删除权限

**权限验证规则：**
- 超管（`role=1`）：拥有所有权限
- 未授权访问（空Authorization）：返回401
- 跨租户访问（不同租户的token）：返回401

### 6. 参考示例

该模板基于以下测试用例设计：
- `op_testcase/openapi_op/accounts/create_account_contact_api_op.py`
  - `CreateAccountContactsAPI3Test`：正常场景
  - `CreateAccountContactsAPOP1Test`：越权验证（空Authorization）
  - `CreateAccountContactsAPOP2Test`：租户越权验证
