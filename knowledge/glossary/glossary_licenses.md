# 许可证管理 - 接口术语集

> **模块说明**：许可证（License）管理相关接口，包括许可证查询、分配、回收等
> **生成时间**：2026-04-03 14:59:09
> **接口总数**：31
> **来源文件**：3 个接口文件

---

## 接口术语列表

| 术语（功能描述） | 接口方法名 | HTTP方法 | 接口路径 | 来源文件 |
|----------------|-----------|---------|---------|---------|
| 批量给用户分配指定feature | `set_license_to_user` | POST | `/admin/v2/license/access/users` | license.py |
| 应用许可管理列表 | `list_licenses_v2` | GET | `/admin/v2/license/appLicenses` | license.py |
| 获取租户下可分配license信息 | `get_usable_app_licenses` | GET | - | license.py |
| 查询指定应用许可信息 | `list_licenses_by_app_v2` | GET | `/admin/v2/license/access/users` | license.py |
| 查询已分配license用户信息 | `list_access_users_v2` | GET | `/admin/v2/license/access/users` | license.py |
| 批量给用户分配指定feature | `create_access_users_v2` | POST | `/admin/v2/license/access/users` | license.py |
| 批量删除用户的license | `delete_access_users_v2` | DELETE | `/admin/v2/license/access/users` | license.py |
| 获取指定feature下的指定部门的用户license分配信息 | `list_users_v2` | GET | `/admin/v2/license/users` | license.py |
| 模糊搜索指定feature下的用户的license分配信息 | `search_users_v2` | GET | `/admin/v2/license/users:search` | license.py |
| 资源转移转移给指定用户的模糊查询 | `search_user_has_license_by_keyword` | GET | `/admin/v2/users/search_with_license` | license.py |
| 创建license分配规则 | `create_license_assign_rule_v2` | POST | `/admin/v2/license/rules` | license.py |
| 删除指定feature的license分配规则 | `delete_license_assign_rule_v2` | DELETE | `/admin/v2/license/rules` | license.py |
| 查询指定feature的所有license分配规则 | `get_license_assign_rule_v2` | GET | `/admin/v2/license/rules` | license.py |
| 查询指定feature不可选的部门信息 | `get_license_assign_rule_exclusive_unit_v2` | GET | `/admin/v2/license/rules/exclusiveUnits` | license.py |
| 游标查询指定特性下的许可分配列表 | `find_by_cursor_for_license_v2` | POST | `/admin/v2/license/access/users/find_by_cursor` | license.py |
| 激活license的状态 | `enable_license_v2` | POST | - | license.py |
| 冻结license的状态 | `disable_license_v2` | POST | `/api/v1/apps/visibility` | license.py |
| 分配许可 | `set_visibility` | POST | `/api/v1/apps/visibility` | license.py |
| 分配许可 | `remove_visibility` | POST | `/api/v1/apps/visibility/delete` | license.py |
| 获取企业许可信息 | `get_licenses_info_of_account_api` | GET | - | licenses.py |
| [开放平台license]查询指定用户的license信息-API | `get_user_licenses_api` | GET | - | licenses.py |
| [开放平台license]分页查询某一feature下的用户信息-API | `page_query_account_users_by_feature_api` | GET | `/openapi/v2/licenses/users/find_by_feature` | licenses.py |
| [开放平台license]通过accountId和AppId查询企业下当前的license分配信息-API | `get_account_feature_quota_api` | GET | `/openapi/v2/licenses/account` | licenses.py |
| [开放平台license]更新企业当前版本下的feature的quota信息-API | `update_plan_quota_api` | PATCH | `/openapi/v2/licenses/plan` | licenses.py |
| [开放平台license]变更企业当前的license版本-API | `upgrade_plan_api` | POST | `/openapi/v2/licenses/plan` | licenses.py |
| [开放平台license]分配license的确认应答-API | `batch_update_license_access_status_api` | POST | `/openapi/v2/licenses/access/status` | licenses.py |
| 批量给用户分配指定特性的应用许可 | `dispatch_licenses_api` | POST | `/openapi/v2/licenses/dispatch` | licenses.py |
| 创建目标系统企业配置项的版本信息 | `upgrade_version_api` | POST | `/openapi/v2/licenses/account/version/upgrade` | licenses.py |
| 查询企业下所有/指定 企业配置项的版本信息 | `query_licenses_version_info_api` | POST | `/openapi/v2/licenses/account/version/query_by_condition` | licenses.py |
| 企业开通应用 & 应用开通license | `open_app_license_by_openapi_v2` | POST | - | licenses.py |
| 物理删除会议侧已经解绑的license-internal | `hard_delete_account_user_licenses_internal` | POST | `/internal/openapi/v2/licenses/users/hard_delete` | licenses.py |

---

## 接口路径速查

| 接口路径 | HTTP方法 | 功能描述 | 接口方法名 |
|---------|---------|---------|-----------|
| `/admin/v2/license/access/users` | POST | 批量给用户分配指定feature | `set_license_to_user` |
| `/admin/v2/license/access/users` | GET | 查询指定应用许可信息 | `list_licenses_by_app_v2` |
| `/admin/v2/license/access/users` | GET | 查询已分配license用户信息 | `list_access_users_v2` |
| `/admin/v2/license/access/users` | POST | 批量给用户分配指定feature | `create_access_users_v2` |
| `/admin/v2/license/access/users` | DELETE | 批量删除用户的license | `delete_access_users_v2` |
| `/admin/v2/license/access/users/find_by_cursor` | POST | 游标查询指定特性下的许可分配列表 | `find_by_cursor_for_license_v2` |
| `/admin/v2/license/appLicenses` | GET | 应用许可管理列表 | `list_licenses_v2` |
| `/admin/v2/license/rules` | POST | 创建license分配规则 | `create_license_assign_rule_v2` |
| `/admin/v2/license/rules` | DELETE | 删除指定feature的license分配规则 | `delete_license_assign_rule_v2` |
| `/admin/v2/license/rules` | GET | 查询指定feature的所有license分配规则 | `get_license_assign_rule_v2` |
| `/admin/v2/license/rules/exclusiveUnits` | GET | 查询指定feature不可选的部门信息 | `get_license_assign_rule_exclusive_unit_v2` |
| `/admin/v2/license/users` | GET | 获取指定feature下的指定部门的用户license分配信息 | `list_users_v2` |
| `/admin/v2/license/users:search` | GET | 模糊搜索指定feature下的用户的license分配信息 | `search_users_v2` |
| `/admin/v2/users/search_with_license` | GET | 资源转移转移给指定用户的模糊查询 | `search_user_has_license_by_keyword` |
| `/api/v1/apps/visibility` | POST | 冻结license的状态 | `disable_license_v2` |
| `/api/v1/apps/visibility` | POST | 分配许可 | `set_visibility` |
| `/api/v1/apps/visibility/delete` | POST | 分配许可 | `remove_visibility` |
| `/internal/openapi/v2/licenses/users/hard_delete` | POST | 物理删除会议侧已经解绑的license-internal | `hard_delete_account_user_licenses_internal` |
| `/openapi/v2/licenses/access/status` | POST | [开放平台license]分配license的确认应答-API | `batch_update_license_access_status_api` |
| `/openapi/v2/licenses/account` | GET | [开放平台license]通过accountId和AppId查询企业下当前的license分配信息-API | `get_account_feature_quota_api` |
| `/openapi/v2/licenses/account/version/query_by_condition` | POST | 查询企业下所有/指定 企业配置项的版本信息 | `query_licenses_version_info_api` |
| `/openapi/v2/licenses/account/version/upgrade` | POST | 创建目标系统企业配置项的版本信息 | `upgrade_version_api` |
| `/openapi/v2/licenses/dispatch` | POST | 批量给用户分配指定特性的应用许可 | `dispatch_licenses_api` |
| `/openapi/v2/licenses/plan` | PATCH | [开放平台license]更新企业当前版本下的feature的quota信息-API | `update_plan_quota_api` |
| `/openapi/v2/licenses/plan` | POST | [开放平台license]变更企业当前的license版本-API | `upgrade_plan_api` |
| `/openapi/v2/licenses/users/find_by_feature` | GET | [开放平台license]分页查询某一feature下的用户信息-API | `page_query_account_users_by_feature_api` |

---

## 来源文件

- ✅ `libs/interfaces/cgi_function/cgi_admin/license.py`
- ✅ `libs/interfaces/api_function/openapi_function/licenses.py`
- ✅ `libs/interfaces/api_function/internal_openapi_function/licenses.py`
