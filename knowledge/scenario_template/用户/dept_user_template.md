# 部门下用户场景用例模板

**用例生成模板：** main模块最后一行为空行

## 租户越权用户组模板

```python
# -*- coding: utf-8 -*-
# @Time    : {current_time}
# @Author  : {user_name}
# @File    : {test_case_name}.py
import time
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase
from libs.function.tools import timestamp, generate_random_string


class {test_case_name}01Test(ApiTestCaseBase):
    """
    {desc_case} - 租户越权测试
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""

    other_super_acc, other_super_user = [None] * 2
    other_account_id = ""
    other_admin_user_id = ""

    root_department_id = ""
    new_department_id = ""
    new_union_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取超管账号并实例化")
        self.other_super_acc = self.get_account_new(group_name="tenant_b", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.other_super_user = ApiClientBase(acc=self.other_super_acc, app="doc", auth_type=cur_auth_type)
        self.other_account_id = self.other_super_acc[2]
        self.other_admin_user_id = self.other_super_acc[3]

        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        early_ctime = timestamp("MS")
        department_name = f"{self.__class__.__name__}__{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": self.root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": "",
            "email": "",
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

    def run_test(self):
        # TODO, 接口调用
        pass

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")
        
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")


class {test_case_name}02Test(ApiTestCaseBase):
    """
    {desc_case} - 角色越权测试
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission, role_op"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""

    other_super_acc, other_super_user = [None] * 2
    other_account_id = ""
    other_admin_user_id = ""

    root_department_id = ""
    new_department_id = ""
    new_union_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="tenant_b", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取超管账号并实例化")
        self.other_super_acc = self.get_account_new(group_name="tenant_b", role=0)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.other_super_user = ApiClientBase(acc=self.other_super_acc, app="doc", auth_type=cur_auth_type)
        self.other_account_id = self.other_super_acc[2]
        self.other_admin_user_id = self.other_super_acc[3]

        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        early_ctime = timestamp("MS")
        department_name = f"{self.__class__.__name__}__{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": self.root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": "",
            "email": "",
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

    def run_test(self):
        # TODO, 接口调用
        pass

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")
        
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")


if __name__ == '__main__':
    {test_case_name}01Test().debug_run()
    {test_case_name}02Test().debug_run()

```

## 模板说明

### 1. 越权用户组分类

该模板包含两种越权测试场景：

#### 1.1 租户越权用户组 (Test01)
- **目的**：测试跨租户访问控制
- **用户组配置**：
  - `super_user`: `group_name="doc"`, `role=1` (超管)
  - `other_super_user`: `group_name="tenant_b"`, `role=1` (另一个租户的超管)
- **测试场景**：验证租户A的用户不能访问租户B的资源

#### 1.2 角色越权用户组 (Test02)
- **目的**：测试角色权限控制
- **用户组配置**：
  - `super_user`: `group_name="tenant_b"`, `role=1` (超管)
  - `other_super_user`: `group_name="tenant_b"`, `role=0` (普通成员)
- **测试场景**：验证普通用户不能执行管理员操作

### 2. 模板结构

#### pre_test 阶段
1. 初始化两个用户组（超管和其他用户）
2. 获取根部门
3. 创建测试部门
4. 在测试部门下创建测试用户

#### run_test 阶段
- 在 `# TODO, 接口调用` 处添加具体的接口测试逻辑
- 测试正常场景和越权场景

#### post_test 阶段
1. 清理创建的测试用户
2. 清理创建的测试部门

### 3. 使用指南

1. **替换占位符**：
   - `{current_time}`: 当前时间
   - `{user_name}`: 测试用例作者
   - `{test_case_name}`: 测试用例类名
   - `{desc_case}`: 用例描述
   - `{test_owner}`: 用例负责人

2. **添加接口调用**：
   在 `run_test` 方法的 `# TODO, 接口调用` 处添加：
   ```python
   # 示例：测试获取用户信息接口
   self.start_step("【u-token】获取企业用户详情")
   rsp = self.super_user.get_user_info_openapi_v3(
       headers=self.super_user.u_openapi_header, 
       union_id=self.new_union_id
   )
   self.logger_info(f"获取企业用户详情{rsp}")
   
   # 租户越权测试（Test01）：other_super_user 尝试访问 super_user 的资源
   self.start_step("【u-token】跨租户获取用户详情（预期失败）")
   rsp = self.other_super_user.get_user_info_openapi_v3(
       headers=self.other_super_user.u_openapi_header,
       union_id=self.new_union_id,
       check_code=400  # 预期返回400错误
   )
   self.logger_info(f"跨租户获取用户详情{rsp}")
   
   # 角色越权测试（Test02）：普通用户尝试执行管理员操作
   self.start_step("【u-token】普通用户获取用户详情（预期失败）")
   rsp = self.other_super_user.get_user_info_openapi_v3(
       headers=self.other_super_user.u_openapi_header,
       union_id=self.new_union_id,
       check_code=403  # 预期返回403错误
   )
   self.logger_info(f"普通用户获取用户详情{rsp}")
   ```

3. **添加断言验证**：
   ```python
   # 正常场景断言
   self.assert_(f"获取企业用户详情成功", rsp["content"]["data"]["user"]["name"] == self.new_user_name)
   
   # 越权场景断言
   self.assert_(f"跨租户访问被拒绝", rsp["statusCode"] == 400)
   ```

### 4. 参考示例

该模板基于 `GetUserInfoOpenapiV305Test` 测试用例，提供了完整的部门和用户创建流程，适用于需要测试部门下用户相关接口的场景。
