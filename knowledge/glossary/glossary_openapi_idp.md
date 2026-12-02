# OpenAPI_IDP - 接口术语集

> **模块说明**：OpenAPI IDP（身份提供商）相关接口，包括IDP配置、身份源管理等
> **生成时间**：2026-04-03 14:59:09
> **接口总数**：16
> **来源文件**：3 个接口文件

---

## 接口术语列表

| 术语（功能描述） | 接口方法名 | HTTP方法 | 接口路径 | 来源文件 |
|----------------|-----------|---------|---------|---------|
| 获取当前支持的认证源列表 | `list_idp_meta_api_v1` | GET | `/openapi/v1/idpMeta` | idp.py |
| 获取当前支持某个认证源详情 | `get_idp_meta_api_v1` | GET | `/openapi/v1/idps` | idp.py |
| 创建认证源 | `create_identity_provider_api_v1` | POST | `/openapi/v1/idps` | idp.py |
| 删除认证源 | `delete_identity_provider_api_v1` | DELETE | `/openapi/v1/idps` | idp.py |
| 获取已配置的认证源列表 | `list_identity_providers_api_v1` | GET | `/openapi/v1/idps` | idp.py |
| 获取认证源详情 | `get_identity_providers_api_v1` | GET | - | idp.py |
| 更新认证源 | `update_identity_providers_api_v1` | - | - | idp.py |
| 启用认证源 | `enable_identity_providers_api_v1` | POST | - | idp.py |
| 禁用认证源 | `disable_identity_providers_api_v1` | POST | - | idp.py |
| 创建数据源 | `create_id_source_instance_api_v1` | POST | `/openapi/v1/idSrcInstances` | ids.py |
| 更新数据源配置 | `update_id_source_instance_api_v1` | - | - | ids.py |
| 删除数据源 | `delete_id_source_instance_api_v1` | DELETE | - | ids.py |
| 获取根部门信息 | `list_roots_api_v1` | GET | `/openapi/v1/roots` | other.py |
| 列出当前用户拥有的菜单列表 | `list_self_ui_components_api_v1` | GET | `/openapi/v1/uiComponents:listSelfUiComponents` | other.py |
| 查询当前租户配额和配额使用详情 | `list_quotas_api_v1` | GET | `/openapi/v1/quotas` | other.py |
| 租户切换列表 | `list_accounts_api_v1` | GET | `/openapi/v1/accounts` | other.py |

---

## 接口路径速查

| 接口路径 | HTTP方法 | 功能描述 | 接口方法名 |
|---------|---------|---------|-----------|
| `/openapi/v1/accounts` | GET | 租户切换列表 | `list_accounts_api_v1` |
| `/openapi/v1/idSrcInstances` | POST | 创建数据源 | `create_id_source_instance_api_v1` |
| `/openapi/v1/idpMeta` | GET | 获取当前支持的认证源列表 | `list_idp_meta_api_v1` |
| `/openapi/v1/idps` | GET | 获取当前支持某个认证源详情 | `get_idp_meta_api_v1` |
| `/openapi/v1/idps` | POST | 创建认证源 | `create_identity_provider_api_v1` |
| `/openapi/v1/idps` | DELETE | 删除认证源 | `delete_identity_provider_api_v1` |
| `/openapi/v1/idps` | GET | 获取已配置的认证源列表 | `list_identity_providers_api_v1` |
| `/openapi/v1/quotas` | GET | 查询当前租户配额和配额使用详情 | `list_quotas_api_v1` |
| `/openapi/v1/roots` | GET | 获取根部门信息 | `list_roots_api_v1` |
| `/openapi/v1/uiComponents:listSelfUiComponents` | GET | 列出当前用户拥有的菜单列表 | `list_self_ui_components_api_v1` |

---

## 来源文件

- ✅ `libs/interfaces/api_function/openapi_function/openapi_v1/idp.py`
- ✅ `libs/interfaces/api_function/openapi_function/openapi_v1/ids.py`
- ✅ `libs/interfaces/api_function/openapi_function/openapi_v1/other.py`
