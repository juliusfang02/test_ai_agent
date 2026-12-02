# 自建应用场景用例模板

**用例生成模板：** main模块最后一行为空行

## 基于 SaveAppDataScopeV301Test 的自建应用场景模板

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
    - Cookie: session-token

请求参数:
{request_params}

响应:
{response_format}

错误码:
{error_codes}

测试场景:
{test_scenarios}
"""
import time
from libs.function.tools import timestamp, generate_random_string, get_random_email
from libs.interfaces.api_base import ApiTestCaseBase, AppClient, ApiClientBase


class {test_case_name}01Test(ApiTestCaseBase):
    """正常场景 - {test_description}"""

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.BVT
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, service = [None] * 2
    account_id = ""
    admin_user_id = ""
    root_department_id = ""
    app_name = ""
    created_app_id = ""
    new_union_id = ""
    new_user_name = ""

    def pre_test(self):
        """前置条件：获取超管账号并创建测试应用"""
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="tenant_b", role=1)
        cur_auth_type = ["cgi", "u-openapi"]
        self.service = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]
        self.created_app_id = None

        self.start_step("【u-token】获取根部门")
        rsp = self.service.get_root_department_openapi_v3(headers=self.service.u_openapi_header)
        self.log_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        email = get_random_email()
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        params = {
            "name": self.new_user_name,
            "department_ids": [self.root_department_id],
            "username": self.new_user_name,
            "email": email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.service.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        self.start_step("【t-token】获取企业用户详情")
        rsp = self.service.get_user_info_openapi_v3(union_id=self.new_union_id, ignore_status=True)
        self.logger_info(f"获取企业用户详情{rsp}")
        cur_user_name = rsp["content"]["data"]["user"]["name"]
        self.assert_(f"获取企业用户详情, 预期用户名称为{self.new_user_name}", cur_user_name == self.new_user_name)

        self.start_step("创建测试应用")
        self.app_name = f"正常场景{str(timestamp('MS'))[-4:]}"
        params = {"name": self.app_name, "vendor_type": "Internal"}
        rsp = self.service.create_account_app_v3(cookie=self.service.cookie, **params)
        self.log_info(f"创建应用返回: {rsp}")
        self.assert_equal("返回包含app_id字段", "app_id" in rsp["content"], True)
        self.created_app_id = rsp["content"].get("app_id")

    def run_test(self):
        """测试执行"""
        # TODO, 接口调用
        pass

    def post_test(self):
        """后置清理"""
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.service.delete_user_openapi_v3(union_id=self.new_union_id)
            self.log_info(f"删除用户{rsp}")
        self.start_step("清理：删除创建的应用")
        if self.created_app_id != "":
            self.service.delete_account_app_v3(
                app_id=self.created_app_id, 
                cookie=self.service.cookie, 
                vendor_type="Internal"
            )



class {test_case_name}02Test(ApiTestCaseBase):
    """权限校验 - 普通成员操作自建应用（预期返回403）"""

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.BVT
    status = ApiTestCaseBase.EnumStatus.Ready

    def pre_test(self):
        """前置条件：获取超管账号创建应用，获取普通成员账号"""
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="tenant_b", role=1)
        self.super_service = AppClient(acc=self.super_acc, auth_type=["cgi"], app="doc-b")
        self.created_app_id = None

        self.start_step("创建测试应用")
        params = {"name": f"权限校验{str(timestamp('MS'))[-4:]}", "vendor_type": "Internal"}
        rsp = self.super_service.create_account_app_v3(cookie=self.super_service.cookie, **params)
        self.created_app_id = rsp["content"].get("app_id")
        self.log_info(f"创建的应用ID: {self.created_app_id}")

        self.start_step("获取普通成员账号并实例化")
        self.normal_acc = self.get_account_new(group_name="tenant_b", role=0)
        self.normal_service = AppClient(acc=self.normal_acc, auth_type=["cgi"], app="doc-b")

    def run_test(self):
        """测试执行：普通成员操作自建应用（预期返回403）"""
        # TODO, 接口调用
        pass

    def post_test(self):
        """后置清理：删除创建的应用"""
        self.start_step("清理：删除创建的应用")
        if self.created_app_id != "":
            self.super_service.delete_account_app_v3(
                app_id=self.created_app_id, 
                cookie=self.super_service.cookie, 
                vendor_type="Internal"
            )



class {test_case_name}03Test(ApiTestCaseBase):
    """越权校验 - 没有应用管理权限的管理员操作自建应用（预期返回403）"""

    owner = "{test_owner}"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.BVT
    status = ApiTestCaseBase.EnumStatus.Ready

    def pre_test(self):
        """前置条件：创建无应用管理权限的管理员角色并绑定用户"""
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="tenant_b", role=1)
        auth_type = ["cgi", "internal", "openapi", "u-openapi"]
        self.super_service = ApiClientBase(auth_type=auth_type, app="doc", acc=self.super_acc)
        self.created_app_id = None
        self.role_id = None
        self.member_union_id = None

        self.start_step("创建测试应用")
        self.app_name = f"越权校验{str(timestamp('MS'))[-4:]}"
        params = {
            "name": self.app_name,
            "vendor_type": "Internal"
        }
        rsp = self.super_service.create_account_app_v3(cookie=self.super_service.cookie, **params)
        self.log_info(f"创建应用返回: {rsp}")
        self.created_app_id = rsp["content"].get("app_id")
        self.log_info(f"创建的应用ID: {self.created_app_id}")

        self.start_step("创建不包含应用管理权限的角色")
        role_name = f"无应用权限角色_{generate_random_string(3)}_{timestamp('MS')}"
        role_params = {
            "assign_perm_downward": False,
            "base_info": {
                "desc": "测试角色，不包含应用管理权限",
                "name": role_name
            },
            "scopes": [{"scope_type": 1, "entities": []}],
            # 不包含 目标系统/Workspace/SelfApp 权限点
            "action_group_codes": [
                "目标系统/Contacts/Org/User/Default/Read",
                "目标系统/Contacts/Org/User/Phone/Read",
                "目标系统/Contacts/Org/User/Email/Read",
                "目标系统/Contacts/Org/User/Default/Export",
                "目标系统/Contacts/Org/User/Default/Write",
                "目标系统/Contacts/Org/User/Invitation/Write",
                "目标系统/Contacts/Org/User/Approval/Write",
                "目标系统/Contacts/Org/Dept/Default/Write",
                "目标系统/Contacts/HiddenRule",
                "目标系统/Contacts/UserGroup"
            ],
            "role_belong": 1
        }
        rsp = self.super_service.create_role_admin_v3(**role_params)
        self.log_info(f"创建角色返回: {rsp}")
        self.role_id = rsp["content"]["role_id"]
        self.log_info(f"创建的角色ID: {self.role_id}")

        self.start_step("获取普通成员账号")
        self.member_acc = self.get_account_new(group_name="doc", role=0)
        self.member_union_id = self.member_acc[3]
        self.log_info(f"普通成员union_id: {self.member_union_id}")

        self.start_step("将普通成员添加到无应用权限的角色")
        union_ids = [self.member_union_id]
        rsp = self.super_service.add_member_for_role(role_id=self.role_id, union_ids=union_ids)
        self.log_info(f"添加用户到角色结果: {rsp}")
        self.sleep(2)

        self.start_step("使用无应用权限的管理员实例化")
        cur_auth_type = ["cgi"]
        self.no_perm_admin_service = AppClient(acc=self.member_acc, auth_type=cur_auth_type, app="doc-b")

    def run_test(self):
        """测试执行：没有应用管理权限的管理员操作自建应用（预期返回403）"""
        # TODO, 接口调用
        pass

    def post_test(self):
        """后置清理：解绑用户角色、删除角色、删除应用"""
        if self.member_union_id != "" and self.role_id != "":
            self.start_step("解绑用户与角色")
            union_ids = [self.member_union_id]
            rsp = self.super_service.remove_member_role(role_id=self.role_id, union_ids=union_ids)
            self.log_info(f"解绑用户角色结果: {rsp}")

        if self.role_id != "":
            self.start_step("删除角色")
            self.super_service.delete_role_admin_v3(role_id=self.role_id)
            self.log_info(f"删除角色{self.role_id}成功")

        if self.created_app_id != "":
            self.start_step("删除创建的应用")
            rsp = self.super_service.delete_account_app_v3(
                app_id=self.created_app_id,
                cookie=self.super_service.cookie,
                vendor_type="Internal"
            )
            self.log_info(f"清理删除应用结果: {rsp}")


if __name__ == '__main__':
    {test_case_name}01Test().debug_run()
    {test_case_name}02Test().debug_run()
    {test_case_name}03Test().debug_run()

```

## 模板说明

### 1. 适用场景

该模板适用于企业自建应用相关接口的测试，基于 `SaveAppDataScopeV301Test` 设计，包含三种测试场景：

#### 1.1 Test01 - 正常场景测试
- **目的**：验证接口在正常情况下的功能
- **前置条件**：
  - 获取超管账号并实例化 `ApiClientBase`（支持多种认证方式）
  - 获取根部门ID
  - 创建测试用户（用于数据权限测试等场景）
  - 创建测试应用（`vendor_type="Internal"`）
- **测试执行**：在 `# TODO, 接口调用` 处添加具体接口测试逻辑
- **后置清理**：删除测试用户 → 删除测试应用

#### 1.2 Test02 - 权限校验测试
- **目的**：验证普通成员无权限操作自建应用
- **前置条件**：
  - 超管创建测试应用
  - 获取普通成员账号（`role=0`）
- **测试执行**：普通成员调用接口，预期返回403权限错误
- **预期结果**：`status_code=403`, `errCode=G40301`, `errMessage=目标系统/Workspace/SelfApp:Write`

#### 1.3 Test03 - 越权校验测试
- **目的**：验证没有应用管理权限的管理员无法操作自建应用
- **前置条件**：
  - 超管创建测试应用
  - 创建不包含 `目标系统/Workspace/SelfApp` 权限点的角色
  - 将普通成员添加到该角色（成为有限权限的管理员）
- **测试执行**：该管理员调用接口，预期返回403权限错误
- **后置清理**：解绑用户角色 → 删除角色 → 删除应用

### 2. 模板特性

**完整的应用生命周期管理：**
1. **pre_test 阶段**：创建测试应用、测试用户、配置角色和权限
2. **run_test 阶段**：执行接口测试和权限验证
3. **post_test 阶段**：清理测试应用、用户、角色和权限

**客户端类型说明：**
- **ApiClientBase**：通用客户端，支持多种认证方式（`["cgi", "u-openapi"]`）
- **AppClient**：用于应用管理相关接口，支持CGI认证

**应用类型：**
- `vendor_type="Internal"`：企业自建应用

**认证方式：**
- **Test01**：使用 `ApiClientBase`，支持 `cookie` 和 `u-openapi` 认证
- **Test02/Test03**：使用 `AppClient`，支持 `cookie` 认证

### 3. 使用指南

#### 3.1 替换占位符

- `{current_time}`: 当前时间
- `{user_name}`: 测试用例作者
- `{test_case_name}`: 测试用例类名
- `{test_owner}`: 用例负责人
- `{interface_description}`: 接口说明
- `{method}`: HTTP方法（GET/POST/PATCH/DELETE）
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
    """测试执行：设置数据权限"""
    self.start_step("设置数据权限为部分可见")
    time.sleep(0.5)
    rsp = self.service.save_app_data_scope_v3(
        cookie=self.service.cookie, 
        app_id=self.created_app_id, 
        rule_type=2,
        add={"dept_ids": [], "union_ids": [self.new_union_id]},
        delete={"dept_ids": [], "union_ids": []}, 
        vendor_type="Internal"
    )
    self.log_info(f"设置部分可见返回: {rsp}")
    self.assert_equal("status_code应为200", rsp["status_code"], 200)

    self.start_step("验证rule_type为2")
    time.sleep(0.5)
    query_rsp = self.service.get_self_app_data_scope_v3(
        cookie=self.service.cookie, 
        app_id=self.created_app_id, 
        vendor_type="Internal"
    )
    self.assert_equal("规则类型为部分可见", query_rsp["content"]["data"]["rule_type"], 2)

    self.start_step("设置数据权限为全部可见")
    time.sleep(0.5)
    rsp = self.service.save_app_data_scope_v3(
        cookie=self.service.cookie, 
        app_id=self.created_app_id, 
        rule_type=1,
        add={"dept_ids": [], "union_ids": []},
        delete={"dept_ids": [], "union_ids": []}, 
        vendor_type="Internal"
    )
    self.log_info(f"设置全部可见返回: {rsp}")
    self.assert_equal("status_code应为200", rsp["status_code"], 200)

    self.start_step("验证rule_type为1")
    time.sleep(0.5)
    query_rsp = self.service.get_self_app_data_scope_v3(
        cookie=self.service.cookie, 
        app_id=self.created_app_id, 
        vendor_type="Internal"
    )
    self.assert_equal("规则类型为全部可见", query_rsp["content"]["data"]["rule_type"], 1)
```

**Test02 - 权限校验：**
```python
def run_test(self):
    """测试执行：普通成员设置数据权限（预期返回403）"""
    self.start_step("普通成员尝试设置数据权限")
    time.sleep(0.5)
    rsp = self.normal_service.save_app_data_scope_v3(
        cookie=self.normal_service.cookie, 
        app_id=self.created_app_id, 
        rule_type=2,
        add={"dept_ids": [], "union_ids": []}, 
        delete={"dept_ids": [], "union_ids": []},
        vendor_type="Internal", 
        check_code=403
    )
    self.log_info(f"普通成员操作返回: {rsp}")
    
    self.start_step("验证返回403无权限错误")
    self.assert_equal("status_code应为403", rsp["status_code"], 403)
    self.assert_equal("返回包含errCode字段", "errCode" in rsp["content"], True)
    self.assert_equal("错误码应为G40301", rsp["content"].get("errCode"), "G40301")
    self.assert_equal("错误信息应包含权限点", rsp["content"].get("errMessage"), "目标系统/Workspace/SelfApp:Write")
```

**Test03 - 越权校验：**
```python
def run_test(self):
    """测试执行：没有应用管理权限的管理员设置数据权限（预期返回403）"""
    self.start_step("没有应用管理权限的管理员尝试设置数据权限")
    time.sleep(0.5)
    rsp = self.no_perm_admin_service.save_app_data_scope_v3(
        cookie=self.no_perm_admin_service.cookie,
        app_id=self.created_app_id,
        rule_type=2,
        add={"dept_ids": [], "union_ids": []},
        delete={"dept_ids": [], "union_ids": []},
        vendor_type="Internal",
        check_code=403
    )
    self.log_info(f"无应用权限管理员操作返回: {rsp}")

    self.start_step("验证返回403无权限错误")
    self.assert_equal("status_code应为403", rsp["status_code"], 403)
    self.assert_equal("返回包含errCode字段", "errCode" in rsp["content"], True)
    self.assert_equal("错误码应为G40301", rsp["content"].get("errCode"), "G40301")
    self.assert_equal("错误信息应包含权限点", rsp["content"].get("errMessage"), "目标系统/Workspace/SelfApp:Write")
```

### 4. 注意事项

1. **应用创建**：所有测试用例都需要在 `pre_test` 中创建测试应用
2. **用户创建**：Test01 中创建测试用户，用于数据权限等场景测试
3. **应用清理**：必须在 `post_test` 中删除创建的应用，避免资源泄漏
4. **用户清理**：Test01 需要先删除用户，再删除应用
5. **认证方式**：使用 `cookie` 认证（`self.service.cookie`）
6. **应用类型**：必须指定 `vendor_type="Internal"` 表示自建应用
7. **权限点**：Test03 中角色不包含 `目标系统/Workspace/SelfApp` 相关权限点
8. **延迟处理**：接口调用间添加 `time.sleep(0.5)` 避免并发问题
9. **角色清理**：Test03 需要先解绑用户，再删除角色，最后删除应用
10. **租户选择**：Test01 使用 `group_name="tenant_b"`，Test02/Test03 保持一致

### 5. 权限说明

**所需权限点：**
- `目标系统/Workspace/SelfApp:Write`：自建应用写权限（必需）
- `目标系统/Workspace/SelfApp:Read`：自建应用读权限（查询时需要）

**权限验证规则：**
- 超管（`role=1`）：拥有所有权限
- 普通成员（`role=0`）：无自建应用管理权限
- 自定义角色：根据 `action_group_codes` 配置决定权限

### 6. 参考示例

该模板基于以下测试用例设计：
- `op_testcase_new/op_phase_3_10/save_app_data_scope_v3.py`
  - `SaveAppDataScopeV301Test`：正常场景（包含用户创建）
  - `SaveAppDataScopeV3Test02`：权限校验
  - `SaveAppDataScopeV3Test03`：越权校验
