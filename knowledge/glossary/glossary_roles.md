# 角色管理 - 接口术语集

> **模块说明**：角色管理相关接口，包括创建角色、查询角色、更新角色、删除角色、角色成员管理等
> **生成时间**：2026-04-03 14:59:09
> **接口总数**：39
> **来源文件**：2 个接口文件

---

## 接口术语列表

| 术语（功能描述） | 接口方法名 | HTTP方法 | 接口路径 | 来源文件 |
|----------------|-----------|---------|---------|---------|
| 创建角色 | `create_role` | POST | `/api/v1/roles/create` | role.py |
| 创建子角色 | `create_sub_role` | POST | `/api/v1/role/sub_role/create` | role.py |
| 编辑角色 | `modify_role` | PUT | `/api/v1/role/edit` | role.py |
| 删除角色 | `delete_role` | PUT | `/api/v1/roles/delete` | role.py |
| 查询角色详情 | `get_role_detail_admin_v3` | GET | `/api/v1/role/member/add` | role.py |
| 添加角色成员 | `add_member_role` | POST | `/api/v1/role/member/add` | role.py |
| 删除角色成员 | `remove_member_role` | POST | `/api/v1/roles/member/remove` | role.py |
| 查询角色成员列表 | `get_role_member` | GET | `/api/v1/role/members` | role.py |
| 查询角色列表 | `get_role_list` | GET | `/api/v1/roles/search` | role.py |
| 查询角色列表（支持按照角色名模糊搜索、树形结构） | `search_role` | POST | `/api/v1/roles/search` | role.py |
| 批量给角色添加用户 | `batch_assign_role` | POST | `/admin/v1/roles` | role.py |
| 查询角色列表 | `list_roles_v1` | GET | `/admin/v1/roles` | role.py |
| 查看角色信息 | `get_role_v1` | GET | - | role.py |
| 给角色批量分配scope | `batch_assign_scopes_v1` | POST | `/admin/v1/roles` | role.py |
| 创建角色 | `create_role_v1` | POST | `/admin/v1/roles` | role.py |
| 删除角色 | `delete_role_v1` | DELETE | `/api/v1/roles/member/add` | role.py |
| 创建角色 | `add_member_for_role` | POST | `/api/v1/roles/member/add` | role.py |
| 创建角色 | `create_role_admin_v3` | POST | `/api/v1/roles/create` | role.py |
| 删除角色 | `delete_role_admin_v3` | DELETE | `/api/v1/roles/sub_role/create` | role.py |
| 创建子角色 | `create_sub_role_admin_v3` | POST | `/api/v1/roles/sub_role/create` | role.py |
| 查询角色下用户列表 | `get_user_list_of_role_admin_v3` | POST | `/api/v1/permissions/users/find_by_role` | role.py |
| 获取配置 | `get_general_config_admin_v3` | GET | `/api/v1/roles/general_config` | role.py |
| 获取人员的角色列表 | `get_user_roles_v3` | GET | `/api/v1/users/roles/remove` | role.py |
| 删除用户指定角色列表 | `remove_user_roles_v3` | POST | `/api/v1/users/roles/remove` | role.py |
| 给用户分配角色列表 | `add_roles_for_user` | POST | `/api/v1/users/roles/add` | role.py |
| 添加角色成员 | `get_roles_v3` | GET | `/api/v1/roles/join` | role.py |
| 超管转移 | `transfer_admin_v3` | POST | `/api/v1/roles/member/transfer` | role.py |
| 获取权限点组 | `get_action_groups_v3` | GET | `/api/v1/action_groups` | role.py |
| 删除用户指定角色列表 | `remove_user_roles` | POST | `/api/v1/users/roles/remove` | role.py |
| 添加用户指定角色列表 | `add_user_roles` | POST | `/api/v1/users/roles/add` | role.py |
| 更新角色 | `edit_role_v3` | PUT | `/api/v1/roles/edit` | role.py |
| 用户绑定角色 | `bind_user_roles` | POST | `/api/v1/users/roles/bind` | role.py |
| 用户角色列表 | `get_user_role_bindings` | GET | `/api/v1/users/rolebindings` | role.py |
| 角色成员列表 | `get_role_members_v3` | GET | `/api/v1/roles/members` | role.py |
| 批量获取角色 | `batch_get_roles_v3` | POST | `/api/v1/roles/batch_get` | role.py |
| 修改用户指定角色列表（包括删除和增加） | `modify_user_roles` | POST | `/api/v1/users/roles/modify` | role.py |
| 列出用户绑定的所有角色 | `list_roles_api_v1` | GET | `/openapi/v1/roles` | roles.py |
| 查看角色信息 | `get_role_api_v1` | GET | - | roles.py |
| 角色批量分配scope | `batch_assign_scopes_api_v1` | POST | - | roles.py |

---

## 接口路径速查

| 接口路径 | HTTP方法 | 功能描述 | 接口方法名 |
|---------|---------|---------|-----------|
| `/admin/v1/roles` | POST | 批量给角色添加用户 | `batch_assign_role` |
| `/admin/v1/roles` | GET | 查询角色列表 | `list_roles_v1` |
| `/admin/v1/roles` | POST | 给角色批量分配scope | `batch_assign_scopes_v1` |
| `/admin/v1/roles` | POST | 创建角色 | `create_role_v1` |
| `/api/v1/action_groups` | GET | 获取权限点组 | `get_action_groups_v3` |
| `/api/v1/permissions/users/find_by_role` | POST | 查询角色下用户列表 | `get_user_list_of_role_admin_v3` |
| `/api/v1/role/edit` | PUT | 编辑角色 | `modify_role` |
| `/api/v1/role/member/add` | GET | 查询角色详情 | `get_role_detail_admin_v3` |
| `/api/v1/role/member/add` | POST | 添加角色成员 | `add_member_role` |
| `/api/v1/role/members` | GET | 查询角色成员列表 | `get_role_member` |
| `/api/v1/role/sub_role/create` | POST | 创建子角色 | `create_sub_role` |
| `/api/v1/roles/batch_get` | POST | 批量获取角色 | `batch_get_roles_v3` |
| `/api/v1/roles/create` | POST | 创建角色 | `create_role` |
| `/api/v1/roles/create` | POST | 创建角色 | `create_role_admin_v3` |
| `/api/v1/roles/delete` | PUT | 删除角色 | `delete_role` |
| `/api/v1/roles/edit` | PUT | 更新角色 | `edit_role_v3` |
| `/api/v1/roles/general_config` | GET | 获取配置 | `get_general_config_admin_v3` |
| `/api/v1/roles/join` | GET | 添加角色成员 | `get_roles_v3` |
| `/api/v1/roles/member/add` | DELETE | 删除角色 | `delete_role_v1` |
| `/api/v1/roles/member/add` | POST | 创建角色 | `add_member_for_role` |
| `/api/v1/roles/member/remove` | POST | 删除角色成员 | `remove_member_role` |
| `/api/v1/roles/member/transfer` | POST | 超管转移 | `transfer_admin_v3` |
| `/api/v1/roles/members` | GET | 角色成员列表 | `get_role_members_v3` |
| `/api/v1/roles/search` | GET | 查询角色列表 | `get_role_list` |
| `/api/v1/roles/search` | POST | 查询角色列表（支持按照角色名模糊搜索、树形结构） | `search_role` |
| `/api/v1/roles/sub_role/create` | DELETE | 删除角色 | `delete_role_admin_v3` |
| `/api/v1/roles/sub_role/create` | POST | 创建子角色 | `create_sub_role_admin_v3` |
| `/api/v1/users/rolebindings` | GET | 用户角色列表 | `get_user_role_bindings` |
| `/api/v1/users/roles/add` | POST | 给用户分配角色列表 | `add_roles_for_user` |
| `/api/v1/users/roles/add` | POST | 添加用户指定角色列表 | `add_user_roles` |
| `/api/v1/users/roles/bind` | POST | 用户绑定角色 | `bind_user_roles` |
| `/api/v1/users/roles/modify` | POST | 修改用户指定角色列表（包括删除和增加） | `modify_user_roles` |
| `/api/v1/users/roles/remove` | GET | 获取人员的角色列表 | `get_user_roles_v3` |
| `/api/v1/users/roles/remove` | POST | 删除用户指定角色列表 | `remove_user_roles_v3` |
| `/api/v1/users/roles/remove` | POST | 删除用户指定角色列表 | `remove_user_roles` |
| `/openapi/v1/roles` | GET | 列出用户绑定的所有角色 | `list_roles_api_v1` |

---

## 来源文件

- ✅ `libs/interfaces/cgi_function/cgi_admin/role.py`
- ✅ `libs/interfaces/api_function/openapi_function/openapi_v1/roles.py`
