# 部门 OpenAPI v3 规则文档

> 模板版本：v1.0
> 更新时间：2026-03-23
> 适用场景：目标系统 通讯录部门管理 OpenAPI v3

---

## 一、鉴权说明

### 1.1 Token 类型

| Token 类型 | 说明 | 获取方式 |
|-----------|------|---------|
| **t-token** | 应用级 Token（tenant token） | 通过 `client_id` + `client_secret` 获取 |
| **u-token** | 用户级 Token（user token） | 用户登录后通过 OAuth2 授权码流程获取 |

### 1.2 鉴权规则

| 操作 | t-token | u-token | 说明 |
|------|---------|---------|------|
| 获取根部门 | ✅ 支持 | ✅ 支持 | 两种 token 均可 |
| 查询部门详情 | ✅ 支持 | ✅ 支持 | 两种 token 均可 |
| 获取直属子部门 | ✅ 支持 | ✅ 支持 | 两种 token 均可 |
| 获取所有子部门 | ✅ 支持 | ✅ 支持 | 两种 token 均可 |
| 查询部门直属用户 | ✅ 支持 | ✅ 支持 | 两种 token 均可 |
| 搜索部门 | ✅ 支持 | ✅ 支持 | 两种 token 均可 |
| 批量查询部门 | ✅ 支持 | ✅ 支持 | 两种 token 均可 |
| **创建部门** | ❌ 返回 403 | ✅ 支持 | **仅 u-token** |
| **更新部门** | ❌ 返回 403 | ✅ 支持 | **仅 u-token** |
| **删除部门** | ❌ 返回 403 | ✅ 支持 | **仅 u-token** |

> ⚠️ **重要**：创建、更新、删除部门操作**只能使用 u-token**，使用 t-token 会返回 403。

---

## 二、API 接口说明

### 2.1 获取根部门

```
GET /openapi/v1/contacts/departments/roots
```

**请求参数**：无必填参数

**响应示例**：
```json
{
    "code": 0,
    "msg": "ok",
    "trace_id": "xxx",
    "data": {
        "roots": [
            {
                "department_id": "1230758941881803005",
                "department_name": "企业名称",
                "can_choose": true
            }
        ]
    }
}
```

**说明**：
- t-token 响应中不含 `can_choose` 字段
- u-token 响应中含 `can_choose` 字段

---

### 2.2 查询部门详情

```
GET /openapi/v1/contacts/departments/{department_id}
```

**路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|-----|------|------|------|
| `department_id` | string | ✅ | 部门 ID |

**响应示例**：
```json
{
    "code": 0,
    "msg": "ok",
    "data": {
        "department": {
            "department_id": "1427607013382987911",
            "department_name": "测试部门名称",
            "department_parent_id": "1230758941881803005"
        }
    }
}
```

**异常情况**：
- 部门不存在：返回 400
- 查询其他租户部门：返回 400

---

### 2.3 获取直属子部门（游标分页）

```
GET /openapi/v1/contacts/departments/{department_id}/direct_children
```

**路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|-----|------|------|------|
| `department_id` | string | ✅ | 父部门 ID |

**查询参数**：

| 参数 | 类型 | 必填 | 说明 |
|-----|------|------|------|
| `page_size` | int | ❌ | 每页数量 |
| `page_token` | string | ❌ | 游标分页 token |

---

### 2.4 获取所有子部门（递归，游标分页）

```
GET /openapi/v1/contacts/departments/{department_id}/recurve_children
```

**路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|-----|------|------|------|
| `department_id` | string | ✅ | 父部门 ID |

---

### 2.5 查询部门直属用户（游标分页）

```
GET /openapi/v1/contacts/departments/{department_id}/direct_users
```

**路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|-----|------|------|------|
| `department_id` | string | ✅ | 部门 ID |

**查询参数**：

| 参数 | 类型 | 必填 | 说明 |
|-----|------|------|------|
| `page_size` | int | ❌ | 每页数量 |
| `page_token` | string | ❌ | 游标分页 token |

---

### 2.6 搜索部门

```
GET /openapi/v1/contacts/departments/search
```

**查询参数**：

| 参数 | 类型 | 必填 | 说明 |
|-----|------|------|------|
| `query` | string | ✅ | 搜索关键词（模糊匹配部门名称） |
| `data_size` | int | ❌ | 返回数量，默认 10，最大 100 |

**响应示例**：
```json
{
    "code": 0,
    "msg": "ok",
    "data": {
        "departments": [
            {
                "department_id": "xxx",
                "department_name": "xxx"
            }
        ]
    }
}
```

**异常情况**：
- 不传 `query` 参数：返回 400

---

### 2.7 批量查询部门

```
POST /openapi/v1/contacts/departments/batch_get
```

**请求体**：
```json
{
    "department_ids": ["dept_id_1", "dept_id_2"],
    "need_manager_union_ids": true
}
```

| 参数 | 类型 | 必填 | 说明 |
|-----|------|------|------|
| `department_ids` | array | ✅ | 部门 ID 列表 |
| `need_manager_union_ids` | bool | ❌ | 是否返回部门负责人 union_id，默认 true |

---

### 2.8 创建部门

```
POST /openapi/v1/contacts/departments
```

**鉴权**：仅支持 **u-token**

**请求体**：
```json
{
    "department_name": "部门名称",
    "parent_id": "父部门ID",
    "managers": ["union_id_1"],
    "alias_id": "自定义ID",
    "department_id": "指定部门ID（仅私有化有效）"
}
```

| 参数 | 类型 | 必填 | 说明 |
|-----|------|------|------|
| `department_name` | string | ✅ | 部门名称 |
| `parent_id` | string | ✅ | 父部门 ID |
| `managers` | array | ❌ | 部门负责人 union_id 列表 |
| `alias_id` | string | ❌ | 租户自定义 ID（对应应用侧 corp id） |
| `department_id` | string | ❌ | 指定部门 ID（仅私有化环境有效） |

**响应示例**：
```json
{
    "code": 0,
    "msg": "ok",
    "data": {
        "department_id": "1427607013382987911"
    }
}
```

**异常情况**：
- 使用 t-token：返回 403
- `parent_id` 为其他租户的部门 ID：返回 400

---

### 2.9 更新部门

```
PATCH /openapi/v1/contacts/departments/{department_id}
```

**鉴权**：仅支持 **u-token**

**路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|-----|------|------|------|
| `department_id` | string | ✅ | 要更新的部门 ID |

**请求体**（同创建部门，支持部分更新）：
```json
{
    "department_name": "新部门名称",
    "parent_id": "父部门ID",
    "managers": ["union_id_1"]
}
```

**异常情况**：
- 使用 t-token：返回 403
- 更新其他租户的部门：返回 403
- 无权限用户操作：返回 403

---

### 2.10 删除部门

```
DELETE /openapi/v1/contacts/departments/{department_id}
```

**鉴权**：仅支持 **u-token**

**路径参数**：

| 参数 | 类型 | 必填 | 说明 |
|-----|------|------|------|
| `department_id` | string | ✅ | 要删除的部门 ID |

**响应示例**：
```json
{
    "code": 0,
    "msg": "ok",
    "data": null
}
```

**异常情况**：
- 使用 t-token：返回 403
- 删除其他租户的部门：返回 400
- 无权限用户操作：返回 403
- 删除后查询该部门：返回 400

---

## 三、部门操作标准步骤

### 3.1 创建部门标准步骤

```
步骤 1：获取超管账号并实例化（u-token + t-token）
步骤 2：【t-token】获取根部门 → 获取 root_department_id
步骤 3：【u-token】获取根部门 → 确认根部门信息
步骤 4：【t-token】根据部门 id 查询部门详情 → 确认根部门详情
步骤 5：【u-token】根据部门 id 查询部门详情 → 确认根部门详情
步骤 6：【u-token】创建部门（department_name + parent_id）→ 获取 new_department_id
步骤 7：【u-token】根据部门 id 查询部门详情 → 断言部门 ID 一致
步骤 8：【u-token】删除部门（清理数据）
```

### 3.2 更新部门标准步骤

```
步骤 1：获取超管账号并实例化
步骤 2：获取根部门 → 获取 root_department_id
步骤 3：查询根部门详情
步骤 4：【u-token】创建部门 → 获取 new_department_id
步骤 5：查询新部门详情 → 确认创建成功
步骤 6：【u-token】更新部门（新 department_name）
步骤 7：查询部门详情 → 断言部门名称已更新
步骤 8：【u-token】删除部门（清理数据）
```

### 3.3 删除部门标准步骤

```
步骤 1：获取超管账号并实例化
步骤 2：获取根部门 → 获取 root_department_id
步骤 3：查询根部门详情
步骤 4：【u-token】创建部门 → 获取 new_department_id
步骤 5：查询新部门详情 → 确认创建成功
步骤 6：【u-token】删除部门
步骤 7：查询部门详情（check_code=400）→ 断言部门已不存在
```

---

## 四、越权场景规则

### 4.1 Token 越权

| 场景 | 操作 | 预期结果 |
|------|------|---------|
| 使用 t-token 创建部门 | `POST /openapi/v1/contacts/departments` | 返回 **403** |
| 使用 t-token 更新部门 | `PATCH /openapi/v1/contacts/departments/{id}` | 返回 **403** |
| 使用 t-token 删除部门 | `DELETE /openapi/v1/contacts/departments/{id}` | 返回 **403** |

### 4.2 租户越权

| 场景 | 操作 | 预期结果 |
|------|------|---------|
| 用租户 B 的 u-token 创建部门，parent_id 为租户 A 的部门 | 创建部门 | 返回 **400** |
| 用租户 B 的 u-token 更新租户 A 的部门 | 更新部门 | 返回 **403** |
| 用租户 B 的 u-token 删除租户 A 的部门 | 删除部门 | 返回 **400** |

### 4.3 用户权限越权

| 场景 | 操作 | 预期结果 |
|------|------|---------|
| 无管理权限的普通用户删除部门 | 删除部门 | 返回 **403** |
| 无管理权限的普通用户更新部门 | 更新部门 | 返回 **403** |

---

## 五、接口方法对应关系

| 操作 | 接口方法名 | 文件位置 |
|------|-----------|---------|
| 获取根部门 | `get_root_department_openapi_v3` | `libs/interfaces/api_function/openapi_function/contacts_departments.py` |
| 查询部门详情 | `get_department_info_by_id_openapi_v3` | 同上 |
| 获取直属子部门 | `get_direct_sub_department_openapi_v3` | 同上 |
| 获取所有子部门 | `get_sub_department_openapi_v3` | 同上 |
| 查询部门直属用户 | `get_direct_users_by_dept_id_openapi_v3` | 同上 |
| 搜索部门 | `search_departments_v3_api` | 同上 |
| 批量查询部门 | `batch_get_departments_openapi_v3` | 同上 |
| 创建部门 | `create_department_openapi_v3` | 同上 |
| 更新部门 | `update_department_openapi_v3` | 同上 |
| 删除部门 | `delete_department_openapi_v3` | 同上 |

---

## 六、账号初始化说明

### 6.1 标准账号初始化

```python
# 获取超管账号（role=1 表示超管）
self.super_acc = self.get_account_new(group_name="doc", role=1)

# 初始化客户端（同时支持 cgi、openapi t-token、openapi u-token）
cur_auth_type = ["cgi", "openapi", "u-openapi"]
self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)

# 获取账号信息
self.account_id = self.super_acc[2]    # 租户 ID
self.admin_user_id = self.super_acc[3]  # 用户 ID
```

### 6.2 Token Header 说明

| 属性 | 说明 |
|-----|------|
| `self.super_user.openapi_header` | t-token 请求头 |
| `self.super_user.u_openapi_header` | u-token 请求头 |

### 6.3 跨租户测试账号初始化

```python
# 租户 A（doc 应用）
self.super_acc_a = self.get_account_new(group_name="doc", role=1)
self.super_user_a = ApiClientBase(acc=self.super_acc_a, app="doc", auth_type=cur_auth_type)

# 租户 B（tenant_b 应用，app_type=2）
self.super_acc_b = self.get_account_new(group_name="tenant_b", role=1, app_type=2)
self.super_user_b = ApiClientBase(acc=self.super_acc_b, app="tenant_b", auth_type=cur_auth_type)
```
