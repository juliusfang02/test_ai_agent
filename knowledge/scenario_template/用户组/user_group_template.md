# 用户组场景用例模板

## 模板说明

本模板基于 `GetMembersOfUserGroupOpenapiV302Test` 场景用例，适用于用户组相关接口的越权测试场景。

## 适用场景

- 用户组相关接口的测试（创建、查询、更新、删除用户组等）
- 用户组成员管理接口的测试（添加成员、删除成员、查询成员等）
- 需要完整的用户组生命周期（获取根部门 → 创建用户组 → 创建用户 → 添加成员 → 接口调用）
- 越权测试（租户越权、角色越权）

## 模板结构

### 正常场景测试用例模板

```python
class {{InterfaceName}}UserGroup01Test(ApiTestCaseBase):
    """
    {{接口功能描述}} - 正常场景
    """

    owner = "guoli"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.High
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    root_dept_id = ""
    new_user_group_id = ""
    new_union_id = ""
    new_user_name = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取root部门")
        rsp = self.super_user.get_root_department_by_openapi(headers=self.super_user.u_openapi_header)
        self.root_dept_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取root部门{self.root_dept_id}")

    def run_test(self):
        name = f"{self.__class__.__name__}_{generate_random_string(3)}"
        alias_id = generate_random_string(10)
        params = {
            "name": name,
            "description": name,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户组")
        rsp = self.super_user.create_user_group_openapi_v3(
            headers=self.super_user.u_openapi_header, **params)
        self.logger_info(f"创建用户组{rsp}")
        self.new_user_group_id = rsp["content"]["data"]["group_id"]

        self.start_step("【u-token】获取用户组详情")
        rsp = self.super_user.get_user_group_info_openapi_v3(
            headers=self.super_user.u_openapi_header, group_id=self.new_user_group_id)
        self.logger_info(f"获取用户组详情{rsp}")

        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        email = get_random_email()
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        params = {
            "name": self.new_user_name,
            "department_ids": [self.root_dept_id],
            "username": self.new_user_name,
            "email": email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]
        
        params = {
            "union_ids": [self.new_union_id]
        }
        self.start_step("【u-token】批量添加用户组成员")
        self.super_user.members_batch_add_user_group_api(
            headers=self.super_user.u_openapi_header, group_id=self.new_user_group_id, check_code=200, **params)
        time.sleep(2)

        # TODO, 接口调用

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")
        if self.new_user_group_id != "":
            time.sleep(5)
            self.start_step("【u-token】删除用户组")
            rsp = self.super_user.delete_user_group_openapi_v3(
                headers=self.super_user.u_openapi_header, group_id=self.new_user_group_id)
            self.logger_info(f"删除用户组{rsp}")
```

### 租户越权测试用例模板

```python
class {{InterfaceName}}UserGroup02Test(ApiTestCaseBase):
    """
    {{接口功能描述}} - 租户越权
    """

    owner = "guoli"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.High
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    root_dept_id = ""
    
    other_super_acc, other_super_user = [None] * 2
    other_account_id = ""
    other_admin_user_id = ""
    
    new_user_group_id = ""
    new_union_id = ""
    new_user_name = ""

    def pre_test(self):
        self.start_step("获取doc租户超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取tenant_b租户超管账号并实例化")
        self.other_super_acc = self.get_account_new(group_name="tenant_b", role=1)
        self.other_super_user = ApiClientBase(acc=self.other_super_acc, app="doc", auth_type=cur_auth_type)
        self.other_account_id = self.other_super_acc[2]
        self.other_admin_user_id = self.other_super_acc[3]

        self.start_step("获取doc租户root部门")
        rsp = self.super_user.get_root_department_by_openapi(headers=self.super_user.u_openapi_header)
        self.root_dept_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取root部门{self.root_dept_id}")

    def run_test(self):
        name = f"{self.__class__.__name__}_{generate_random_string(3)}"
        alias_id = generate_random_string(10)
        params = {
            "name": name,
            "description": name,
            "alias_id": alias_id
        }
        self.start_step("【doc租户】创建用户组")
        rsp = self.super_user.create_user_group_openapi_v3(
            headers=self.super_user.u_openapi_header, **params)
        self.logger_info(f"创建用户组{rsp}")
        self.new_user_group_id = rsp["content"]["data"]["group_id"]

        self.start_step("【doc租户】获取用户组详情")
        rsp = self.super_user.get_user_group_info_openapi_v3(
            headers=self.super_user.u_openapi_header, group_id=self.new_user_group_id)
        self.logger_info(f"获取用户组详情{rsp}")

        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        email = get_random_email()
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        params = {
            "name": self.new_user_name,
            "department_ids": [self.root_dept_id],
            "username": self.new_user_name,
            "email": email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【doc租户】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]
        
        params = {
            "union_ids": [self.new_union_id]
        }
        self.start_step("【doc租户】批量添加用户组成员")
        self.super_user.members_batch_add_user_group_api(
            headers=self.super_user.u_openapi_header, group_id=self.new_user_group_id, check_code=200, **params)
        time.sleep(2)

        # TODO, 接口调用
        # 租户越权测试：tenant_b租户访问doc租户的用户组

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"【doc租户】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")
        if self.new_user_group_id != "":
            time.sleep(5)
            self.start_step("【doc租户】删除用户组")
            rsp = self.super_user.delete_user_group_openapi_v3(
                headers=self.super_user.u_openapi_header, group_id=self.new_user_group_id)
            self.logger_info(f"删除用户组{rsp}")
```

### 角色越权测试用例模板

```python
class {{InterfaceName}}UserGroup03Test(ApiTestCaseBase):
    """
    {{接口功能描述}} - 角色越权
    """

    owner = "guoli"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.High
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    root_dept_id = ""
    
    normal_acc, normal_user = [None] * 2
    normal_account_id = ""
    normal_admin_user_id = ""
    
    new_user_group_id = ""
    new_union_id = ""
    new_user_name = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取普通成员账号并实例化")
        self.normal_acc = self.get_account_new(group_name="doc", role=0)
        self.normal_user = ApiClientBase(acc=self.normal_acc, app="doc", auth_type=cur_auth_type)
        self.normal_account_id = self.normal_acc[2]
        self.normal_admin_user_id = self.normal_acc[3]

        self.start_step("获取root部门")
        rsp = self.super_user.get_root_department_by_openapi(headers=self.super_user.u_openapi_header)
        self.root_dept_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取root部门{self.root_dept_id}")

    def run_test(self):
        name = f"{self.__class__.__name__}_{generate_random_string(3)}"
        alias_id = generate_random_string(10)
        params = {
            "name": name,
            "description": name,
            "alias_id": alias_id
        }
        self.start_step("【超管】创建用户组")
        rsp = self.super_user.create_user_group_openapi_v3(
            headers=self.super_user.u_openapi_header, **params)
        self.logger_info(f"创建用户组{rsp}")
        self.new_user_group_id = rsp["content"]["data"]["group_id"]

        self.start_step("【超管】获取用户组详情")
        rsp = self.super_user.get_user_group_info_openapi_v3(
            headers=self.super_user.u_openapi_header, group_id=self.new_user_group_id)
        self.logger_info(f"获取用户组详情{rsp}")

        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        email = get_random_email()
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        params = {
            "name": self.new_user_name,
            "department_ids": [self.root_dept_id],
            "username": self.new_user_name,
            "email": email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【超管】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]
        
        params = {
            "union_ids": [self.new_union_id]
        }
        self.start_step("【超管】批量添加用户组成员")
        self.super_user.members_batch_add_user_group_api(
            headers=self.super_user.u_openapi_header, group_id=self.new_user_group_id, check_code=200, **params)
        time.sleep(2)

        # TODO, 接口调用
        # 角色越权测试：普通成员访问超管的用户组

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"【超管】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")
        if self.new_user_group_id != "":
            time.sleep(5)
            self.start_step("【超管】删除用户组")
            rsp = self.super_user.delete_user_group_openapi_v3(
                headers=self.super_user.u_openapi_header, group_id=self.new_user_group_id)
            self.logger_info(f"删除用户组{rsp}")
```

## 关键要点

### 1. 用例结构
- **pre_test**: 准备测试数据（获取账号、获取根部门）
- **run_test**: 执行测试流程（创建用户组 → 创建用户 → 添加成员 → **# TODO, 接口调用**）
- **post_test**: 清理测试数据（删除用户、删除用户组）

### 2. 越权测试场景
- **Test01**: 正常场景（超管正常操作）
- **Test02**: 租户越权（tenant_b租户访问doc租户的用户组）
- **Test03**: 角色越权（普通成员访问超管的用户组）

### 3. 认证方式
- 使用U-OpenAPI认证（headers=self.super_user.u_openapi_header）
- 支持CGI、OpenAPI、U-OpenAPI多重认证

### 4. 关键步骤
1. 获取超管账号并实例化
2. 获取root部门ID
3. 创建用户组
4. 获取用户组详情
5. 创建测试用户
6. 批量添加用户组成员
7. **在 `# TODO, 接口调用` 处添加具体的接口测试逻辑**
8. 清理测试数据（删除用户、删除用户组）

### 5. 注意事项
- 用户组操作需要2秒延迟（time.sleep(2)）
- 删除用户组前需要5秒延迟（time.sleep(5)）
- 用户名和邮箱使用随机生成避免冲突
- post_test必须清理所有测试数据
- 支持t-token和u-token两种认证方式

## 使用示例

```python
# 导入必需的模块
import time
from libs.function.tools import generate_random_string, get_random_email
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase

# 使用用户组场景用例模板
class YourInterfaceUserGroup01Test(ApiTestCaseBase):
    """
    你的接口功能描述 - 正常场景
    """
    # ... 实现具体逻辑
    
    def run_test(self):
        # ... 创建用户组和用户流程
        
        # TODO, 接口调用
        # 在这里添加你的具体接口调用逻辑
        self.start_step("调用具体接口")
        params = {
            "page_size": 10
        }
        rsp = self.super_user.get_members_of_user_group_openapi_v3(
            group_id=self.new_user_group_id, **params)
        self.logger_info(f"接口响应: {rsp}")
```

## 接口示例

### 用户组管理接口
- 创建用户组：`create_user_group_openapi_v3`
- 获取用户组详情：`get_user_group_info_openapi_v3`
- 删除用户组：`delete_user_group_openapi_v3`
- 查询用户组列表：`query_user_group_list_openapi_v3`

### 用户组成员管理接口
- 批量添加用户组成员：`members_batch_add_user_group_api`
- 批量删除用户组成员：`members_batch_remove_user_group_api`
- 查询用户组成员：`get_members_of_user_group_openapi_v3`
- 查询用户组成员数量：`query_user_group_member_count_openapi`
