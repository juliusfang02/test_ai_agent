# 用户管理 - 接口术语集

> **模块说明**：企业用户管理相关接口，包括创建用户、查询用户、更新用户、删除用户、批量操作等
> **生成时间**：2026-04-03 14:59:09
> **接口总数**：167
> **来源文件**：8 个接口文件

---

## 接口术语列表

| 术语（功能描述） | 接口方法名 | HTTP方法 | 接口路径 | 来源文件 |
|----------------|-----------|---------|---------|---------|
| 获取用户列表 | `query_users_v2` | GET | `/admin/v2/users` | users.py |
| 创建企业用户 | `create_user_v2` | POST | `/admin/v2/users` | users.py |
| 重置并获取用户密码 | `generate_user_password_v1` | POST | `/user/v1/user/enterprise/password:generate` | users.py |
| 管理员删除用户 | `delete_user_v2` | DELETE | - | users.py |
| 管理员更新用户 | `update_user_v2` | PATCH | - | users.py |
| 更新用户(支持筛选字段更新) | `update_user_selective_v2` | PATCH | `/admin/v2/users/selective/{}` | users.py |
| 批量删除企业账户 | `delete_user_batch_v2` | POST | `/admin/v2/users:batchDelete` | users.py |
| 批量删除企业账户（v3） | `delete_user_batch_v3` | DELETE | `/api/v1/users/batch_delete` | users.py |
| 批量转移企业账户 | `batch_move_user_to_departments_v2` | POST | `/admin/v2/users/batch_move_departments` | users.py |
| 大租户下的通讯录游标分页查询 | `page_query_department_users_v2` | GET | `/admin/v2/users:find_by_department` | users.py |
| 查询企业下某个部门总人数 | `get_department_users_nums_v3` | GET | `/admin/v2/users/selfUserName` | users.py |
| 个人中心更新当前登录人名字 | `update_self_user_name_v2` | PATCH | `/admin/v2/users/selfUserName` | users.py |
| 查询用户绑定的角色列表 | `list_user_bound_roles_v3` | GET | `/api/v1/user/rolebindings` | users.py |
| 退出企业 | `sign_off_user_by_account_id_v2` | POST | - | users.py |
| 查看用户详情 | `get_user_v1` | GET | `/admin/v1/userinfo` | users.py |
| 获取用户信息 | `get_user_info` | GET | `/admin/v1/userinfo` | users.py |
| 启用用户 | `enable_user_v1` | POST | `/v1/userinfo` | users.py |
| 获取B端用户信息 | `get_userinfo_v1` | GET | `/v1/userinfo` | users.py |
| 停用用户 | `disable_user_v1` | POST | `/admin/v1/users` | users.py |
| 管理界面-搜索用户------2025.08.14  该接口确定后期不维护，除了本身该接口的拨测用例，其他都已替换为新的接口 | `query_users_v1` | GET | `/admin/v1/users` | users.py |
| 批量禁用用户 | `disable_user_batch_v1` | POST | `/api/v1/users/batch_disable` | users.py |
| 查询新手指南 | `get_beginner_guide_modules_v1` | GET | `/admin/v1/users/beginnerGuide/modules` | users.py |
| 查看手机号 | `exposed_mobile` | GET | - | users.py |
| 查看邮箱 | `exposed_email` | GET | - | users.py |
| 发送激活邀请 | `notify_user_v2` | POST | - | users.py |
| 创建部门邀请 | `creat_department_invitation` | POST | - | users.py |
| 查询部门邀请信息--有效期和【成员加入审批】开关 | `get_department_invitation` | GET | - | users.py |
| 查询部门邀请信息--成员加入企业的页面，会返回邀请人，企业名称等信息 | `get_department_invitation_by_join_page` | GET | - | users.py |
| 管理员更新部门邀请信息--有效期和【成员加入审批】开关 | `update_department_invitation` | PATCH | - | users.py |
| 管理员重置部门邀请信息 | `reset_department_invitation` | POST | - | users.py |
| 管理员启用 or 停用部门邀请信息 | `enable_or_disable_department_invitation` | POST | `/admin/v2/account/definition` | users.py |
| 查询企业配置 | `get_enterprise_config` | GET | `/admin/v2/account/definition` | users.py |
| 更新企业配置 | `update_enterprise_config` | PATCH | `/admin/v2/account/definition/update` | users.py |
| 加入部门页面-发送短信验证码 | `send_sms_code_by_join_department` | POST | `/v1/auth/invitations/sms:send` | users.py |
| 成员通过邀请加入部门 | `member_join_department_by_invite` | POST | `/v1/auth/invitations/process` | users.py |
| 查询部门邀请审批列表-游标分页 | `query_approval_list_by_department_invite` | POST | `/api/v1/contacts/departments/invitations/approvals` | users.py |
| 搜索部门邀请审批数据 | `search_approval_list_by_department_invite` | POST | `/api/v1/contacts/departments/invitations/approvals/search` | users.py |
| 处理审批部门邀请-通过或拒绝 | `process_approval_request_by_department_invite` | POST | - | users.py |
| 查询某条企业邀请审批详情--包括待审批和已审批 | `get_approval_detail_by_approval_id` | GET | - | users.py |
| 在企业指定部门添加已激活用户 | `add_activated_user` | - | - | users.py |
| 获取用户详情 | `get_user_info_v3` | GET | - | users.py |
| 启用用户 | `enable_users_of_admin_v3` | POST | `/api/v1/users/batch_disable` | users.py |
| 停用用户 | `disable_users_of_admin_v3` | POST | `/api/v1/users/batch_disable` | users.py |
| 批量启用用户 | `batch_enable_users_of_admin_v3` | POST | `/admin/v2/users:batch_enable` | users.py |
| 重置用户密码 | `reset_password_admin_v3` | POST | `/admin/v2/users:batchDelete` | users.py |
| 批量删除企业账户 | `batch_delete_user` | POST | `/admin/v2/users:batchDelete` | users.py |
| 查询企业未激活人数 | `get_inactivate_users_count` | GET | `/api/v1/users/inactivate/count` | users.py |
| 批量发送激活邀请 | `batch_invite_inactivate_users` | POST | `/api/v1/users/inactivate/batch_invite` | users.py |
| 获取企业根部门信息 | `list_accounts_admin_v1` | GET | `/admin/v1/accounts` | users.py |
| 退出企业 | `sign_off_user_by_account_id_v1` | POST | `/api/v1/accounts/apps` | users.py |
| 查询企业应用列表 | `get_accounts_apps_v3` | GET | `/api/v1/accounts/apps` | users.py |
| 查询用户应用管理范围 | `get_users_apps_manage_scope_v3` | GET | `/api/v1/permissions/users/apps/manage_scope` | users.py |
| 查询实体命中了哪些应用可用范围 | `post_apps_visibility_by_entity_v3` | POST | `/api/v1/apps/visibility/get_by_entity` | users.py |
| 分配应用可用范围(场景：组织构架-编辑人员-分配许可) | `post_apps_visibility_assign_v3` | POST | `/api/v1/contacts/users/apps/assign` | users.py |
| 退出企业 | `logoff_by_self_v2` | DELETE | `/admin/v2/users/logoff_by_self` | users.py |
| 通过Excel批量上传用户 | `upload_users_by_excel` | POST | `/admin/v2/contacts/users/excel/upload` | users.py |
| 获取cos-token信息 | `get_cos_token` | GET | `/admin/v2/account/cos/set_cookie` | users.py |
| 跳转到指定页面 | `go_redirect_url` | GET | - | users.py |
| 获取上传任务执行状态 | `get_status_of_uploading_task` | GET | `/admin/v2/contacts/users/export` | users.py |
| 下载用户excel | `download_users_v2` | POST | `/admin/v2/contacts/users/export` | users.py |
| 创建用户-Admin V2 | `create_user_admin_v2` | POST | `/admin/v2/users` | users.py |
| 权限3合1接口 - 查询用户角色权限信息 | `get_user_role_access_3in1` | GET | `/api/v1/contacts/departments/invitations/approvals/count` | users.py |
| 获取企业邀请审批数量 | `get_count_of_contacts_departments_invitations_approvals_v3` | GET | `/api/v1/contacts/departments/invitations/approvals/count` | users.py |
| 生成企业账号随机密码 | `generate_enterprise_password` | POST | `/user/v1/user/enterprise/password:generate` | users.py |
| 跳转到邀请页面 | `go_redirect_url_of_handshake` | GET | `/user/v1/user/enterprise/password_reset_url_check` | users.py |
| 重置链接重置租户账号密码 | `password_reset_url_check` | POST | `/user/v1/user/enterprise/password_reset_url_check` | users.py |
| 重置链接重置租户账号密码 | `url_reset_for_password` | POST | `/user/v1/user/enterprise/password:url_reset` | users.py |
| 通讯录模糊搜索用户列表 | `search_user_v3_api` | GET | `/openapi/v1/contacts/users/search` | contacts_users.py |
| 获取企业用户数量 | `get_user_numbers_of_crop_by_openapi` | GET | `/openapi/v2/contacts/users/count` | contacts_users.py |
| 通过部门模糊搜索成员 | `department_search_user_v3_api` | GET | `/openapi/v1/contacts/users/department_search` | contacts_users.py |
| 通讯录隐藏规则校验 | `check_login_accessibility_api` | POST | `/openapi/v2/contacts/users/accessibility/check` | contacts_users.py |
| 模糊搜索已删除的用户列表 | `search_delete_account_user_v3_api` | GET | `/openapi/v1/contacts/users/deleted/search` | contacts_users.py |
| 创建用户部门关系（幂等创建） | `batch_create_user_departments_api` | POST | - | contacts_users.py |
| 更新用户部门关系（Save语义，先删除后创建） | `update_department_user_base_info_api` | PUT | - | contacts_users.py |
| 更新用户部门关系基础信息（单条更新） | `update_relation_of_departments_api` | PATCH | - | contacts_users.py |
| 恢复已删除用户部门关联关系 | `restore_relation_deleted_api` | POST | - | contacts_users.py |
| 删除用户部门关系 | `delete_relation_of_departments_api` | DELETE | - | contacts_users.py |
| 通讯录创建企业用户-API | `create_user_api` | POST | `/openapi/v2/contacts/users` | contacts_users.py |
| 通讯录查询企业用户-API | `get_account_user_api` | GET | `/openapi/v2/contacts/users/cross_batch` | contacts_users.py |
| 通讯录批量查询企业用户(支持跨租户)-api | `cross_batch_get_user_info_api` | POST | `/openapi/v2/contacts/users/cross_batch` | contacts_users.py |
| 批量根据条件查询企业用户信息 | `batch_query_condtion_user_info_api` | POST | `/openapi/v2/contacts/users/batch_query_condtion` | contacts_users.py |
| 创建用户-API | `create_account_user_api` | POST | `/openapi/v2/contacts/users` | contacts_users.py |
| 通讯录更新企业用户-API | `update_account_user_api` | PATCH | - | contacts_users.py |
| 通讯录删除企业用户-API | `delete_account_user_api` | DELETE | - | contacts_users.py |
| 通讯录查询已删除的用户列表-API | `get_delete_user_api` | GET | `/openapi/v2/contacts/users/deleted` | contacts_users.py |
| 通讯录模糊搜索删除用户-API | `search_delete_user_api` | GET | `/openapi/v2/contacts/users/deleted/search` | contacts_users.py |
| 查询部门直属用户信息-api | `page_query_department_users_api` | GET | `/openapi/v2/contacts/users/find_by_department` | contacts_users.py |
| 通讯录模糊搜索用户列表-api | `contacts_users_search_api` | GET | `/openapi/v2/contacts/users/search` | contacts_users.py |
| 私有化启用用户测试-API | `enable_user_api` | POST | `/openapi/v1/contacts/users/batch_disable` | contacts_users.py |
| 私有化停用用户测试-API | `batch_disable_user_api` | POST | `/openapi/v1/contacts/users/batch_disable` | contacts_users.py |
| 创建部门邀请 | `create_department_invitation_by_openapi` | POST | - | contacts_users.py |
| 查询部门邀请信息--有效期和【成员加入审批】开关 | `get_department_invitation_by_openapi` | GET | - | contacts_users.py |
| 管理员重置部门邀请信息 | `reset_department_invitation_by_openapi` | PATCH | - | contacts_users.py |
| 处理审批部门邀请-通过或拒绝 | `process_approval_request_by_openapi` | POST | - | contacts_users.py |
| 查询部门某条审批数据的详细信息--包括待审批和已审批 | `get_approval_detail_by_openapi` | GET | - | contacts_users.py |
| 查询自身信息 | `get_users_self_api` | GET | - | contacts_users.py |
| 获取企业用户详情 | `get_user_info_openapi_v3` | GET | `/openapi/v1/contacts/users/search` | contacts_users.py |
| 模糊搜索用户 | `search_users_by_condition_openapi_v3` | GET | `/openapi/v1/contacts/users/search` | contacts_users.py |
| 批量查询企业用户信息 | `query_users_by_condition_openapi_v3` | POST | `/openapi/v1/contacts/users/batch_query_condition` | contacts_users.py |
| 创建用户-V3 | `create_user_openapi_v3` | POST | `/openapi/v1/contacts/users` | contacts_users.py |
| 删除用户-V3 | `delete_user_openapi_v3` | DELETE | - | contacts_users.py |
| 更新用户-V3 | `update_user_openapi_v3` | PATCH | - | contacts_users.py |
| 获取用户的主部门信息 | `get_users_departments_openapi_v2` | GET | - | contacts_users.py |
| 检查企业用户是否存在于某一指定部门下 | `check_user_exist_in_department_openapi_v3` | GET | - | contacts_users.py |
| 查询部门直属用户信息-internal_openapi | `page_query_department_users_internal_api` | GET | `/internal/openapi/v2/contacts/users/find_by_department` | contacts_users.py |
| 查询企业用户（management 接口，按管理范围过滤） | `get_user_info_management_v3` | GET | `/openapi/v1/contacts/users/management/batch_query_condition` | contacts_users.py |
| 批量条件查询用户（management 接口，按管理范围过滤） | `query_users_by_condition_management_v3` | POST | `/openapi/v1/contacts/users/management/batch_query_condition` | contacts_users.py |
| 模糊搜索用户（management 接口，按管理范围过滤） | `search_user_management_v3` | GET | `/openapi/v1/contacts/users/management/search` | contacts_users.py |
| 批量获取部门用户-API | `find_by_department_by_order_v2` | GET | `/openapi/v2/contacts/users/find_by_department/order` | contacts_users.py |
| 模糊搜索已删除的用户列表-internal | `search_delete_account_user_internal` | GET | `/internal/openapi/v2/contacts/users/deleted/search` | contacts_users.py |
| 通讯录查询企业用户-internal | `get_account_user_internal` | GET | - | contacts_users.py |
| 更新用户-internal | `update_account_user_internal` | PATCH | - | contacts_users.py |
| 删除用户-internal | `delete_account_user_internal` | DELETE | - | contacts_users.py |
| 查询部门直属用户信息-internal | `page_query_department_users_internal` | GET | `/internal/openapi/v2/contacts/users/find_by_department` | contacts_users.py |
| 批量查询企业用户信息(支持跨租户)-internal | `batch_get_cross_account_users_internal` | POST | `/internal/openapi/v2/contacts/users/cross_batch` | contacts_users.py |
| 批量分页获取已删除用户-internal | `list_delete_account_user_internal` | GET | `/internal/openapi/v2/contacts/users/deleted` | contacts_users.py |
| 批量查询企业用户信息(支持跨租户)-internal | `cross_batch_get_user_info_internal` | POST | `/internal/openapi/v2/contacts/users/cross_batch` | contacts_users.py |
| 通过部门模糊搜索成员 | `department_search_user_internal` | GET | `/internal/meeting/contacts/users/department_search` | contacts_users.py |
| 通过部门模糊搜索成员 | `department_search_user_v3_api_internal` | GET | `/internal/meeting/contacts/users/department_search` | contacts_users.py |
| 删除用户部门关系-internal | `batch_delete_user_departments_internal` | DELETE | - | contacts_users.py |
| 离职用户恢复-internal | `re_entry_user_internal` | POST | `/internal/openapi/v2/contacts/users/re_entry_user` | contacts_users.py |
| 恢复用户-internal | `restore_user_internal` | POST | `/internal/meeting/contacts/users/restore` | contacts_users.py |
| 通过union_id获取用户的page_token | `get_page_token_by_union_id` | GET | `/cursor-encode` | contacts_users.py |
| 创建用户 | `create_user_internal_openapi` | POST | `/internal/openapi/v2/contacts/users` | contacts_users.py |
| 离职用户恢复-internal openapi | `re_entry_user_internal_openapi` | POST | `/internal/openapi/v2/contacts/users/re_entry_user` | contacts_users.py |
| 搜索事件中心回调记录-internal | `search_event_center_callback` | POST | `/callback/v1/events/search` | contacts_users.py |
| 按照order 分页查询部门用户-internal | `find_by_department_by_order_internal` | GET | `/internal/openapi/v2/contacts/users/find_by_department/order` | contacts_users.py |
| 通过alisIds批量查询已删除用户的unionid | `get_users_deleted_by_alias_ids` | POST | `/internal/openapi/v2/contacts/users/deleted_by_alias_ids` | contacts_users.py |
| 查询部门直属用户信息（带排序）-internal | `page_query_department_users_order_internal` | GET | `/internal/openapi/v2/contacts/users/find_by_department/order` | contacts_users.py |
| 创建用户 | `create_user_api_v1` | POST | `/openapi/v1/users` | users.py |
| 修改用户 | `modify_user_api_v1` | PATCH | - | users.py |
| 查看用户详情 | `get_user_api_v1` | GET | - | users.py |
| 删除用户 | `delete_user_api_v1` | DELETE | - | users.py |
| 启用用户 | `enable_user_api_v1` | POST | - | users.py |
| 停用用户 | `disable_user_api_v1` | POST | `/openapi/v1/users` | users.py |
| 管理界面-搜索用户 | `query_users_api_v1` | GET | `/openapi/v1/users` | users.py |
| 批量禁用用户 | `disable_user_batch_api_v1` | POST | `/admin/v1/users:batchDisable` | users.py |
| 查询新手指南 | `get_beginner_guide_modules_api_v1` | GET | `/openapi/v1/users/beginnerGuide/modules` | users.py |
| 高级搜索会议使用接口 | `web_users_search_meeting` | POST | `/internal/meeting/contacts/accounts/users/search` | contacts.py |
| 端内通讯录搜索-meeting | `search_user_meeting` | GET | `/internal/meeting/contacts/users/search` | contacts.py |
| 会议部门搜索使用接口 | `search_account_department_meeting` | GET | `/internal/meeting/contacts/departments/search` | contacts.py |
| 批量查询企业用户部门信息 | `batch_get_users_departments_meeting` | POST | `/internal/meeting/contacts/users/departments/batch_get` | contacts.py |
| 批量查询企业已删除用户部门信息 | `batch_get_deleted_users_departments_meeting` | POST | `/internal/meeting/contacts/users/deleted_departments/batch_get` | contacts.py |
| 分页查询部门下的用户信息，游标分页 | `list_department_user_by_cursor_meeting` | POST | - | contacts.py |
| 分页查询部门下的用户信息，列表分页 | `list_department_user_by_page_meeting` | POST | - | contacts.py |
| 查询部门信息 | `get_department_info_meeting` | GET | - | contacts.py |
| 批量查询部门信息 | `batch_get_department_info_meeting` | POST | `/internal/meeting/contacts/departments/batch_get` | contacts.py |
| 分页查询子部门，不过滤管理范围，游标分页 | `list_department_children_by_cursor_meeting` | POST | - | contacts.py |
| 分页查询子部门，不过滤管理范围，列表分页 | `list_department_children_by_page_meeting` | POST | - | contacts.py |
| 查询子部门数量 | `get_children_departments_count_meeting` | GET | - | contacts.py |
| 查询部门用户数量 | `get_department_users_count_meeting` | GET | - | contacts.py |
| 批量查询用户部门信息 | `get_user_departments_by_uid_meeting` | POST | - | contacts.py |
| 列表分页查询子部门基本信息, 不过滤管理范围，列表分页 | `page_list_department_base_info_child_meeting` | POST | - | contacts.py |
| 创建根部门下的子部门(会议专用) | `create_root_child_department_meeting` | POST | `/internal/meeting/contacts/departments/root/create_child` | contacts.py |
| 分页查询部门下的用户基本信息，列表分页 | `list_department_users_base_info_by_page_meeting` | POST | - | contacts.py |
| 游标分页查询部门下的用户基本信息，游标分页 | `list_department_user_base_info_by_cursor_meeting` | POST | - | contacts.py |
| 游标分页查询子部门基本信息，不过滤管理范围，游标分页 | `list_department_children_base_info_by_cursor_meeting` | POST | - | contacts.py |
| 会议部门搜索使用接口 | `search_departments_meeting` | GET | `/internal/meeting/contacts/departments/search` | contacts.py |
| 创建用户 | `create_user` | POST | `/openapi/v2/contacts/users` | user.py |
| 删除用户 | `delete_user` | DELETE | - | user.py |
| 查询用户， 数据查询幂等性处理 | `get_user_info_internal` | POST | `/internal/meeting/contacts/users/direct/list_union_id_by_condition` | user.py |
| 查询用户， 数据查询幂等性处理 | `list_union_id_by_condition_internal` | POST | `/internal/meeting/contacts/users/direct/list_union_id_by_condition` | user.py |
| 获取租户详情-API | `get_self_v3` | GET | `/v1/authn:get_self_v3` | users.py |
| 游标查询部门下用户信息，过滤管理范围-V2 | `find_by_department_of_user_openapi_v2` | POST | `/openapi/v2/contacts/users/management/find_by_department` | users.py |
| 启用用户接口 | `enable_user_ai` | POST | - | self_app_contacts_users.py |
| 批量停用用户接口 | `batch_disable_users_ai` | POST | `/openapi/v1/contacts/users/batch_disable` | self_app_contacts_users.py |
| 更新用户接口 | `update_user_ai` | PATCH | - | self_app_contacts_users.py |

---

## 接口路径速查

| 接口路径 | HTTP方法 | 功能描述 | 接口方法名 |
|---------|---------|---------|-----------|
| `/admin/v1/accounts` | GET | 获取企业根部门信息 | `list_accounts_admin_v1` |
| `/admin/v1/userinfo` | GET | 查看用户详情 | `get_user_v1` |
| `/admin/v1/userinfo` | GET | 获取用户信息 | `get_user_info` |
| `/admin/v1/users` | POST | 停用用户 | `disable_user_v1` |
| `/admin/v1/users` | GET | 管理界面-搜索用户------2025.08.14  该接口确定后期不维护，除了本身该接口的拨测用例，其他都已替换为新的接口 | `query_users_v1` |
| `/admin/v1/users/beginnerGuide/modules` | GET | 查询新手指南 | `get_beginner_guide_modules_v1` |
| `/admin/v1/users:batchDisable` | POST | 批量禁用用户 | `disable_user_batch_api_v1` |
| `/admin/v2/account/cos/set_cookie` | GET | 获取cos-token信息 | `get_cos_token` |
| `/admin/v2/account/definition` | POST | 管理员启用 or 停用部门邀请信息 | `enable_or_disable_department_invitation` |
| `/admin/v2/account/definition` | GET | 查询企业配置 | `get_enterprise_config` |
| `/admin/v2/account/definition/update` | PATCH | 更新企业配置 | `update_enterprise_config` |
| `/admin/v2/contacts/users/excel/upload` | POST | 通过Excel批量上传用户 | `upload_users_by_excel` |
| `/admin/v2/contacts/users/export` | GET | 获取上传任务执行状态 | `get_status_of_uploading_task` |
| `/admin/v2/contacts/users/export` | POST | 下载用户excel | `download_users_v2` |
| `/admin/v2/users` | GET | 获取用户列表 | `query_users_v2` |
| `/admin/v2/users` | POST | 创建企业用户 | `create_user_v2` |
| `/admin/v2/users` | POST | 创建用户-Admin V2 | `create_user_admin_v2` |
| `/admin/v2/users/batch_move_departments` | POST | 批量转移企业账户 | `batch_move_user_to_departments_v2` |
| `/admin/v2/users/logoff_by_self` | DELETE | 退出企业 | `logoff_by_self_v2` |
| `/admin/v2/users/selective/{}` | PATCH | 更新用户(支持筛选字段更新) | `update_user_selective_v2` |
| `/admin/v2/users/selfUserName` | GET | 查询企业下某个部门总人数 | `get_department_users_nums_v3` |
| `/admin/v2/users/selfUserName` | PATCH | 个人中心更新当前登录人名字 | `update_self_user_name_v2` |
| `/admin/v2/users:batchDelete` | POST | 批量删除企业账户 | `delete_user_batch_v2` |
| `/admin/v2/users:batchDelete` | POST | 重置用户密码 | `reset_password_admin_v3` |
| `/admin/v2/users:batchDelete` | POST | 批量删除企业账户 | `batch_delete_user` |
| `/admin/v2/users:batch_enable` | POST | 批量启用用户 | `batch_enable_users_of_admin_v3` |
| `/admin/v2/users:find_by_department` | GET | 大租户下的通讯录游标分页查询 | `page_query_department_users_v2` |
| `/api/v1/accounts/apps` | POST | 退出企业 | `sign_off_user_by_account_id_v1` |
| `/api/v1/accounts/apps` | GET | 查询企业应用列表 | `get_accounts_apps_v3` |
| `/api/v1/apps/visibility/get_by_entity` | POST | 查询实体命中了哪些应用可用范围 | `post_apps_visibility_by_entity_v3` |
| `/api/v1/contacts/departments/invitations/approvals` | POST | 查询部门邀请审批列表-游标分页 | `query_approval_list_by_department_invite` |
| `/api/v1/contacts/departments/invitations/approvals/count` | GET | 权限3合1接口 - 查询用户角色权限信息 | `get_user_role_access_3in1` |
| `/api/v1/contacts/departments/invitations/approvals/count` | GET | 获取企业邀请审批数量 | `get_count_of_contacts_departments_invitations_approvals_v3` |
| `/api/v1/contacts/departments/invitations/approvals/search` | POST | 搜索部门邀请审批数据 | `search_approval_list_by_department_invite` |
| `/api/v1/contacts/users/apps/assign` | POST | 分配应用可用范围(场景：组织构架-编辑人员-分配许可) | `post_apps_visibility_assign_v3` |
| `/api/v1/permissions/users/apps/manage_scope` | GET | 查询用户应用管理范围 | `get_users_apps_manage_scope_v3` |
| `/api/v1/user/rolebindings` | GET | 查询用户绑定的角色列表 | `list_user_bound_roles_v3` |
| `/api/v1/users/batch_delete` | DELETE | 批量删除企业账户（v3） | `delete_user_batch_v3` |
| `/api/v1/users/batch_disable` | POST | 批量禁用用户 | `disable_user_batch_v1` |
| `/api/v1/users/batch_disable` | POST | 启用用户 | `enable_users_of_admin_v3` |
| `/api/v1/users/batch_disable` | POST | 停用用户 | `disable_users_of_admin_v3` |
| `/api/v1/users/inactivate/batch_invite` | POST | 批量发送激活邀请 | `batch_invite_inactivate_users` |
| `/api/v1/users/inactivate/count` | GET | 查询企业未激活人数 | `get_inactivate_users_count` |
| `/callback/v1/events/search` | POST | 搜索事件中心回调记录-internal | `search_event_center_callback` |
| `/cursor-encode` | GET | 通过union_id获取用户的page_token | `get_page_token_by_union_id` |
| `/internal/meeting/contacts/accounts/users/search` | POST | 高级搜索会议使用接口 | `web_users_search_meeting` |
| `/internal/meeting/contacts/departments/batch_get` | POST | 批量查询部门信息 | `batch_get_department_info_meeting` |
| `/internal/meeting/contacts/departments/root/create_child` | POST | 创建根部门下的子部门(会议专用) | `create_root_child_department_meeting` |
| `/internal/meeting/contacts/departments/search` | GET | 会议部门搜索使用接口 | `search_account_department_meeting` |
| `/internal/meeting/contacts/departments/search` | GET | 会议部门搜索使用接口 | `search_departments_meeting` |
| `/internal/meeting/contacts/users/deleted_departments/batch_get` | POST | 批量查询企业已删除用户部门信息 | `batch_get_deleted_users_departments_meeting` |
| `/internal/meeting/contacts/users/department_search` | GET | 通过部门模糊搜索成员 | `department_search_user_internal` |
| `/internal/meeting/contacts/users/department_search` | GET | 通过部门模糊搜索成员 | `department_search_user_v3_api_internal` |
| `/internal/meeting/contacts/users/departments/batch_get` | POST | 批量查询企业用户部门信息 | `batch_get_users_departments_meeting` |
| `/internal/meeting/contacts/users/direct/list_union_id_by_condition` | POST | 查询用户， 数据查询幂等性处理 | `get_user_info_internal` |
| `/internal/meeting/contacts/users/direct/list_union_id_by_condition` | POST | 查询用户， 数据查询幂等性处理 | `list_union_id_by_condition_internal` |
| `/internal/meeting/contacts/users/restore` | POST | 恢复用户-internal | `restore_user_internal` |
| `/internal/meeting/contacts/users/search` | GET | 端内通讯录搜索-meeting | `search_user_meeting` |
| `/internal/openapi/v2/contacts/users` | POST | 创建用户 | `create_user_internal_openapi` |
| `/internal/openapi/v2/contacts/users/cross_batch` | POST | 批量查询企业用户信息(支持跨租户)-internal | `batch_get_cross_account_users_internal` |
| `/internal/openapi/v2/contacts/users/cross_batch` | POST | 批量查询企业用户信息(支持跨租户)-internal | `cross_batch_get_user_info_internal` |
| `/internal/openapi/v2/contacts/users/deleted` | GET | 批量分页获取已删除用户-internal | `list_delete_account_user_internal` |
| `/internal/openapi/v2/contacts/users/deleted/search` | GET | 模糊搜索已删除的用户列表-internal | `search_delete_account_user_internal` |
| `/internal/openapi/v2/contacts/users/deleted_by_alias_ids` | POST | 通过alisIds批量查询已删除用户的unionid | `get_users_deleted_by_alias_ids` |
| `/internal/openapi/v2/contacts/users/find_by_department` | GET | 查询部门直属用户信息-internal_openapi | `page_query_department_users_internal_api` |
| `/internal/openapi/v2/contacts/users/find_by_department` | GET | 查询部门直属用户信息-internal | `page_query_department_users_internal` |
| `/internal/openapi/v2/contacts/users/find_by_department/order` | GET | 按照order 分页查询部门用户-internal | `find_by_department_by_order_internal` |
| `/internal/openapi/v2/contacts/users/find_by_department/order` | GET | 查询部门直属用户信息（带排序）-internal | `page_query_department_users_order_internal` |
| `/internal/openapi/v2/contacts/users/re_entry_user` | POST | 离职用户恢复-internal | `re_entry_user_internal` |
| `/internal/openapi/v2/contacts/users/re_entry_user` | POST | 离职用户恢复-internal openapi | `re_entry_user_internal_openapi` |
| `/openapi/v1/contacts/users/batch_disable` | POST | 私有化启用用户测试-API | `enable_user_api` |
| `/openapi/v1/contacts/users/batch_disable` | POST | 私有化停用用户测试-API | `batch_disable_user_api` |
| `/openapi/v1/users` | POST | 创建用户 | `create_user_api_v1` |
| `/openapi/v1/users` | POST | 停用用户 | `disable_user_api_v1` |
| `/openapi/v1/users` | GET | 管理界面-搜索用户 | `query_users_api_v1` |
| `/openapi/v1/users/beginnerGuide/modules` | GET | 查询新手指南 | `get_beginner_guide_modules_api_v1` |
| `/openapi/v2/contacts/users` | POST | 通讯录创建企业用户-API | `create_user_api` |
| `/openapi/v2/contacts/users` | POST | 创建用户-API | `create_account_user_api` |
| `/openapi/v2/contacts/users` | POST | 创建用户 | `create_user` |
| `/openapi/v2/contacts/users/accessibility/check` | POST | 通讯录隐藏规则校验 | `check_login_accessibility_api` |
| `/openapi/v2/contacts/users/batch_query_condtion` | POST | 批量根据条件查询企业用户信息 | `batch_query_condtion_user_info_api` |
| `/openapi/v2/contacts/users/count` | GET | 获取企业用户数量 | `get_user_numbers_of_crop_by_openapi` |
| `/openapi/v2/contacts/users/cross_batch` | GET | 通讯录查询企业用户-API | `get_account_user_api` |
| `/openapi/v2/contacts/users/cross_batch` | POST | 通讯录批量查询企业用户(支持跨租户)-api | `cross_batch_get_user_info_api` |
| `/openapi/v2/contacts/users/deleted` | GET | 通讯录查询已删除的用户列表-API | `get_delete_user_api` |
| `/openapi/v2/contacts/users/deleted/search` | GET | 通讯录模糊搜索删除用户-API | `search_delete_user_api` |
| `/openapi/v2/contacts/users/find_by_department` | GET | 查询部门直属用户信息-api | `page_query_department_users_api` |
| `/openapi/v2/contacts/users/find_by_department/order` | GET | 批量获取部门用户-API | `find_by_department_by_order_v2` |
| `/openapi/v2/contacts/users/management/find_by_department` | POST | 游标查询部门下用户信息，过滤管理范围-V2 | `find_by_department_of_user_openapi_v2` |
| `/openapi/v2/contacts/users/search` | GET | 通讯录模糊搜索用户列表-api | `contacts_users_search_api` |
| `/openapi/v1/contacts/users` | POST | 创建用户-V3 | `create_user_openapi_v3` |
| `/openapi/v1/contacts/users/batch_disable` | POST | 批量停用用户接口 | `batch_disable_users_ai` |
| `/openapi/v1/contacts/users/batch_query_condition` | POST | 批量查询企业用户信息 | `query_users_by_condition_openapi_v3` |
| `/openapi/v1/contacts/users/deleted/search` | GET | 模糊搜索已删除的用户列表 | `search_delete_account_user_v3_api` |
| `/openapi/v1/contacts/users/department_search` | GET | 通过部门模糊搜索成员 | `department_search_user_v3_api` |
| `/openapi/v1/contacts/users/management/batch_query_condition` | GET | 查询企业用户（management 接口，按管理范围过滤） | `get_user_info_management_v3` |
| `/openapi/v1/contacts/users/management/batch_query_condition` | POST | 批量条件查询用户（management 接口，按管理范围过滤） | `query_users_by_condition_management_v3` |
| `/openapi/v1/contacts/users/management/search` | GET | 模糊搜索用户（management 接口，按管理范围过滤） | `search_user_management_v3` |
| `/openapi/v1/contacts/users/search` | GET | 通讯录模糊搜索用户列表 | `search_user_v3_api` |
| `/openapi/v1/contacts/users/search` | GET | 获取企业用户详情 | `get_user_info_openapi_v3` |
| `/openapi/v1/contacts/users/search` | GET | 模糊搜索用户 | `search_users_by_condition_openapi_v3` |
| `/user/v1/user/enterprise/password:generate` | POST | 重置并获取用户密码 | `generate_user_password_v1` |
| `/user/v1/user/enterprise/password:generate` | POST | 生成企业账号随机密码 | `generate_enterprise_password` |
| `/user/v1/user/enterprise/password:url_reset` | POST | 重置链接重置租户账号密码 | `url_reset_for_password` |
| `/user/v1/user/enterprise/password_reset_url_check` | GET | 跳转到邀请页面 | `go_redirect_url_of_handshake` |
| `/user/v1/user/enterprise/password_reset_url_check` | POST | 重置链接重置租户账号密码 | `password_reset_url_check` |
| `/v1/auth/invitations/process` | POST | 成员通过邀请加入部门 | `member_join_department_by_invite` |
| `/v1/auth/invitations/sms:send` | POST | 加入部门页面-发送短信验证码 | `send_sms_code_by_join_department` |
| `/v1/authn:get_self_v3` | GET | 获取租户详情-API | `get_self_v3` |
| `/v1/userinfo` | POST | 启用用户 | `enable_user_v1` |
| `/v1/userinfo` | GET | 获取B端用户信息 | `get_userinfo_v1` |

---

## 来源文件

- ✅ `libs/interfaces/cgi_function/cgi_admin/users.py`
- ✅ `libs/interfaces/api_function/openapi_function/contacts_users.py`
- ✅ `libs/interfaces/api_function/internal_openapi_function/contacts_users.py`
- ✅ `libs/interfaces/api_function/openapi_function/openapi_v1/users.py`
- ✅ `libs/interfaces/api_function/internal_meeting_function/contacts.py`
- ✅ `libs/interfaces/api_function/internal_meeting_function/user.py`
- ✅ `libs/interfaces/api_function/openapi_function/users.py`
- ✅ `libs/interfaces/api_function/openapi_function/self_app_contacts_users.py`
