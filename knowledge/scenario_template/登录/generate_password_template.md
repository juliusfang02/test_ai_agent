# 随机生成密码场景越权用例模板

基于 `GenerateEnterprisePasswordOP01Test` 场景用例，适用于随机生成密码相关接口的越权测试。

## 模板结构

```python
# -*- coding: utf-8 -*-
# @Time    : {当前时间}
# @Author  : gillguo
# @File    : {文件名}.py
import time
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase
from libs.function.tools import timestamp, generate_random_string, get_random_email
from settings import TEST_ENV


class {接口名称}OP01Test(ApiTestCaseBase):
    """
    {接口功能描述}-正常场景测试
    """

    owner = "gillguo"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    admin_phone = ""

    new_department_id = ""
    new_union_id = ""

    domain_name_suffix = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        if TEST_ENV == "prerelease":
            self.domain_name_suffix = "pre-account.tencent.com"
        elif TEST_ENV == "pub":
            self.domain_name_suffix = "account.tencent.com"
        if TEST_ENV.find("ci-") != -1 or TEST_ENV.find("CI-") != -1:
            self.domain_name_suffix = f"{TEST_ENV}-account.tencent.com"

        # 获取根部门
        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        # 创建部门
        early_ctime = timestamp("MS")
        department_name = f"create_dept_{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": self.root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

    def run_test(self):
        # 创建用户
        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        cur_email = get_random_email()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": "",
            "email": cur_email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        # TODO, 接口调用
        # 在此处添加具体的接口测试逻辑
        # 示例：
        # self.start_step(f"为用户{self.new_union_id}生成企业账号随机密码")
        # rsp = self.super_user.generate_enterprise_password(union_id=self.new_union_id)
        # self.logger_info(f"为用户{self.new_union_id}生成企业账号随机密码{rsp}")
        pass

    def post_test(self):
        self.start_step("清理测试数据")
        # 删除用户
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")

        # 删除部门
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")


class {接口名称}OP02Test(ApiTestCaseBase):
    """
    {接口功能描述}-无权限越权
    """

    owner = "gillguo"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    admin_phone = ""

    new_department_id = ""
    new_union_id = ""
    domain_name_suffix = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        if TEST_ENV == "prerelease":
            self.domain_name_suffix = "pre-account.tencent.com"
        elif TEST_ENV == "pub":
            self.domain_name_suffix = "account.tencent.com"
        if TEST_ENV.find("ci-") != -1 or TEST_ENV.find("CI-") != -1:
            self.domain_name_suffix = f"{TEST_ENV}-account.tencent.com"

        # 获取根部门
        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        # 创建部门
        early_ctime = timestamp("MS")
        department_name = f"create_dept_{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": self.root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

    def run_test(self):
        # 创建用户
        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        cur_email = get_random_email()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": "",
            "email": cur_email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        # TODO, 接口调用
        # 使用空cookie调用接口，测试无权限越权
        # 示例：
        # self.start_step(f"为用户{self.new_union_id}生成企业账号随机密码-无权限越权测试")
        # # 保存原cookie
        # original_cookie = self.super_user.cookie
        # # 设置空cookie
        # self.super_user.cookie = ""
        # rsp = self.super_user.generate_enterprise_password(union_id=self.new_union_id)
        # self.logger_info(f"为用户{self.new_union_id}生成企业账号随机密码{rsp}")
        # # 恢复原cookie
        # self.super_user.cookie = original_cookie
        # # 断言验证应返回401或403等越权错误码
        pass

    def post_test(self):
        self.start_step("清理测试数据")
        # 删除用户
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")

        # 删除部门
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")


class {接口名称}OP03Test(ApiTestCaseBase):
    """
    {接口功能描述}-租户越权
    """

    owner = "gillguo"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    admin_phone = ""

    other_acc, other_user = [None] * 2
    other_account_id = ""
    other_user_id = ""

    new_department_id = ""
    new_union_id = ""
    domain_name_suffix = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取其他租户账号并实例化")
        self.other_acc = self.get_account_new(group_name="sogou_op", role=1)
        self.other_user = ApiClientBase(acc=self.other_acc, app="sogouinput", auth_type=cur_auth_type)
        self.other_account_id = self.other_acc[2]
        self.other_user_id = self.other_acc[3]

        if TEST_ENV == "prerelease":
            self.domain_name_suffix = "pre-account.tencent.com"
        elif TEST_ENV == "pub":
            self.domain_name_suffix = "account.tencent.com"
        if TEST_ENV.find("ci-") != -1 or TEST_ENV.find("CI-") != -1:
            self.domain_name_suffix = f"{TEST_ENV}-account.tencent.com"

        # 获取根部门
        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        # 创建部门
        early_ctime = timestamp("MS")
        department_name = f"create_dept_{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": self.root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

    def run_test(self):
        # 创建用户
        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        cur_email = get_random_email()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": "",
            "email": cur_email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        # TODO, 接口调用
        # 使用other_user（其他租户）调用接口，测试租户越权
        # 示例：
        # self.start_step(f"为用户{self.new_union_id}生成企业账号随机密码-租户越权测试")
        # rsp = self.other_user.generate_enterprise_password(union_id=self.new_union_id)
        # self.logger_info(f"为用户{self.new_union_id}生成企业账号随机密码{rsp}")
        # # 断言验证应返回401或403等越权错误码
        pass

    def post_test(self):
        self.start_step("清理测试数据")
        # 删除用户
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")

        # 删除部门
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")


class {接口名称}OP04Test(ApiTestCaseBase):
    """
    {接口功能描述}-角色越权
    """

    owner = "gillguo"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    admin_phone = ""

    other_acc, other_user = [None] * 2
    other_account_id = ""
    other_user_id = ""

    new_department_id = ""
    new_union_id = ""
    domain_name_suffix = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="tenant_b", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取其他角色账号并实例化")
        self.other_acc = self.get_account_new(group_name="tenant_b", role=0)
        self.other_user = ApiClientBase(acc=self.other_acc, app="doc", auth_type=cur_auth_type)
        self.other_account_id = self.other_acc[2]
        self.other_user_id = self.other_acc[3]

        if TEST_ENV == "prerelease":
            self.domain_name_suffix = "pre-account.tencent.com"
        elif TEST_ENV == "pub":
            self.domain_name_suffix = "account.tencent.com"
        if TEST_ENV.find("ci-") != -1 or TEST_ENV.find("CI-") != -1:
            self.domain_name_suffix = f"{TEST_ENV}-account.tencent.com"

        # 获取根部门
        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        # 创建部门
        early_ctime = timestamp("MS")
        department_name = f"create_dept_{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": self.root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

    def run_test(self):
        # 创建用户
        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        cur_email = get_random_email()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": "",
            "email": cur_email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        # TODO, 接口调用
        # 使用other_user（普通成员）调用接口，测试角色越权
        # 示例：
        # self.start_step(f"为用户{self.new_union_id}生成企业账号随机密码-角色越权测试")
        # rsp = self.other_user.generate_enterprise_password(union_id=self.new_union_id)
        # self.logger_info(f"为用户{self.new_union_id}生成企业账号随机密码{rsp}")
        # # 断言验证应返回401或403等越权错误码
        pass

    def post_test(self):
        self.start_step("清理测试数据")
        # 删除用户
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")

        # 删除部门
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")


if __name__ == "__main__":
    # {接口名称}OP01Test().debug_run()
    # {接口名称}OP02Test().debug_run()
    # {接口名称}OP03Test().debug_run()
    # {接口名称}OP04Test().debug_run()
    pass

```

## 模板说明

### 适用场景
- 随机生成密码相关接口的越权测试
- 需要完整的用户创建、密码生成流程的测试场景
- 包含无权限越权、租户越权和角色越权的测试场景

### 测试流程
1. **正常场景（OP01Test）**：
   - 获取超管账号并实例化
   - 创建部门和用户
   - 在 `# TODO, 接口调用` 处添加具体的密码生成接口调用
   - 清理测试数据

2. **无权限越权场景（OP02Test）**：
   - 使用空cookie调用接口
   - 验证应返回401或403错误

3. **租户越权场景（OP03Test）**：
   - 使用两个不同租户的账号（doc 和 sogou_op）
   - 租户A创建用户
   - 租户B尝试为租户A的用户生成密码
   - 验证应返回401或403错误

4. **角色越权场景（OP04Test）**：
   - 使用同一租户的不同角色账号（超管role=1 和 普通成员role=0）
   - 超管创建用户
   - 普通成员尝试为超管创建的用户生成密码
   - 验证应返回401或403错误

### 关键步骤
1. **获取根部门**：使用 U-OpenAPI 认证获取根部门ID
2. **创建测试部门**：在根部门下创建测试部门
3. **创建测试用户**：使用随机邮箱创建用户
4. **生成密码**：在 `# TODO, 接口调用` 处添加密码生成接口（如 `generate_enterprise_password`）
5. **数据清理**：删除测试用户和部门

### 认证方式
- CGI + OpenAPI + U-OpenAPI 认证
- 使用 `cur_auth_type = ["cgi", "openapi", "u-openapi"]`

### 注意事项
1. 必须在 `# TODO, 接口调用` 注释处添加具体的接口测试逻辑
2. 租户越权使用不同app（doc vs sogouinput）
3. 角色越权使用相同租户不同角色（role=1 vs role=0）
4. 确保在post_test中清理所有创建的测试数据
5. 每个测试用例main块最后一行为空行
6. 类命名使用 `OP` 后缀（如 `GenerateEnterprisePasswordOP01Test`）

### 越权维度
1. **无权限越权（OP02）**：使用空cookie调用接口，验证未认证访问控制
2. **租户越权（OP03）**：验证不同租户之间的数据隔离
3. **角色越权（OP04）**：验证不同角色的权限控制

### 变量替换说明
- `{当前时间}`: 生成用例时的当前时间
- `{文件名}`: 生成的测试文件名（不含.py后缀）
- `{接口名称}`: 测试的接口名称（驼峰命名，如 `GenerateEnterprisePassword`）
- `{接口功能描述}`: 接口的功能描述文本（如 `生成企业账号随机密码`）
