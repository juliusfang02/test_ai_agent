# 企业联系人 OpenAPI 规则文档

> 基于企业联系人相关测试用例整理，描述企业联系人的完整操作规则与约束。

---

## 一、基本概念

企业联系人（Account Contact）是企业在 目标系统 系统中配置的外部联系人信息，用于企业通讯录管理。企业联系人不是企业成员，而是企业对外维护的联系人数据。

### 1.1 企业联系人字段说明

| 字段 | 类型 | 是否必须 | 说明 |
|------|------|---------|------|
| `alias_contact_id` | string | **必须** | 企业自定义的联系人外部 ID，同一企业内唯一 |
| `name` | string | **必须** | 联系人姓名，同一企业内允许重名 |
| `mobile` | string | 非必须 | 联系人手机号，可为空字符串 |
| `email` | string | 非必须 | 联系人邮箱，可为空字符串 |
| `account_contact_id` | string | 系统生成 | 系统分配的联系人唯一 ID，创建后返回 |

### 1.2 鉴权方式

| 操作 | 鉴权类型 | Header 说明 |
|------|---------|------------|
| 创建企业联系人 | **u-token**（用户级别） | 使用 `u_openapi_header` |
| 修改企业联系人 | **u-token**（用户级别） | 使用 `u_openapi_header` |
| 删除企业联系人 | **u-token**（用户级别） | 使用 `u_openapi_header` |
| 查询企业联系人 | **t-token**（租户级别） | 使用 `openapi_header` |

> ⚠️ **重要**：创建、修改、删除操作必须使用 u-token（用户级别 token），查询操作使用 t-token（租户级别 token）。

---

## 二、数量限制

### 2.1 企业联系人上限

**一个租户的企业联系人上限为 30 人。**

- 超过 30 人时，创建接口将返回错误
- 单次批量创建请求上限为 30 条

---

## 三、接口说明

### 3.1 创建企业联系人

- **接口**：`POST /openapi/v2/accounts/contacts`
- **鉴权**：u-token
- **方法**：`batch_create_account_contact_api` / `create_account_api`

**请求体**：
```json
{
    "account_contacts": [
        {
            "alias_contact_id": "your_alias_id",
            "name": "联系人姓名",
            "mobile": "13800138000",
            "email": "contact@example.com"
        }
    ]
}
```

**响应体**：
```json
{
    "code": 0,
    "msg": "ok",
    "data": {
        "account_contacts": [
            {
                "account_contact_id": "1427595325324919294",
                "name": "联系人姓名",
                "email": "contact@example.com",
                "mobile": "",
                "alias_contact_id": "your_alias_id"
            }
        ]
    }
}
```

**约束规则**：
- `alias_contact_id` 在同一企业内必须唯一，重复创建返回 `code=10373`
- `name` 允许重复（同名联系人可以创建成功）
- `mobile` 和 `email` 均可为空字符串
- 单次请求上限 30 条

### 3.2 查询企业联系人

- **接口**：`GET /openapi/v2/accounts/contacts`
- **鉴权**：t-token
- **方法**：`get_account_contacts_api` / `get_contacts_by_account_contact_id`

**请求参数**：

| 参数 | 类型 | 是否必须 | 说明 |
|------|------|---------|------|
| `account_contact_id` | string | 非必须 | 企业联系人 ID，不传则查询全部 |

**响应体**：
```json
{
    "code": 0,
    "msg": "ok",
    "data": {
        "account_contacts": [
            {
                "account_contact_id": "1427595325324919294",
                "name": "联系人姓名",
                "email": "contact@example.com",
                "mobile": "",
                "alias_contact_id": "your_alias_id"
            }
        ]
    }
}
```

**查询规则**：
- 不传 `account_contact_id` 时，返回该企业下所有联系人
- 传入 `account_contact_id` 时，返回指定联系人信息
- 查询不存在或已删除的联系人时，返回空列表（`account_contacts: []`），不报错

### 3.3 修改企业联系人

- **接口**：`PATCH /openapi/v2/accounts/contacts/{account_contact_id}`
- **鉴权**：u-token
- **方法**：`update_account_contact_api` / `modify_account_api`

**请求体**：
```json
{
    "name": "新姓名",
    "mobile": "13900139000",
    "email": "new_email@example.com"
}
```

**约束规则**：
- `name`、`mobile`、`email` 均为非必须字段，可选择性更新
- `email` 传空字符串时，邮箱字段**不会被清空**（保留原值）
- `mobile` 传空字符串时，手机号字段会被清空
- 修改后需等待约 5 秒数据同步，再查询验证

### 3.4 删除企业联系人

- **接口**：`DELETE /openapi/v2/accounts/contacts`
- **鉴权**：u-token
- **方法**：`delete_account_contact_api` / `delete_account_api`

**请求体**：
```json
{
    "account_contact_ids": ["1427595325324919294", "1427595325324919295"]
}
```

**约束规则**：
- 支持批量删除，传入 `account_contact_ids` 列表
- 删除已删除的联系人，接口返回成功（幂等操作）
- 删除后查询该联系人，返回空列表

---

## 四、操作步骤

### 4.1 标准操作流程

企业联系人的完整操作步骤如下：

```
步骤1: 获取超管账号并实例化
步骤2: 创建企业联系人（u-token）
步骤3: 查询企业联系人（t-token）验证创建成功
步骤4: 修改企业联系人（u-token）
步骤5: 查询企业联系人（t-token）验证修改成功
步骤6: 删除企业联系人（u-token）
步骤7: 查询企业联系人（t-token）验证删除成功
```

### 4.2 账号初始化

```python
from libs.interfaces.api_base import ApiClientBase, ApiTestCaseBase

# 获取超管账号（role=1）
super_acc = self.get_account_new(group_name="permissions", group_index=0, role=1)
super_user = ApiClientBase(
    acc=super_acc,
    app="meeting",
    auth_type=["cgi", "internal", "openapi", "u-openapi"]
)
```

### 4.3 创建企业联系人

```python
from libs.function.tools import generate_random_string, get_random_email

alias_contact_id = generate_random_string(10)
params = {
    "account_contacts": [{
        "alias_contact_id": alias_contact_id,
        "name": generate_random_string(10),
        "mobile": "",
        "email": get_random_email()
    }]
}
rsp = super_user.create_account_api(headers=super_user.u_openapi_header, **params)
data = rsp["content"]["data"]
account_contact_id = data["account_contacts"][0]["account_contact_id"]
```

### 4.4 查询企业联系人

```python
# 查询指定联系人
rsp = super_user.get_contacts_by_account_contact_id(
    account_contact_id=account_contact_id
)
account_contacts = rsp["content"]["data"]["account_contacts"]

# 查询全部联系人（不传 account_contact_id）
rsp = super_user.get_account_contacts_api()
account_contacts = rsp["content"]["data"]["account_contacts"]
```

### 4.5 修改企业联系人

```python
import time

params = {
    "name": "新姓名",
    "mobile": "",
    "email": get_random_email()
}
rsp = super_user.modify_account_api(
    account_contact_id=account_contact_id,
    **params
)
time.sleep(5)  # 等待数据同步
```

### 4.6 删除企业联系人

```python
params = {
    "account_contact_ids": [account_contact_id]
}
rsp = super_user.delete_account_api(
    headers=super_user.u_openapi_header,
    **params
)
```

---

## 五、业务规则汇总

### 5.1 创建规则

| 规则 | 说明 | 错误码 |
|------|------|--------|
| `alias_contact_id` 唯一性 | 同一企业内 `alias_contact_id` 不能重复 | `10373` |
| `name` 允许重复 | 同名联系人可以创建成功 | - |
| 手机号和邮箱可为空 | `mobile` 和 `email` 均可传空字符串 | - |
| 数量上限 | 单个租户最多 30 个企业联系人 | - |
| 单次请求上限 | 单次批量创建最多 30 条 | - |

### 5.2 修改规则

| 规则 | 说明 |
|------|------|
| 邮箱不可清空 | `email` 传空字符串时，邮箱字段保留原值 |
| 手机号可清空 | `mobile` 传空字符串时，手机号字段被清空 |
| 数据同步延迟 | 修改后需等待约 5 秒，再查询验证 |

### 5.3 删除规则

| 规则 | 说明 |
|------|------|
| 幂等删除 | 删除已删除的联系人，接口返回成功 |
| 批量删除 | 支持一次删除多个联系人 |

### 5.4 查询规则

| 规则 | 说明 |
|------|------|
| 查询不存在的联系人 | 返回空列表，不报错 |
| 跨租户查询隔离 | 只能查询本企业的联系人，查询其他企业联系人返回空列表 |

---

## 六、越权验证规则

### 6.1 创建越权

| 越权场景 | 测试方式 | 预期结果 |
|---------|---------|---------|
| 无 token | `Authorization: ""` | 返回 `401` |
| 替换 token（使用其他租户 token） | 使用租户 B 的 token 创建租户 A 的联系人 | 返回 `401` |

### 6.2 查询越权

| 越权场景 | 测试方式 | 预期结果 |
|---------|---------|---------|
| 无 token | `Authorization: ""` | 返回 `401` |
| 替换租户 ID | 使用租户 B 的 token 查询租户 A 的联系人 | 返回 `200`，但 `account_contacts` 为空列表 |
| 替换 token | 使用租户 B 的 token 查询租户 A 的联系人 | 返回 `200`，但 `account_contacts` 为空列表 |

### 6.3 修改越权

| 越权场景 | 测试方式 | 预期结果 |
|---------|---------|---------|
| 无 token | `Authorization: ""` | 返回 `401` |
| 替换 token（使用其他租户 token） | 使用租户 B 的 token 修改租户 A 的联系人 | 返回 `401` |
| 替换 contact_id | 使用租户 B 的 token 修改租户 A 的 contact_id | 返回 `200`（但实际不影响租户 A 的数据） |

### 6.4 删除越权

| 越权场景 | 测试方式 | 预期结果 |
|---------|---------|---------|
| 无 token | `Authorization: ""` | 返回 `401` |
| 替换 token（使用其他租户 token） | 使用租户 B 的 token 删除租户 A 的联系人 | 返回 `401` |

---

## 七、完整流程图

```mermaid
sequenceDiagram
    participant Admin as 超管
    participant System as 目标系统系统

    Admin->>System: 1. 创建企业联系人 POST /openapi/v2/accounts/contacts (u-token)
    System-->>Admin: 返回 account_contact_id

    Admin->>System: 2. 查询企业联系人 GET /openapi/v2/accounts/contacts (t-token)
    System-->>Admin: 返回联系人列表

    Admin->>System: 3. 修改企业联系人 PATCH /openapi/v2/accounts/contacts/{id} (u-token)
    System-->>Admin: 返回 200

    Note over Admin,System: 等待约 5 秒数据同步

    Admin->>System: 4. 查询企业联系人 GET /openapi/v2/accounts/contacts (t-token)
    System-->>Admin: 返回更新后的联系人信息

    Admin->>System: 5. 删除企业联系人 DELETE /openapi/v2/accounts/contacts (u-token)
    System-->>Admin: 返回 200

    Admin->>System: 6. 查询企业联系人 GET /openapi/v2/accounts/contacts (t-token)
    System-->>Admin: 返回空列表（联系人已删除）
```

---

## 八、推荐模板

参考 `contacts_of_account.md` 企业联系人 OpenAPI 用例模板，该模板包含：

- **CreateAccountAPITest**：正常场景 - 创建企业联系人并查询验证
- **CreateAccountWithAliasIDAPITest**：创建相同 alias_id 的联系人，预期返回 `10373`
- **CreateAccountWithSameNameAPITest**：创建同名联系人，预期创建成功
- **CreateAccountWithoutPhoneAndEmailAPITest**：创建无手机号和邮箱的联系人
- **ModifyAccountAPITest**：修改企业联系人并验证修改结果
- **ModifyAccountWithoutPhoneAndEmailAPITest**：修改联系人，邮箱传空不清空
- **DeleteAccountAPITest**：删除企业联系人并验证删除结果
- **DeleteAccountDeletedAPITest**：删除已删除的联系人（幂等验证）

### 关键接口汇总

| 接口方法 | HTTP 方法 | 路径 | 鉴权 | 功能 |
|---------|---------|------|------|------|
| `batch_create_account_contact_api` / `create_account_api` | POST | `/openapi/v2/accounts/contacts` | u-token | 创建企业联系人 |
| `get_account_contacts_api` / `get_contacts_by_account_contact_id` | GET | `/openapi/v2/accounts/contacts` | t-token | 查询企业联系人 |
| `update_account_contact_api` / `modify_account_api` | PATCH | `/openapi/v2/accounts/contacts/{id}` | u-token | 修改企业联系人 |
| `delete_account_contact_api` / `delete_account_api` | DELETE | `/openapi/v2/accounts/contacts` | u-token | 删除企业联系人 |

### 注意事项

1. **鉴权区分**：创建/修改/删除使用 u-token，查询使用 t-token
2. **数量上限**：单个租户最多 30 个企业联系人
3. **alias_contact_id 唯一性**：同一企业内不能重复，重复创建返回 `10373`
4. **邮箱不可清空**：修改时传空字符串不会清空邮箱字段
5. **修改后需等待同步**：修改后需等待约 5 秒再查询验证
6. **删除幂等**：重复删除同一联系人，接口返回成功
7. **跨租户隔离**：查询只返回本企业联系人，不会返回其他企业数据
