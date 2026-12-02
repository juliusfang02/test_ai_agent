# 应用管理 - 接口术语集

> **模块说明**：应用管理相关接口，包括应用创建、配置、授权、自建应用管理等
> **生成时间**：2026-04-03 14:59:09
> **接口总数**：35
> **来源文件**：3 个接口文件

---

## 接口术语列表

| 术语（功能描述） | 接口方法名 | HTTP方法 | 接口路径 | 来源文件 |
|----------------|-----------|---------|---------|---------|
| 查询许可成员列表 | `post_apps_visibility_members_v3` | POST | `/api/v1/apps/visibility/members` | apps.py |
| 搜索应用可用范围信息 | `post_apps_visibility_search_v3` | POST | `/api/v1/apps/visibility/search` | apps.py |
| 搜索用户在应用中的可见性（删除人员弹窗-接收人搜索） | `search_user_app_visibility_v3` | POST | `/api/v1/apps/visibility/user/search` | apps.py |
| 设置通讯录权限 | `patch_apps_data_scope_v3` | PATCH | - | apps.py |
| 企业应用详情 | `get_app_info_v3` | GET | - | apps.py |
| 查询通讯录权限 | `get_app_data_scope_v3` | GET | - | apps.py |
| 设置应用数据权限 | `set_app_data_scope_v3` | PATCH | `/admin/bff/account/apps` | apps.py |
| bff查看企业应用详情 | `get_account_apps_bff` | GET | `/admin/bff/account/apps` | apps.py |
| 分配应用许可 | `post_apps_visibility_add_v3` | POST | `/api/v1/apps/visibility` | apps.py |
| 批量移除应用许可 | `post_apps_visibility_delete_v3` | POST | `/api/v1/apps/visibility/delete` | apps.py |
| 批量更新应用许可 | `patch_apps_visibility_v3` | PATCH | `/api/v1/apps/visibility` | apps.py |
| 根据部门id查询许可成员列表 | `post_app_visibility_users_by_department_v3` | POST | `/api/v1/apps/visibility/users/find_by_department` | apps.py |
| 根据feature_id查询许可成员列表--分配涉及二级结构的许可时使用（比如许可类型： 高级账号下有AI账号、试试转写账号） | `post_app_visibility_users_by_feature_v3` | POST | `/api/v1/apps/visibility/users/find_by_feature` | apps.py |
| 根据部门id查询许可详情 | `post_apps_visibility_by_department_v3` | POST | `/api/v1/apps/visibility/find_by_department` | apps.py |
| 根据union_id查询许可详情--分配许可时使用 | `post_apps_visibility_by_user_v3` | POST | `/api/v1/apps/visibility/find_by_user` | apps.py |
| 开通应用 | `activate_app` | POST | `/v1/authn/account` | apps.py |
| 查询应用配置 | `get_apps_settings_v3` | POST | `/api/v1/apps/settings` | apps.py |
| 查看菜单信息 | `get_menu_bar_v3` | GET | `/api/v1/menu_bar` | apps.py |
| 开通企业应用，桥接开通模式使用 | `activate_apps_settings_v3` | POST | `/api/v1/apps/visibility/get_by_entity` | apps.py |
| 查询企业应用状态 | `get_accounts_apps_status_v3` | GET | `/api/v1/apps/visibility/get_by_entity` | apps.py |
| 查询实体命中了哪些应用可用范围 | `get_visibility_by_entity_v3` | POST | `/api/v1/apps/visibility/get_by_entity` | apps.py |
| 查询应用许可统计信息 | `get_visibility_statistic_v3` | POST | `/api/v1/apps/visibility/statistic` | apps.py |
| 查询用户可以管理的应用 | `get_user_manage_apps_scope_v3` | GET | `/api/v1/permissions/users/apps/manage_scope` | apps.py |
| 企业自建应用列表 | `list_account_apps_v3` | GET | `/api/v1/accounts/apps` | self_app.py |
| 企业自建应用详情 | `get_account_app_detail_v3` | GET | - | self_app.py |
| 创建企业自建应用 | `create_account_app_v3` | POST | `/api/v1/accounts/apps` | self_app.py |
| 删除企业自建应用 | `delete_account_app_v3` | DELETE | - | self_app.py |
| 更新企业自建应用（名称、协议、启停用） | `patch_account_app_v3` | PATCH | - | self_app.py |
| 设置企业自建应用数据权限（自建应用通讯录权限设置） | `save_app_data_scope_v3` | PATCH | `/api/v1/permissions/apps/data_scope` | self_app.py |
| 查询企业自建应用数据权限（自建应用通讯录权限查询） | `get_self_app_data_scope_v3` | POST | `/api/v1/permissions/apps/data_scope` | self_app.py |
| 获取自建应用列表接口 | `list_account_apps_openapi_v3` | GET | `/internal/openapi/v1/accounts/applications` | self_app.py |
| 批量查询自建应用信息接口 | `batch_get_account_apps_openapi_v3` | POST | `/internal/openapi/v1/accounts/applications/batch_get` | self_app.py |
| 创建自建应用接口 | `create_account_app_openapi_v3` | POST | `/internal/openapi/v1/accounts/applications` | self_app.py |
| 更新自建应用接口 | `patch_account_app_openapi_v3` | PATCH | - | self_app.py |
| 删除自建应用接口 | `delete_account_app_openapi_v3` | DELETE | - | self_app.py |

---

## 接口路径速查

| 接口路径 | HTTP方法 | 功能描述 | 接口方法名 |
|---------|---------|---------|-----------|
| `/admin/bff/account/apps` | PATCH | 设置应用数据权限 | `set_app_data_scope_v3` |
| `/admin/bff/account/apps` | GET | bff查看企业应用详情 | `get_account_apps_bff` |
| `/api/v1/accounts/apps` | GET | 企业自建应用列表 | `list_account_apps_v3` |
| `/api/v1/accounts/apps` | POST | 创建企业自建应用 | `create_account_app_v3` |
| `/api/v1/apps/settings` | POST | 查询应用配置 | `get_apps_settings_v3` |
| `/api/v1/apps/visibility` | POST | 分配应用许可 | `post_apps_visibility_add_v3` |
| `/api/v1/apps/visibility` | PATCH | 批量更新应用许可 | `patch_apps_visibility_v3` |
| `/api/v1/apps/visibility/delete` | POST | 批量移除应用许可 | `post_apps_visibility_delete_v3` |
| `/api/v1/apps/visibility/find_by_department` | POST | 根据部门id查询许可详情 | `post_apps_visibility_by_department_v3` |
| `/api/v1/apps/visibility/find_by_user` | POST | 根据union_id查询许可详情--分配许可时使用 | `post_apps_visibility_by_user_v3` |
| `/api/v1/apps/visibility/get_by_entity` | POST | 开通企业应用，桥接开通模式使用 | `activate_apps_settings_v3` |
| `/api/v1/apps/visibility/get_by_entity` | GET | 查询企业应用状态 | `get_accounts_apps_status_v3` |
| `/api/v1/apps/visibility/get_by_entity` | POST | 查询实体命中了哪些应用可用范围 | `get_visibility_by_entity_v3` |
| `/api/v1/apps/visibility/members` | POST | 查询许可成员列表 | `post_apps_visibility_members_v3` |
| `/api/v1/apps/visibility/search` | POST | 搜索应用可用范围信息 | `post_apps_visibility_search_v3` |
| `/api/v1/apps/visibility/statistic` | POST | 查询应用许可统计信息 | `get_visibility_statistic_v3` |
| `/api/v1/apps/visibility/user/search` | POST | 搜索用户在应用中的可见性（删除人员弹窗-接收人搜索） | `search_user_app_visibility_v3` |
| `/api/v1/apps/visibility/users/find_by_department` | POST | 根据部门id查询许可成员列表 | `post_app_visibility_users_by_department_v3` |
| `/api/v1/apps/visibility/users/find_by_feature` | POST | 根据feature_id查询许可成员列表--分配涉及二级结构的许可时使用（比如许可类型： 高级账号下有AI账号、试试转写账号） | `post_app_visibility_users_by_feature_v3` |
| `/api/v1/menu_bar` | GET | 查看菜单信息 | `get_menu_bar_v3` |
| `/api/v1/permissions/apps/data_scope` | PATCH | 设置企业自建应用数据权限（自建应用通讯录权限设置） | `save_app_data_scope_v3` |
| `/api/v1/permissions/apps/data_scope` | POST | 查询企业自建应用数据权限（自建应用通讯录权限查询） | `get_self_app_data_scope_v3` |
| `/api/v1/permissions/users/apps/manage_scope` | GET | 查询用户可以管理的应用 | `get_user_manage_apps_scope_v3` |
| `/internal/openapi/v1/accounts/applications` | GET | 获取自建应用列表接口 | `list_account_apps_openapi_v3` |
| `/internal/openapi/v1/accounts/applications` | POST | 创建自建应用接口 | `create_account_app_openapi_v3` |
| `/internal/openapi/v1/accounts/applications/batch_get` | POST | 批量查询自建应用信息接口 | `batch_get_account_apps_openapi_v3` |
| `/v1/authn/account` | POST | 开通应用 | `activate_app` |

---

## 来源文件

- ✅ `libs/interfaces/cgi_function/cgi_admin/apps.py`
- ✅ `libs/interfaces/cgi_function/cgi_admin/self_app.py`
- ✅ `libs/interfaces/api_function/internal_openapi_function/self_app.py`
