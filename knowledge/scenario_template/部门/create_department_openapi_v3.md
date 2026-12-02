# 部门 OpenAPI v3 用例模板

> 模板版本：v1.0
> 更新时间：2026-03-23
> 适用场景：目标系统 通讯录部门管理 OpenAPI v3

---

## 模板概述

本模板提供部门 OpenAPI v3 的标准测试用例结构，包含：
- **正常场景**：创建、更新、删除部门完整流程
- **越权场景**：Token 越权（t-token 操作写接口）、租户越权
- **异常场景**：参数缺失、部门不存在等

---

## 用例一：创建部门-正常场景（u-token）

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | 创建部门-u-token 正常场景 |
| **用例编号** | DEPT_CREATE_001 |
| **优先级** | P0（核心场景） |
| **标签** | `department`, `create`, `normal` |

### 前置条件

1. 超管账号已获取，持有有效 u-token 和 t-token
2. 应用（如 doc）已完成 OAuth2 注册

### 测试步骤

| 步骤 | 操作 | 接口 | 期望结果 |
|-----|------|------|---------|
| 1 | 获取超管账号，实例化客户端 | - | 账号获取成功 |
| 2 | 【t-token】获取根部门 | `GET /openapi/v1/contacts/departments/roots` | 返回根部门列表 |
| 3 | 【u-token】获取根部门 | `GET /openapi/v1/contacts/departments/roots` | 返回根部门列表（含 can_choose 字段） |
| 4 | 【t-token】查询根部门详情 | `GET /openapi/v1/contacts/departments/{root_id}` | 返回根部门详情 |
| 5 | 【u-token】查询根部门详情 | `GET /openapi/v1/contacts/departments/{root_id}` | 返回根部门详情 |
| 6 | 【u-token】创建部门 | `POST /openapi/v1/contacts/departments` | 返回 200，含 department_id |
| 7 | 【u-token】查询新部门详情 | `GET /openapi/v1/contacts/departments/{new_id}` | 返回 200，部门信息正确 |

### 断言

```python
# 断言 1：创建部门成功，返回 department_id
new_department_id = rsp["content"]["data"]["department_id"]
assert new_department_id != ""

# 断言 2：查询部门详情，部门 ID 一致
cur_department_id = rsp["content"]["data"]["department"]["department_id"]
assert cur_department_id == new_department_id
```

### 清理数据

```python
# post_test 中删除部门
if self.new_department_id != "":
    rsp = self.super_user.delete_department_openapi_v3(department_id=self.new_department_id)
```

### 代码模板

```python
# -*- coding: utf-8 -*-
from libs.function.tools import timestamp
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase


class CreateDepartmentOpenapiV3NormalTest(ApiTestCaseBase):
    """
    创建部门-u-token 正常场景
    """
    owner = "your_name"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    new_department_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

    def run_test(self):
        self.start_step("【t-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3()
        self.logger_info(f"获取根部门{rsp}")

        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        self.start_step("【t-token】根据部门id查询部门详情")
        rsp = self.super_user.get_department_info_by_id_openapi_v3(department_id=root_department_id)
        self.logger_info(f"根据部门id查询部门详情{rsp}")

        self.start_step("【u-token】根据部门id查询部门详情")
        rsp = self.super_user.get_department_info_by_id_openapi_v3(
            headers=self.super_user.u_openapi_header, department_id=root_department_id)
        self.logger_info(f"根据部门id查询部门详情{rsp}")

        early_ctime = timestamp("MS")
        department_name = f"{self.__class__.__name__}__{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

        self.start_step(f"【u-token】根据部门id={self.new_department_id}查询部门详情")
        rsp = self.super_user.get_department_info_by_id_openapi_v3(
            headers=self.super_user.u_openapi_header, department_id=self.new_department_id)
        self.logger_info(f"根据部门id查询部门详情{rsp}")
        cur_department_id = rsp["content"]["data"]["department"]["department_id"]
        self.assert_(
            f"根据部门id={self.new_department_id}查询部门详情, 预期部门ID={self.new_department_id}",
            cur_department_id == self.new_department_id
        )

    def post_test(self):
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")
```

---

## 用例二：创建部门-Token 越权（t-token 创建）

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | 创建部门-t-token 越权 |
| **用例编号** | DEPT_CREATE_002 |
| **优先级** | P1（安全场景） |
| **标签** | `department`, `create`, `overpermission`, `token` |

### 测试步骤

| 步骤 | 操作 | 接口 | 期望结果 |
|-----|------|------|---------|
| 1 | 获取超管账号，实例化客户端 | - | 账号获取成功 |
| 2 | 获取根部门 ID | `GET /openapi/v1/contacts/departments/roots` | 成功 |
| 3 | 【t-token】创建部门 | `POST /openapi/v1/contacts/departments` | 返回 **403** |

### 断言

```python
# 断言：t-token 创建部门返回 403
rsp = self.super_user.create_department_openapi_v3(
    headers=self.super_user.openapi_header, **params, check_code=403)
```

---

## 用例三：创建部门-租户越权

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | 创建部门-租户越权（parent_id 为其他租户） |
| **用例编号** | DEPT_CREATE_003 |
| **优先级** | P1（安全场景） |
| **标签** | `department`, `create`, `overpermission`, `tenant` |

### 前置条件

1. 租户 A（doc 应用）超管账号
2. 租户 B（tenant_b 应用）超管账号

### 测试步骤

| 步骤 | 操作 | 期望结果 |
|-----|------|---------|
| 1 | 获取租户 A 超管账号 | 成功 |
| 2 | 获取租户 B 超管账号 | 成功 |
| 3 | 获取租户 A 根部门 ID | 成功 |
| 4 | 用租户 B 的 u-token，以租户 A 根部门为 parent_id 创建部门 | 返回 **400** |

### 代码模板

```python
def pre_test(self):
    self.start_step("获取租户A超管账号并实例化")
    self.super_acc_a = self.get_account_new(group_name="doc", role=1)
    cur_auth_type = ["cgi", "openapi", "u-openapi"]
    self.super_user_a = ApiClientBase(acc=self.super_acc_a, app="doc", auth_type=cur_auth_type)

    self.start_step("获取租户B超管账号并实例化")
    self.super_acc_b = self.get_account_new(group_name="tenant_b", role=1, app_type=2)
    self.super_user_b = ApiClientBase(acc=self.super_acc_b, app="tenant_b", auth_type=cur_auth_type)

def run_test(self):
    # 获取租户A根部门
    rsp = self.super_user_a.get_root_department_openapi_v3(headers=self.super_user_a.u_openapi_header)
    root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

    # 用租户B的u-token，以租户A根部门为parent_id创建部门，预期400
    params = {
        "department_name": f"test_dept_{timestamp('MS')}",
        "parent_id": root_department_id,
    }
    rsp = self.super_user_b.create_department_openapi_v3(**params, check_code=400)
    self.logger_info(f"创建部门{rsp}")
```

---

## 用例四：更新部门-正常场景（u-token）

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | 更新部门-u-token 正常场景 |
| **用例编号** | DEPT_UPDATE_001 |
| **优先级** | P0（核心场景） |
| **标签** | `department`, `update`, `normal` |

### 测试步骤

| 步骤 | 操作 | 接口 | 期望结果 |
|-----|------|------|---------|
| 1 | 获取超管账号，实例化客户端 | - | 成功 |
| 2 | 获取根部门 ID | `GET /openapi/v1/contacts/departments/roots` | 成功 |
| 3 | 【u-token】创建部门 | `POST /openapi/v1/contacts/departments` | 返回 department_id |
| 4 | 查询新部门详情 | `GET /openapi/v1/contacts/departments/{id}` | 确认创建成功 |
| 5 | 【u-token】更新部门名称 | `PATCH /openapi/v1/contacts/departments/{id}` | 返回 200 |
| 6 | 查询部门详情 | `GET /openapi/v1/contacts/departments/{id}` | 部门名称已更新 |

### 断言

```python
# 断言：部门名称已更新
cur_department_name = rsp["content"]["data"]["department"]["department_name"]
assert cur_department_name == new_department_name
```

### 代码模板

```python
def run_test(self):
    # ... 获取根部门、创建部门 ...

    new_department_name = f"{self.__class__.__name__}__{generate_random_string(5)}"
    params = {
        "department_name": new_department_name,
        "parent_id": root_department_id,
    }
    self.start_step("【u-token】更新部门")
    rsp = self.super_user.update_department_openapi_v3(
        headers=self.super_user.u_openapi_header,
        department_id=self.new_department_id,
        **params
    )
    self.logger_info(f"更新部门{rsp}")

    self.start_step("【u-token】根据部门id查询部门详情")
    rsp = self.super_user.get_department_info_by_id_openapi_v3(
        headers=self.super_user.u_openapi_header, department_id=self.new_department_id)
    cur_department_name = rsp["content"]["data"]["department"]["department_name"]
    self.assert_(
        f"验证部门名称已更新为{new_department_name}",
        cur_department_name == new_department_name
    )
```

---

## 用例五：更新部门-Token 越权（t-token 更新）

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | 更新部门-t-token 越权 |
| **用例编号** | DEPT_UPDATE_002 |
| **优先级** | P1（安全场景） |
| **标签** | `department`, `update`, `overpermission`, `token` |

### 测试步骤

| 步骤 | 操作 | 期望结果 |
|-----|------|---------|
| 1 | 创建测试部门 | 成功 |
| 2 | 【t-token】更新部门 | 返回 **403** |
| 3 | 查询部门详情 | 部门名称**未变更** |

### 断言

```python
# 断言1：t-token 更新返回 403
rsp = self.super_user.update_department_openapi_v3(
    headers=self.super_user.openapi_header,
    department_id=self.new_department_id,
    **params,
    check_code=403
)

# 断言2：部门名称未变更（仍为原名称）
cur_department_name = rsp["content"]["data"]["department"]["department_name"]
assert cur_department_name == original_department_name
```

---

## 用例六：删除部门-正常场景（u-token）

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | 删除部门-u-token 正常场景 |
| **用例编号** | DEPT_DELETE_001 |
| **优先级** | P0（核心场景） |
| **标签** | `department`, `delete`, `normal` |

### 测试步骤

| 步骤 | 操作 | 接口 | 期望结果 |
|-----|------|------|---------|
| 1 | 获取超管账号，实例化客户端 | - | 成功 |
| 2 | 获取根部门 ID | `GET /openapi/v1/contacts/departments/roots` | 成功 |
| 3 | 【u-token】创建部门 | `POST /openapi/v1/contacts/departments` | 返回 department_id |
| 4 | 查询新部门详情 | `GET /openapi/v1/contacts/departments/{id}` | 确认创建成功 |
| 5 | 【u-token】删除部门 | `DELETE /openapi/v1/contacts/departments/{id}` | 返回 200 |
| 6 | 查询部门详情（check_code=400） | `GET /openapi/v1/contacts/departments/{id}` | 返回 **400**，部门已不存在 |

### 断言

```python
# 断言：删除后查询返回 400
rsp = self.super_user.get_department_info_by_id_openapi_v3(
    headers=self.super_user.u_openapi_header,
    department_id=self.new_department_id,
    check_code=400
)
```

### 代码模板

```python
def run_test(self):
    # ... 获取根部门、创建部门 ...

    self.start_step("【u-token】删除部门")
    rsp = self.super_user.delete_department_openapi_v3(department_id=self.new_department_id)
    self.logger_info(f"删除部门{rsp}")

    self.start_step("【u-token】根据部门id查询部门详情（预期400）")
    rsp = self.super_user.get_department_info_by_id_openapi_v3(
        headers=self.super_user.u_openapi_header,
        department_id=self.new_department_id,
        check_code=400
    )
    self.logger_info(f"根据部门id查询部门详情{rsp}")

def post_test(self):
    pass  # 部门已在 run_test 中删除
```

---

## 用例七：删除部门-Token 越权（t-token 删除）

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | 删除部门-t-token 越权 |
| **用例编号** | DEPT_DELETE_002 |
| **优先级** | P1（安全场景） |
| **标签** | `department`, `delete`, `overpermission`, `token` |

### 测试步骤

| 步骤 | 操作 | 期望结果 |
|-----|------|---------|
| 1 | 创建测试部门 | 成功 |
| 2 | 【t-token】删除部门 | 返回 **403** |
| 3 | 查询部门详情 | 返回 200，部门**仍然存在** |

### 断言

```python
# 断言1：t-token 删除返回 403
rsp = self.super_user.delete_department_openapi_v3(
    headers=self.super_user.openapi_header,
    department_id=self.new_department_id,
    check_code=403
)

# 断言2：部门仍然存在
rsp = self.super_user.get_department_info_by_id_openapi_v3(
    headers=self.super_user.u_openapi_header,
    department_id=self.new_department_id,
    check_code=200
)
```

---

## 用例八：删除部门-租户越权

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | 删除部门-租户越权 |
| **用例编号** | DEPT_DELETE_003 |
| **优先级** | P1（安全场景） |
| **标签** | `department`, `delete`, `overpermission`, `tenant` |

### 测试步骤

| 步骤 | 操作 | 期望结果 |
|-----|------|---------|
| 1 | 获取租户 A 超管账号 | 成功 |
| 2 | 获取租户 B 超管账号 | 成功 |
| 3 | 租户 A 创建测试部门 | 成功 |
| 4 | 用租户 B 的 u-token 删除租户 A 的部门 | 返回 **400** |
| 5 | 查询租户 A 的部门详情 | 返回 200，部门**仍然存在** |

---

## 用例九：搜索部门-正常场景

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | 搜索部门-正常场景 |
| **用例编号** | DEPT_SEARCH_001 |
| **优先级** | P0（核心场景） |
| **标签** | `department`, `search`, `normal` |

### 测试步骤

| 步骤 | 操作 | 接口 | 期望结果 |
|-----|------|------|---------|
| 1 | 获取账号，实例化客户端 | - | 成功 |
| 2 | 创建测试部门 | `POST /openapi/v1/contacts/departments` | 成功 |
| 3 | 搜索部门（query=部门名称） | `GET /openapi/v1/contacts/departments/search` | 返回 200，含匹配部门 |

### 断言

```python
# 断言：搜索结果包含 department_id 和 department_name 字段
content = rsp["content"]
assert content["code"] == 0
departments = content["data"].get("departments", [])
if len(departments) > 0:
    assert "department_id" in departments[0]
    assert "department_name" in departments[0]
```

---

## 用例十：搜索部门-必填参数缺失

### 基本信息

| 字段 | 内容 |
|-----|------|
| **用例名称** | 搜索部门-query 参数缺失 |
| **用例编号** | DEPT_SEARCH_002 |
| **优先级** | P1（异常场景） |
| **标签** | `department`, `search`, `error` |

### 测试步骤

| 步骤 | 操作 | 期望结果 |
|-----|------|---------|
| 1 | 不传 query 参数调用搜索接口 | 返回 **400** |

### 断言

```python
rsp = self.client.search_departments_v3_api(
    headers=self.client.u_header,
    data_size=10,
    check_code=400
)
assert rsp["content"]["code"] != 0
```

---

## 附录：用例命名规范

| 场景类型 | 命名格式 | 示例 |
|---------|---------|------|
| 正常场景 | `{操作}DepartmentOpenapiV3{序号}Test` | `CreateDepartmentOpenapiV301Test` |
| 越权场景（Token） | `{操作}DepartmentOpenapiV3{序号}Test` | `CreateDepartmentOpenapiV302Test` |
| 越权场景（租户） | `{操作}DepartmentOpenapiV3{序号}Test` | `CreateDepartmentOpenapiV303Test` |
| 权限场景 | `{操作}DepartmentOpenapiV3{序号}Test` | `CreateDepartmentOpenapiV304Test` |

## 附录：常用断言模式

```python
# 断言部门 ID 一致
self.assert_(
    f"根据部门id={self.new_department_id}查询部门详情, 预期部门ID={self.new_department_id}",
    cur_department_id == self.new_department_id
)

# 断言部门名称一致
self.assert_(
    f"根据部门id查询部门详情, 预期部门名称为{expected_name}",
    cur_department_name == expected_name
)

# 断言 code 为 0
self.assert_equal("验证code为0", content["code"], 0)

# 断言 code 不为 0
self.assert_equal("验证code不为0", content["code"] != 0, True)
```
