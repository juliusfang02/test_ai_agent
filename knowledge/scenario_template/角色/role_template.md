# 角色场景用例模板

## 模板说明

本模板基于 `CreatRoleV301Test` 测试用例设计，适用于角色相关接口的越权测试场景。

### 模板特点
- **完整的角色生命周期**：创建角色 → 接口操作 → 删除角色
- **越权测试覆盖**：租户越权测试、角色越权测试
- **CGI认证方式**：使用CGI认证进行角色管理操作
- **权限点配置**：包含常用的角色权限点配置示例

### 适用场景
- 角色创建接口（`create_role_admin_v3`）
- 角色查询接口（`get_role_detail_admin_v3`）
- 角色更新接口（`update_role_admin_v3`）
- 角色删除接口（`delete_role_admin_v3`）
- 角色绑定/解绑用户接口
- 角色相关的其他管理接口

### 使用方法

1. **替换占位符**：
   - `{InterfaceName}Test01/Test02`：接口名称（首字母大写驼峰式）+ Test + 序号
   - `{接口中文描述}`：接口的中文说明
   - `{your_name}`：测试用例所有者

2. **在 `# TODO, 接口调用` 处添加接口调用代码**

3. **根据具体接口调整**：
   - 角色权限点配置（`action_group_codes`）
   - 角色范围配置（`scopes`）
   - 断言验证逻辑

### 参考用例
- 文件路径：`testcases/cgi_testcase/admin_testcase/role/create_role_admin_v3.py`
- 测试类：`CreatRoleV301Test`

---

## 模板代码

### Test01 - 租户越权测试

```python
# -*- coding: utf-8 -*-
# @Time    : {YYYY/MM/DD HH:MM}
# @Author  : {your_name}
# @File    : {file_name}.py
from libs.function.tools import timestamp, generate_random_string
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase


class {InterfaceName}Test01(ApiTestCaseBase):
    """
        {接口中文描述} - 租户越权测试
        1. 租户A创建角色
        2. 租户B尝试访问租户A的角色（预期失败）
    """

    owner = "{your_name}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    super_acc, super_user = [None] * 2
    other_super_acc, other_super_user = [None] * 2
    role_id = ""

    def pre_test(self):
        self.start_step("获取租户A超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        self.super_user = ApiClientBase(acc=self.super_acc, auth_type=["cgi"])

        self.start_step("获取租户B超管账号并实例化")
        self.other_super_acc = self.get_account_new(group_name="tenant_b", role=1)
        self.other_super_user = ApiClientBase(acc=self.other_super_acc, auth_type=["cgi"])

    def run_test(self):
        create_time = timestamp("MS")
        role_name = f"{InterfaceName}Test01_{generate_random_string(3)}_{create_time}"
        params = {
            "assign_perm_downward": False,
            "base_info": {
                "desc": role_name,
                "name": role_name
            },
            "scopes": [{"scope_type": 1, "entities": []}],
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
                "目标系统/Contacts/UserGroup",
                "目标系统/App/Licenses",
                "目标系统/Workspace/SelfApp",
                "目标系统/Setting/Account",
                "目标系统/Setting/Role",
                "目标系统/Log/User",
                "目标系统/Log/Admin",
                "目标系统/Custom/Brands"
            ],
            "role_belong": 1
        }
        self.start_step("租户A创建角色")
        rsp = self.super_user.create_role_admin_v3(**params, check_code=200)
        self.logger_info(f"租户A创建角色, {rsp}")
        self.role_id = rsp["content"]["role_id"]

        self.start_step("租户A查看角色")
        rsp = self.super_user.get_role_detail_admin_v3(role_id=self.role_id, check_code=200)
        self.logger_info(f"租户A查看角色, {rsp}")
        cur_role_id = rsp["content"]["role_id"]
        self.assert_equal(f"查看角色详情，预期角色ID={self.role_id}", cur_role_id == self.role_id)

        # TODO, 接口调用
        # 示例：租户B尝试访问租户A的角色
        self.start_step("租户B尝试访问租户A的角色（预期失败）")
        rsp = self.other_super_user.get_role_detail_admin_v3(role_id=self.role_id, check_code=200)
        self.logger_info(f"租户B访问租户A角色返回, {rsp}")
        # 验证越权失败（根据实际接口返回调整断言）
        # self.assert_equal("租户越权应该失败", rsp["errCode"], "E0010000")

    def post_test(self):
        if self.role_id != "":
            self.start_step("租户A删除角色")
            self.super_user.delete_role_admin_v3(role_id=self.role_id)
```

### Test02 - 角色越权测试

```python
class {InterfaceName}Test02(ApiTestCaseBase):
    """
        {接口中文描述} - 角色越权测试
        1. 超管创建角色
        2. 普通成员尝试访问角色（预期失败）
    """

    owner = "{your_name}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    super_acc, super_user = [None] * 2
    normal_acc, normal_user = [None] * 2
    role_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="tenant_b", role=1)
        self.super_user = ApiClientBase(acc=self.super_acc, auth_type=["cgi"])

        self.start_step("获取普通成员账号并实例化")
        self.normal_acc = self.get_account_new(group_name="tenant_b", role=0)
        self.normal_user = ApiClientBase(acc=self.normal_acc, auth_type=["cgi"])

    def run_test(self):
        create_time = timestamp("MS")
        role_name = f"{InterfaceName}Test02_{generate_random_string(3)}_{create_time}"
        params = {
            "assign_perm_downward": False,
            "base_info": {
                "desc": role_name,
                "name": role_name
            },
            "scopes": [{"scope_type": 1, "entities": []}],
            "action_group_codes": [
                "目标系统/Contacts/Org/User/Default/Read",
                "目标系统/Contacts/Org/User/Phone/Read",
                "目标系统/Contacts/Org/User/Email/Read",
                "目标系统/Contacts/Org/User/Default/Export",
                "目标系统/Contacts/Org/User/Default/Write"
            ],
            "role_belong": 1
        }
        self.start_step("超管创建角色")
        rsp = self.super_user.create_role_admin_v3(**params, check_code=200)
        self.logger_info(f"超管创建角色, {rsp}")
        self.role_id = rsp["content"]["role_id"]

        self.start_step("超管查看角色")
        rsp = self.super_user.get_role_detail_admin_v3(role_id=self.role_id, check_code=200)
        self.logger_info(f"超管查看角色, {rsp}")
        cur_role_id = rsp["content"]["role_id"]
        self.assert_equal(f"查看角色详情，预期角色ID={self.role_id}", cur_role_id == self.role_id)

        # TODO, 接口调用
        # 示例：普通成员尝试访问角色
        self.start_step("普通成员尝试访问角色（预期失败）")
        rsp = self.normal_user.get_role_detail_admin_v3(role_id=self.role_id, check_code=200)
        self.logger_info(f"普通成员访问角色返回, {rsp}")
        # 验证权限不足（根据实际接口返回调整断言）
        # self.assert_equal("角色越权应该失败", rsp["errCode"], "G40301")

    def post_test(self):
        if self.role_id != "":
            self.start_step("超管删除角色")
            self.super_user.delete_role_admin_v3(role_id=self.role_id)
```

---

## 代码说明

### 1. pre_test 阶段

#### Test01 - 租户越权测试
初始化两个不同租户的超管账号：
- 租户A：`group_name="doc"`, `role=1`
- 租户B：`group_name="tenant_b"`, `role=1`

```python
self.super_acc = self.get_account_new(group_name="doc", role=1)
self.super_user = ApiClientBase(acc=self.super_acc, auth_type=["cgi"])

self.other_super_acc = self.get_account_new(group_name="tenant_b", role=1)
self.other_super_user = ApiClientBase(acc=self.other_super_acc, auth_type=["cgi"])
```

#### Test02 - 角色越权测试
初始化同一租户的超管和普通成员账号：
- 超管：`group_name="tenant_b"`, `role=1`
- 普通成员：`group_name="tenant_b"`, `role=0`

```python
self.super_acc = self.get_account_new(group_name="tenant_b", role=1)
self.super_user = ApiClientBase(acc=self.super_acc, auth_type=["cgi"])

self.normal_acc = self.get_account_new(group_name="tenant_b", role=0)
self.normal_user = ApiClientBase(acc=self.normal_acc, auth_type=["cgi"])
```

### 2. run_test 阶段

#### 步骤1：创建角色
```python
create_time = timestamp("MS")
role_name = f"{InterfaceName}Test01_{generate_random_string(3)}_{create_time}"
params = {
    "assign_perm_downward": False,
    "base_info": {
        "desc": role_name,
        "name": role_name
    },
    "scopes": [{"scope_type": 1, "entities": []}],
    "action_group_codes": [...],  # 权限点列表
    "role_belong": 1
}
rsp = self.super_user.create_role_admin_v3(**params, check_code=200)
self.role_id = rsp["content"]["role_id"]
```

#### 步骤2：查看角色并验证
```python
rsp = self.super_user.get_role_detail_admin_v3(role_id=self.role_id, check_code=200)
cur_role_id = rsp["content"]["role_id"]
self.assert_equal(f"查看角色详情，预期角色ID={self.role_id}", cur_role_id == self.role_id)
```

#### 步骤3：在 `# TODO, 接口调用` 处添加越权测试代码

**示例1：测试租户越权访问角色**
```python
# TODO, 接口调用
self.start_step("租户B尝试访问租户A的角色（预期失败）")
rsp = self.other_super_user.get_role_detail_admin_v3(role_id=self.role_id, check_code=200)
self.logger_info(f"租户B访问租户A角色返回, {rsp}")
# 验证越权失败
self.assert_equal("租户越权应该失败", rsp["errCode"], "E0010000")
```

**示例2：测试普通成员更新角色**
```python
# TODO, 接口调用
self.start_step("普通成员尝试更新角色（预期失败）")
update_params = {
    "role_id": self.role_id,
    "base_info": {
        "desc": "updated_desc",
        "name": "updated_name"
    }
}
rsp = self.normal_user.update_role_admin_v3(**update_params, check_code=200)
self.logger_info(f"普通成员更新角色返回, {rsp}")
# 验证权限不足
self.assert_equal("角色越权应该失败", rsp["errCode"], "G40301")
self.assert_equal("错误信息应包含权限点", "目标系统/Setting/Role" in rsp["errMessage"])
```

**示例3：测试删除角色的越权**
```python
# TODO, 接口调用
self.start_step("租户B尝试删除租户A的角色（预期失败）")
rsp = self.other_super_user.delete_role_admin_v3(role_id=self.role_id, check_code=200)
self.logger_info(f"租户B删除租户A角色返回, {rsp}")
# 验证越权删除失败
self.assert_equal("租户越权删除应该失败", rsp["errCode"], "E0010000")

# 验证角色仍然存在
check_rsp = self.super_user.get_role_detail_admin_v3(role_id=self.role_id, check_code=200)
self.assert_equal("角色应该仍然存在", check_rsp["content"]["role_id"], self.role_id)
```

### 3. post_test 阶段
清理测试数据：
- 删除创建的角色
- 确保资源被正确释放

```python
def post_test(self):
    if self.role_id != "":
        self.start_step("删除角色")
        self.super_user.delete_role_admin_v3(role_id=self.role_id)
```

---

## 关键要点

### 认证方式
- **CGI认证**：角色管理接口通常使用CGI认证
- 实例化客户端：`ApiClientBase(acc=self.super_acc, auth_type=["cgi"])`

### 角色参数说明

#### base_info - 基本信息
```python
{
    "name": str,   # 角色名称
    "desc": str    # 角色描述
}
```

#### scopes - 角色范围
```python
[
    {
        "scope_type": int,  # 1=全员可见，2=指定范围
        "entities": []      # 指定范围的实体列表
    }
]
```

#### action_group_codes - 权限点列表
常用权限点：
- `目标系统/Contacts/Org/User/Default/Read`：用户读权限
- `目标系统/Contacts/Org/User/Default/Write`：用户写权限
- `目标系统/Contacts/Org/Dept/Default/Write`：部门写权限
- `目标系统/Setting/Role`：角色管理权限
- `目标系统/Workspace/SelfApp`：自建应用管理权限
- `目标系统/Log/User`：用户日志查看权限
- `目标系统/Log/Admin`：管理日志查看权限

#### role_belong - 角色归属
- `1`：普通自定义角色
- `17`：全托管角色（仅支持预置超管）

#### assign_perm_downward - 权限下沉
- `False`：权限不下沉
- `True`：权限下沉到子部门

### 常用接口
- `create_role_admin_v3`：创建角色
- `get_role_detail_admin_v3`：查看角色详情
- `update_role_admin_v3`：更新角色
- `delete_role_admin_v3`：删除角色
- `bind_users_to_role_admin_v3`：绑定用户到角色
- `unbind_users_from_role_admin_v3`：解绑用户从角色

### 断言验证
- 验证返回的 `role_id` 与预期一致
- 验证越权操作返回错误码（如 `E0010000`、`G40301`）
- 验证错误信息包含相关权限点说明
- 验证角色删除后不再存在

### 越权测试要点

#### 租户越权（Test01）
- 租户A创建的角色，租户B不能访问
- 租户B尝试访问/修改/删除租户A的角色应失败
- 验证数据隔离性

#### 角色越权（Test02）
- 超管创建的角色，普通成员不能访问
- 普通成员尝试访问/修改/删除角色应返回权限不足
- 验证角色权限控制

### 注意事项
- 角色名称建议使用时间戳+随机字符串避免冲突
- 清理阶段确保删除所有创建的角色
- 角色管理操作通常需要 `目标系统/Setting/Role` 权限
- `role_belong=17` 的全托管角色仅支持预置超管创建
- 权限点配置要合理，避免权限过大或过小
