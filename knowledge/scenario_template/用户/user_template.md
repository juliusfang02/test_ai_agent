# 用户场景越权用例模板

基于 `CreateUserInfoOpenapiV301Test` 场景用例，适用于用户相关接口的越权测试。

## 模板结构

```python
# -*- coding: utf-8 -*-
# @Time    : {当前时间}
# @Author  : gillguo
# @File    : {文件名}.py
import time

from libs.function.tools import generate_random_string, get_random_email, rand_phone_num_for_doc
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase


class {接口名称}01Test(ApiTestCaseBase):
    """
        正常场景：{接口功能描述}
    """

    owner = "gillguo"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    new_union_id = ""
    root_department_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        self.start_step("【u-token】创建测试用户")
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
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

    def run_test(self):
        # TODO, 接口调用
        # 在此处添加具体的接口测试逻辑
        # 示例：
        # self.start_step("【u-token】{接口操作描述}")
        # rsp = self.super_user.{接口方法名}(union_id=self.new_union_id, ...)
        # self.logger_info(f"{接口操作描述}{rsp}")
        # 添加断言验证
        pass

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")


class {接口名称}02Test(ApiTestCaseBase):
    """
        租户越权：租户tenant_b访问租户doc的用户数据
    """

    owner = "gillguo"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, super_user = [None] * 2
    other_super_acc, other_super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    other_account_id = ""
    other_admin_user_id = ""
    new_union_id = ""
    root_department_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化（租户doc）")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取超管账号并实例化（租户tenant_b）")
        self.other_super_acc = self.get_account_new(group_name="tenant_b", role=1)
        self.other_super_user = ApiClientBase(acc=self.other_super_acc, app="doc", auth_type=cur_auth_type)
        self.other_account_id = self.other_super_acc[2]
        self.other_admin_user_id = self.other_super_acc[3]

        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        self.start_step("【u-token】创建测试用户")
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
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

    def run_test(self):
        # TODO, 接口调用
        # 使用 other_super_user（tenant_b租户）访问 doc租户的用户数据，预期返回403或401
        # 示例：
        # self.start_step("【租户越权】tenant_b租户访问doc租户的用户")
        # rsp = self.other_super_user.{接口方法名}(union_id=self.new_union_id, ..., check_code=403)
        # self.logger_info(f"租户越权测试{rsp}")
        pass

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")


class {接口名称}03Test(ApiTestCaseBase):
    """
        角色越权：普通成员访问需要超管权限的接口
    """

    owner = "gillguo"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, super_user = [None] * 2
    other_super_acc, other_super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    other_account_id = ""
    other_admin_user_id = ""
    new_union_id = ""
    root_department_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化（role=1）")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取普通成员账号并实例化（role=0）")
        self.other_super_acc = self.get_account_new(group_name="doc", role=0)
        self.other_super_user = ApiClientBase(acc=self.other_super_acc, app="doc", auth_type=cur_auth_type)
        self.other_account_id = self.other_super_acc[2]
        self.other_admin_user_id = self.other_super_acc[3]

        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        self.start_step("【u-token】创建测试用户")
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
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

    def run_test(self):
        # TODO, 接口调用
        # 使用 other_super_user（普通成员）访问需要超管权限的接口，预期返回403或401
        # 示例：
        # self.start_step("【角色越权】普通成员访问超管接口")
        # rsp = self.other_super_user.{接口方法名}(union_id=self.new_union_id, ..., check_code=403)
        # self.logger_info(f"角色越权测试{rsp}")
        pass

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")


if __name__ == '__main__':
    {接口名称}01Test().debug_run()
    # {接口名称}02Test().debug_run()
    # {接口名称}03Test().debug_run()

```

## 使用说明

1. **模板变量替换**：
   - `{接口名称}`：替换为实际接口名称（如 `GetUserInfo`）
   - `{接口功能描述}`：替换为接口功能说明
   - `{当前时间}`：替换为生成时间
   - `{文件名}`：替换为测试文件名

2. **TODO 接口调用位置**：
   - 在每个测试类的 `run_test` 方法中找到 `# TODO, 接口调用` 注释
   - 在该位置添加具体的接口测试逻辑

3. **测试场景说明**：
   - **Test01**：正常场景，使用超管账号测试接口正常功能
   - **Test02**：租户越权，tenant_b租户访问doc租户的数据（预期返回403/401）
   - **Test03**：角色越权，普通成员访问需要超管权限的接口（预期返回403/401）

4. **认证方式**：
   - 支持 `cgi`、`openapi`（t-token）、`u-openapi`（u-token）三种认证
   - 根据接口要求选择合适的认证方式

5. **数据清理**：
   - 在 `pre_test` 中创建测试数据（用户）
   - 在 `post_test` 中清理测试数据
   - 确保测试不会留下脏数据

## 示例

假设需要测试"获取用户详情"接口，在 `run_test` 中添加：

```python
def run_test(self):
    # TODO, 接口调用
    self.start_step("【u-token】获取用户详情")
    rsp = self.super_user.get_user_info_openapi_v3(
        headers=self.super_user.u_openapi_header, 
        union_id=self.new_union_id, 
        ignore_status=True
    )
    self.logger_info(f"获取用户详情{rsp}")
    cur_user_name = rsp["content"]["data"]["user"]["name"]
    self.assert_(f"获取用户详情, 预期用户名称为{self.new_user_name}", cur_user_name == self.new_user_name)
```

## 注意事项

1. 确保在 `# TODO, 接口调用` 处添加实际的接口调用逻辑
2. 越权测试需要设置正确的 `check_code`（如 403、401）
3. 每个测试类都要处理数据创建和清理
4. 使用合适的认证方式（根据接口要求）
5. 添加必要的断言验证测试结果
