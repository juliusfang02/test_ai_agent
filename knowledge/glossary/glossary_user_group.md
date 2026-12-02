# 用户组管理 - 接口术语集

> **模块说明**：用户组管理相关接口，包括用户组创建、查询、更新、删除、成员管理等
> **生成时间**：2026-04-03 14:59:09
> **接口总数**：36
> **来源文件**：3 个接口文件

---

## 接口术语列表

| 术语（功能描述） | 接口方法名 | HTTP方法 | 接口路径 | 来源文件 |
|----------------|-----------|---------|---------|---------|
| 创建用户组 | `create_user_group_api` | POST | `/api/v1/contacts/groups/create` | user_group.py |
| 删除用户组 | `delete_user_group_api` | DELETE | - | user_group.py |
| 编辑用户组 | `update_user_group_api` | PATCH | - | user_group.py |
| 获取用户组详情 | `get_user_group_info_api` | GET | `/api/v1/contacts/groups/search` | user_group.py |
| 获取用户组详情 | `search_user_group_api` | POST | `/api/v1/contacts/groups/search` | user_group.py |
| 批量添加用户组成员 | `members_batch_add_user_group_api` | POST | - | user_group.py |
| 批量移除用户组成员 | `members_remove_add_user_group_api` | POST | - | user_group.py |
| 获取用户组成员数量 | `query_user_count_user_group_api` | GET | - | user_group.py |
| 获取用户组成员信息 | `query_user_info_user_group_api` | POST | - | user_group.py |
| 获取用户组列表 | `query_user_group_list_api` | POST | - | user_group.py |
| 获取用户组列表数量 | `query_user_group_count_api` | GET | - | user_group.py |
| 批量校验用户组中成员是否存在 | `batch_check_user_group_api` | POST | - | user_group.py |
| 获取用户组列表数量 | `query_user_group_member_count_openapi` | GET | `/openapi/v2/contacts/groups/list` | user_group.py |
| 获取用户组列表 | `query_user_group_list_openapi` | POST | `/openapi/v2/contacts/groups/list` | user_group.py |
| 获取用户组详情 | `query_user_group_info_openapi` | GET | - | user_group.py |
| 获取用户组列表数量 | `query_user_group_count_openapi` | GET | - | user_group.py |
| 搜索用户组 | `search_user_group_list_openapi` | POST | - | user_group.py |
| 查询用户组下的用户 | `query_user_group_member_info_openapi` | POST | `/openapi/v2/contacts/groups/create` | user_group.py |
| 创建用户组 | `create_user_group_openapi` | POST | `/openapi/v2/contacts/groups/create` | user_group.py |
| 删除用户组 | `delete_user_group_openapi` | DELETE | - | user_group.py |
| 更新用户组 | `update_user_group_openapi` | PATCH | - | user_group.py |
| 批量添加用户到用户组 | `members_batch_add_user_group_openapi` | POST | - | user_group.py |
| 批量将用户移除用户组 | `members_batch_remove_user_group_openapi` | POST | - | user_group.py |
| 批量校验用户组中成员是否存在 | `batch_check_user_group_openapi` | POST | - | user_group.py |
| 创建用户组-V3 | `create_user_group_openapi_v3` | POST | `/openapi/v1/contacts/groups` | user_group.py |
| 删除用户组-V3 | `delete_user_group_openapi_v3` | DELETE | - | user_group.py |
| 获取用户组详情-V3 | `get_user_group_info_openapi_v3` | GET | `/openapi/v1/contacts/groups` | user_group.py |
| 用户组列表，游标分页-V3 | `get_user_group_list_openapi_v3` | GET | `/openapi/v1/contacts/groups` | user_group.py |
| 更新用户组-V3 | `update_user_group_openapi_v3` | PATCH | - | user_group.py |
| 查询用户所属用户组-V3 | `find_user_group_by_user_id_openapi_v3` | GET | - | user_group.py |
| 查询用户组内成员数据【仅支持静态】，游标分页-V3 | `get_members_of_user_group_openapi_v3` | GET | `/openapi/v1/contacts/groups/members/is_in` | user_group.py |
| 校验成员是否在组内-V3 | `check_member_groups_openapi_v3` | POST | `/openapi/v1/contacts/groups/members/is_in` | user_group.py |
| 校验组内是否包含成员-V3 | `check_group_has_member_openapi_v3` | POST | - | user_group.py |
| 查询用户组成员（management 接口，按管理范围过滤） | `get_members_of_user_group_management_v3` | GET | - | user_group.py |
| 查询用户所属用户组（management 接口，按管理范围过滤） | `find_user_group_by_user_id_management_v3` | GET | - | user_group.py |
| 搜索用户组-V3 | `search_user_group_openapi_v3` | POST | `/openapi/v1/contacts/groups/search` | user_group.py |

---

## 接口路径速查

| 接口路径 | HTTP方法 | 功能描述 | 接口方法名 |
|---------|---------|---------|-----------|
| `/api/v1/contacts/groups/create` | POST | 创建用户组 | `create_user_group_api` |
| `/api/v1/contacts/groups/search` | GET | 获取用户组详情 | `get_user_group_info_api` |
| `/api/v1/contacts/groups/search` | POST | 获取用户组详情 | `search_user_group_api` |
| `/openapi/v2/contacts/groups/create` | POST | 查询用户组下的用户 | `query_user_group_member_info_openapi` |
| `/openapi/v2/contacts/groups/create` | POST | 创建用户组 | `create_user_group_openapi` |
| `/openapi/v2/contacts/groups/list` | GET | 获取用户组列表数量 | `query_user_group_member_count_openapi` |
| `/openapi/v2/contacts/groups/list` | POST | 获取用户组列表 | `query_user_group_list_openapi` |
| `/openapi/v1/contacts/groups` | POST | 创建用户组-V3 | `create_user_group_openapi_v3` |
| `/openapi/v1/contacts/groups` | GET | 获取用户组详情-V3 | `get_user_group_info_openapi_v3` |
| `/openapi/v1/contacts/groups` | GET | 用户组列表，游标分页-V3 | `get_user_group_list_openapi_v3` |
| `/openapi/v1/contacts/groups/members/is_in` | GET | 查询用户组内成员数据【仅支持静态】，游标分页-V3 | `get_members_of_user_group_openapi_v3` |
| `/openapi/v1/contacts/groups/members/is_in` | POST | 校验成员是否在组内-V3 | `check_member_groups_openapi_v3` |
| `/openapi/v1/contacts/groups/search` | POST | 搜索用户组-V3 | `search_user_group_openapi_v3` |

---

## 来源文件

- ✅ `libs/interfaces/cgi_function/cgi_admin/user_group.py`
- ✅ `libs/interfaces/api_function/openapi_function/user_group.py`
- ✅ `libs/interfaces/api_function/openapi_function/openapi_v3/user_group.py`
