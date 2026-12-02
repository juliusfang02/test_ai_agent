# 账号管理 - 接口术语集

> **模块说明**：企业账号（租户）管理相关接口，包括账号信息查询、更新、联系人管理等
> **生成时间**：2026-04-03 14:59:09
> **接口总数**：97
> **来源文件**：6 个接口文件

---

## 接口术语列表

| 术语（功能描述） | 接口方法名 | HTTP方法 | 接口路径 | 来源文件 |
|----------------|-----------|---------|---------|---------|
| 查看租户信息-v2 | `get_account_info_v2` | GET | `/admin/v2/account` | account.py |
| 更新企业信息-v2 | `update_account_info_v2` | PATCH | `/admin/v2/account` | account.py |
| 获取企业联系人列表 | `list_account_contacts_v2` | GET | `/admin/v2/account/contacts` | account.py |
| 新增企业联系人 | `create_account_contacts` | POST | `/admin/v2/account` | account.py |
| 删除企业联系人 | `delete_account_contacts` | DELETE | - | account.py |
| 更新企业联系人 | `update_account_contacts` | PATCH | `/admin/v2/account/enterpriseSizes` | account.py |
| 获取租户常量企业规模 | `get_account_enterprise_sizes` | GET | `/admin/v2/account/enterpriseSizes` | account.py |
| 获取租户常量行业类型 | `get_account_industry_types` | GET | `/admin/v2/account/industryTypes` | account.py |
| 企业认证申请 | `account_certify_apply` | POST | `/admin/v2/account/certify/apply` | account.py |
| 获取腾讯云认证state | `get_state_of_certify_v2` | GET | `/admin/v2/account/certify/state` | account.py |
| 查询草稿 | `get_draft_of_certify_v2` | GET | `/admin/v2/account/certify/draft?certify_type={}` | account.py |
| 企业认证信息授权 | `account_certify_authorize` | PUT | `/admin/v2/account/certify/authorize` | account.py |
| 企业认证上传图片 | `account_certify_img_upload` | POST | `/admin/v2/account/certify/img:upload` | account.py |
| 查询企业认证授权信息 | `get_certification_of_authorization_v2` | GET | `/admin/v1/account` | account.py |
| 查看租户信息-v1 | `query_account_info_v1` | GET | `/admin/v1/account` | account.py |
| 更新企业信息-v1 | `update_account_info_v1` | PATCH | `/admin/v1/account` | account.py |
| 更新企业信息-v1 | `update_account_v1` | PATCH | `/admin/v1/account` | account.py |
| 查询租户自建应用-v1 | `get_account_apps_info_v1` | GET | `/admin/v1/account/certifications` | account.py |
| 获取企业证书-v1 | `get_account_certifications_v1` | GET | `/admin/v1/account/certifications` | account.py |
| 获取通讯录规则列表-v1 | `get_account_rules_v1` | GET | `/admin/v1/account/rules` | account.py |
| 创建通讯录规则-v1 | `create_account_rules_v1` | POST | `/admin/v1/account/rules` | account.py |
| 删除通讯录规则-v1 | `delete_account_rules_v1` | DELETE | `/admin/v1/account/settings` | account.py |
| 获取租户级配置-v1 | `get_account_settings_v1` | GET | `/admin/v1/account/settings` | account.py |
| 获取个人账户关联租户-v1 | `get_accounts` | GET | `/admin/v1/accounts` | account.py |
| 获取/搜索管理员列表-v1 | `get_administrators` | GET | `/admin/v1/administrators` | account.py |
| 创建企业并绑定账号 | `create_account` | POST | `/v1/accounts` | account.py |
| 获取个人账户关联企业 | `get_accounts_for_authn_v1` | GET | `/v1/authn/accounts` | account.py |
| 企业认证:营业执照二维码 | `get_certify_of_account` | GET | `/admin/v2/account/certify/qr` | account.py |
| 查询应用管理范围 | `get_apps_scopes` | GET | - | account.py |
| 查询应用详情（包含数据权限信息） | `get_app_scope_detail` | GET | `/api/v1/account` | account.py |
| 获取企业信息 | `get_admin_account_v3` | GET | `/api/v1/account` | account.py |
| 获取应用配置 | `get_app_config_by_type` | GET | `/api/v1/accounts/uin` | account.py |
| 获取企业UIN信息-v3 | `get_accounts_uin_v3` | POST | `/api/v1/accounts/uin` | account.py |
| 开通企业应用 | `open_app_info_v3` | POST | `/admin/v2/account/contacts` | account.py |
| 新增企业联系人 | `create_account_contacts_v2` | POST | `/admin/v2/account/contacts` | account.py |
| 删除指定企业联系人 | `delete_account_contacts_v2` | DELETE | `/api/v1/accounts/uin` | account.py |
| 创建企业关联账号-v3 | `create_uin_for_account_v3` | POST | `/api/v1/accounts/uin` | account.py |
| 获取认证账户信息 | `get_authenticated_accounts` | GET | `/admin/v2/account/certify/qr/status` | account.py |
| 获取扫码状态 | `get_status_of_certification_v2` | GET | `/admin/v2/account/certify/qr/status` | account.py |
| 校验企业简称 | `check_simple_name_of_account_v2` | GET | `/api/v1/account` | account.py |
| 查看企业信息-v3 | `get_account_info_v3` | GET | `/api/v1/account` | account.py |
| 获取营业执照信息-v3 | `get_ocr_of_certification` | GET | `/admin/v2/account/certify/apply_or_draft` | account.py |
| 创建企业注册草稿-v3 | `apply_draft_for_certification_v2` | POST | `/admin/v2/account/certify/apply_or_draft` | account.py |
| 企业认证-v3 | `get_qr_of_certification` | GET | `/admin/v2/account/certify/authorize` | account.py |
| 企业认证信息授权 | `account_certify_authorize_v2` | PUT | `/admin/v2/account/certify/authorize` | account.py |
| 取消企业认证授权 | `delete_certify_authorize_v2` | DELETE | `/admin/v2/account/certify/authorize` | account.py |
| 查询已提交申请信息 需脱敏 | `get_account_certify_apply` | GET | `/admin/v2/account/certify/apply` | account.py |
| 创建企业联系人 | `batch_create_account_contact_api` | POST | `/openapi/v2/accounts/contacts` | accounts.py |
| 通讯录修改企业联系人 | `update_account_contact_api` | PATCH | `/openapi/v2/accounts/contacts` | accounts.py |
| 通讯录删除企业联系人 | `delete_account_contact_api` | DELETE | `/openapi/v2/accounts/contacts` | accounts.py |
| 通讯录查询企业联系人 | `get_account_contacts_api` | GET | `/openapi/v2/accounts/contacts` | accounts.py |
| 批量添加标签 | `save_tag_api` | POST | `/openapi/v2/account/users/tag` | accounts.py |
| 批量获取标签 | `get_tag_api` | POST | `/openapi/v2/account/users/tag/batch_get` | accounts.py |
| 批量删除标签 | `delete_tag_api` | DELETE | `/openapi/v2/account/users/tag` | accounts.py |
| 查询企业信息 | `get_accounts_openapi_v3` | GET | `/openapi/v1/accounts` | accounts.py |
| 查询企业信息(包含解散企业、开通的套件应用) | `get_account_info_internal` | GET | `/internal/safe/contacts/users` | accounts.py |
| 支持通过account_uid查询团队信息和团队成员信息（需要包含已解散的企业）给安全团队 | `get_safe_user_internal` | GET | `/internal/safe/contacts/users` | accounts.py |
| 检查域名是否可用 | `check_domain_v2` | GET | `/openapi/v2/accounts/domain/check` | accounts.py |
| 企业换绑三方id | `rebind_account_outer_id_internal` | POST | `/internal/openapi/v2/accounts/rebind_outer_id` | accounts.py |
| 企业标识设置 | `apps_definition` | POST | `/internal/openapi/v2/account/definition` | accounts.py |
| 获取腾讯云关联账号UIN | `get_uin_internal` | POST | `/internal/openapi/v1/accounts/uin` | accounts.py |
| 获取目标系统关联账号免登腾讯云的免登链接 | `get_shadow_account_sso_link_openapi_v3` | POST | `/internal/openapi/v1/accounts/applications/sso` | accounts.py |
| 访问关联账号免登链接 | `access_shadow_account_sso_link` | GET | `/internal/person/v1/accounts/app_open_available` | accounts.py |
| 查询企业账号列表（关联个人账户） | `get_linked_person_accounts_v3_ai` | GET | `/internal/person/v1/accounts/app_open_available` | accounts.py |
| 企业换绑三方id | `open_app_by_channel_v3_new` | POST | `/internal/openapi/v1/accounts/applications/open_by_channel` | accounts.py |
| 删除账户应用 | `delete_account_application_v3_ai` | DELETE | `/internal/openapi/v1/accounts/applications` | accounts.py |
| 获取企业开通码（创建空企业码） | `get_registration_code_v3` | GET | `/internal/openapi/v1/accounts/applications/registration_code` | accounts.py |
| 更新企业注册码（灌入企业信息） | `update_registration_code_v3` | PATCH | `/internal/openapi/v1/accounts/applications/registration_code` | accounts.py |
| 检查企业数量是否超过限制 | `check_accounts_limit_v3` | GET | `/authz/v1/accounts/check_limit` | accounts.py |
| 创建企业码 | `create_registration_code_v3` | POST | `/authz/v1/accounts/registration_code` | accounts.py |
| 获取企业元数据（企业规模和行业类型） | `get_account_metadata_v3` | GET | `/authz/v1/accounts/metadata` | accounts.py |
| 获取可开通应用的企业列表 | `list_accounts_for_app_activation_v3` | GET | `/authz/v1/accounts/app_activation_available` | accounts.py |
| 创建企业（组件用，返回企业码） | `create_account_v3` | POST | `/authz/v1/accounts/create` | accounts.py |
| 保存企业版本配置 | `save_platform_version_internal` | POST | `/internal/openapi/v2/account/definition/save_platform_version` | accounts.py |
| 按照条件校验企业信息 | `check_by_condition_internal` | POST | `/internal/openapi/v2/account/domain/check_by_condition` | accounts.py |
| 内部账号用户申请开通企业应用 | `internal_account_user_open_app` | POST | `/internal/openapi/v1/accounts/open_application` | accounts.py |
| 平台版本升降配接口 | `upgrade_account_platform_plan` | PATCH | `/internal/openapi/v1/accounts/platform/upgrade_plan` | accounts.py |
| 应用版本升降配 | `upgrade_account_app_plan` | PUT | `/internal/openapi/v1/accounts/applications/upgrade_plan` | accounts.py |
| 获取应用SSO信息-API | `get_applications_sso_api` | POST | `/internal/openapi/v1/accounts/applications/sso` | accounts.py |
| 绿色通道个人认证-API | `save_personal_account_job_certify_info` | POST | `/internal/person/v1/account/personal/certify/save_personal_account_job_certify_info` | accounts.py |
| 企业换绑三方id | `open_app_by_channel_v3` | POST | `/internal/openapi/v1/accounts/applications/open_by_channel` | openapi_v3_account_internal.py |
| 检查开通结果 | `check_open_by_channel_v3` | POST | `/internal/openapi/v1/accounts/applications/open_by_channel/check` | openapi_v3_account_internal.py |
| 平台版本升降配 | `upgrade_account_platform_plan` | PATCH | `/internal/openapi/v1/accounts/platform/upgrade_plan` | openapi_v3_account_internal.py |
| 应用版本升降配 | `upgrade_account_app_plan` | PUT | `/internal/openapi/v1/accounts/applications/upgrade_plan` | openapi_v3_account_internal.py |
| 删除账户应用 | `delete_account_application_v3` | DELETE | `/internal/openapi/v1/accounts/applications` | openapi_v3_account_internal.py |
| 个人账户创建企业 | `creat_account_internal_v2` | POST | `/internal/openapi/v2/account` | openapi_v3_account_internal.py |
| 获取租户信息 | `query_account_info_api_v1` | GET | `/openapi/v1/account` | account.py |
| 更新租户信息 | `update_account_info_api_v1` | PATCH | `/openapi/v1/account` | account.py |
| 获取租户级配置 | `get_account_settings_api_v1` | GET | `/openapi/v1/account/settings` | account.py |
| 更新租户邮箱域名 | `update_domain_of_email_api_v1` | PATCH | `/openapi/v1/account/emailDomain` | account.py |
| 查询企业部门数量 | `get_departments_count_meeting` | GET | `/internal/meeting/account/departments/count` | account.py |
| 查询企业部门数量 | `get_account_department_count_meeting` | GET | `/internal/meeting/account/departments/count` | account.py |
| 查询子部门列表(游标), 不过滤管理范围，游标分页 | `list_account_department_by_cursor_meeting` | POST | `/internal/meeting/account/departments/list_by_condition` | account.py |
| 查询子部门列表(游标), 不过滤管理范围，游标分页 | `query_departments_list_by_condition_meeting` | POST | `/internal/meeting/account/departments/list_by_condition` | account.py |
| 分页查询企业部门，不过滤管理范围，列表分页 | `page_list_department_by_uid_meeting` | POST | `/internal/meeting/account/departments/page/list_by_condition` | account.py |
| 查询子部门列表(分页), 不过滤管理范围，列表分页 | `query_departments_page_list_by_condition_meeting` | POST | `/internal/meeting/account/departments/page/list_by_condition` | account.py |
| 游标分页查询企业部门基本信息，不过滤管理范围，游标分页 | `list_account_department_base_info_by_cursor_meeting` | POST | `/internal/meeting/account/departments/list_base_info_by_condition` | account.py |

---

## 接口路径速查

| 接口路径 | HTTP方法 | 功能描述 | 接口方法名 |
|---------|---------|---------|-----------|
| `/admin/v1/account` | GET | 查询企业认证授权信息 | `get_certification_of_authorization_v2` |
| `/admin/v1/account` | GET | 查看租户信息-v1 | `query_account_info_v1` |
| `/admin/v1/account` | PATCH | 更新企业信息-v1 | `update_account_info_v1` |
| `/admin/v1/account` | PATCH | 更新企业信息-v1 | `update_account_v1` |
| `/admin/v1/account/certifications` | GET | 查询租户自建应用-v1 | `get_account_apps_info_v1` |
| `/admin/v1/account/certifications` | GET | 获取企业证书-v1 | `get_account_certifications_v1` |
| `/admin/v1/account/rules` | GET | 获取通讯录规则列表-v1 | `get_account_rules_v1` |
| `/admin/v1/account/rules` | POST | 创建通讯录规则-v1 | `create_account_rules_v1` |
| `/admin/v1/account/settings` | DELETE | 删除通讯录规则-v1 | `delete_account_rules_v1` |
| `/admin/v1/account/settings` | GET | 获取租户级配置-v1 | `get_account_settings_v1` |
| `/admin/v1/accounts` | GET | 获取个人账户关联租户-v1 | `get_accounts` |
| `/admin/v1/administrators` | GET | 获取/搜索管理员列表-v1 | `get_administrators` |
| `/admin/v2/account` | GET | 查看租户信息-v2 | `get_account_info_v2` |
| `/admin/v2/account` | PATCH | 更新企业信息-v2 | `update_account_info_v2` |
| `/admin/v2/account` | POST | 新增企业联系人 | `create_account_contacts` |
| `/admin/v2/account/certify/apply` | POST | 企业认证申请 | `account_certify_apply` |
| `/admin/v2/account/certify/apply` | GET | 查询已提交申请信息 需脱敏 | `get_account_certify_apply` |
| `/admin/v2/account/certify/apply_or_draft` | GET | 获取营业执照信息-v3 | `get_ocr_of_certification` |
| `/admin/v2/account/certify/apply_or_draft` | POST | 创建企业注册草稿-v3 | `apply_draft_for_certification_v2` |
| `/admin/v2/account/certify/authorize` | PUT | 企业认证信息授权 | `account_certify_authorize` |
| `/admin/v2/account/certify/authorize` | GET | 企业认证-v3 | `get_qr_of_certification` |
| `/admin/v2/account/certify/authorize` | PUT | 企业认证信息授权 | `account_certify_authorize_v2` |
| `/admin/v2/account/certify/authorize` | DELETE | 取消企业认证授权 | `delete_certify_authorize_v2` |
| `/admin/v2/account/certify/draft?certify_type={}` | GET | 查询草稿 | `get_draft_of_certify_v2` |
| `/admin/v2/account/certify/img:upload` | POST | 企业认证上传图片 | `account_certify_img_upload` |
| `/admin/v2/account/certify/qr` | GET | 企业认证:营业执照二维码 | `get_certify_of_account` |
| `/admin/v2/account/certify/qr/status` | GET | 获取认证账户信息 | `get_authenticated_accounts` |
| `/admin/v2/account/certify/qr/status` | GET | 获取扫码状态 | `get_status_of_certification_v2` |
| `/admin/v2/account/certify/state` | GET | 获取腾讯云认证state | `get_state_of_certify_v2` |
| `/admin/v2/account/contacts` | GET | 获取企业联系人列表 | `list_account_contacts_v2` |
| `/admin/v2/account/contacts` | POST | 开通企业应用 | `open_app_info_v3` |
| `/admin/v2/account/contacts` | POST | 新增企业联系人 | `create_account_contacts_v2` |
| `/admin/v2/account/enterpriseSizes` | PATCH | 更新企业联系人 | `update_account_contacts` |
| `/admin/v2/account/enterpriseSizes` | GET | 获取租户常量企业规模 | `get_account_enterprise_sizes` |
| `/admin/v2/account/industryTypes` | GET | 获取租户常量行业类型 | `get_account_industry_types` |
| `/api/v1/account` | GET | 查询应用详情（包含数据权限信息） | `get_app_scope_detail` |
| `/api/v1/account` | GET | 获取企业信息 | `get_admin_account_v3` |
| `/api/v1/account` | GET | 校验企业简称 | `check_simple_name_of_account_v2` |
| `/api/v1/account` | GET | 查看企业信息-v3 | `get_account_info_v3` |
| `/api/v1/accounts/uin` | GET | 获取应用配置 | `get_app_config_by_type` |
| `/api/v1/accounts/uin` | POST | 获取企业UIN信息-v3 | `get_accounts_uin_v3` |
| `/api/v1/accounts/uin` | DELETE | 删除指定企业联系人 | `delete_account_contacts_v2` |
| `/api/v1/accounts/uin` | POST | 创建企业关联账号-v3 | `create_uin_for_account_v3` |
| `/authz/v1/accounts/app_activation_available` | GET | 获取可开通应用的企业列表 | `list_accounts_for_app_activation_v3` |
| `/authz/v1/accounts/check_limit` | GET | 检查企业数量是否超过限制 | `check_accounts_limit_v3` |
| `/authz/v1/accounts/create` | POST | 创建企业（组件用，返回企业码） | `create_account_v3` |
| `/authz/v1/accounts/metadata` | GET | 获取企业元数据（企业规模和行业类型） | `get_account_metadata_v3` |
| `/authz/v1/accounts/registration_code` | POST | 创建企业码 | `create_registration_code_v3` |
| `/internal/meeting/account/departments/count` | GET | 查询企业部门数量 | `get_departments_count_meeting` |
| `/internal/meeting/account/departments/count` | GET | 查询企业部门数量 | `get_account_department_count_meeting` |
| `/internal/meeting/account/departments/list_base_info_by_condition` | POST | 游标分页查询企业部门基本信息，不过滤管理范围，游标分页 | `list_account_department_base_info_by_cursor_meeting` |
| `/internal/meeting/account/departments/list_by_condition` | POST | 查询子部门列表(游标), 不过滤管理范围，游标分页 | `list_account_department_by_cursor_meeting` |
| `/internal/meeting/account/departments/list_by_condition` | POST | 查询子部门列表(游标), 不过滤管理范围，游标分页 | `query_departments_list_by_condition_meeting` |
| `/internal/meeting/account/departments/page/list_by_condition` | POST | 分页查询企业部门，不过滤管理范围，列表分页 | `page_list_department_by_uid_meeting` |
| `/internal/meeting/account/departments/page/list_by_condition` | POST | 查询子部门列表(分页), 不过滤管理范围，列表分页 | `query_departments_page_list_by_condition_meeting` |
| `/internal/openapi/v2/account` | POST | 个人账户创建企业 | `creat_account_internal_v2` |
| `/internal/openapi/v2/account/definition` | POST | 企业标识设置 | `apps_definition` |
| `/internal/openapi/v2/account/definition/save_platform_version` | POST | 保存企业版本配置 | `save_platform_version_internal` |
| `/internal/openapi/v2/account/domain/check_by_condition` | POST | 按照条件校验企业信息 | `check_by_condition_internal` |
| `/internal/openapi/v2/accounts/rebind_outer_id` | POST | 企业换绑三方id | `rebind_account_outer_id_internal` |
| `/internal/openapi/v1/accounts/applications` | DELETE | 删除账户应用 | `delete_account_application_v3_ai` |
| `/internal/openapi/v1/accounts/applications` | DELETE | 删除账户应用 | `delete_account_application_v3` |
| `/internal/openapi/v1/accounts/applications/open_by_channel` | POST | 企业换绑三方id | `open_app_by_channel_v3_new` |
| `/internal/openapi/v1/accounts/applications/open_by_channel` | POST | 企业换绑三方id | `open_app_by_channel_v3` |
| `/internal/openapi/v1/accounts/applications/open_by_channel/check` | POST | 检查开通结果 | `check_open_by_channel_v3` |
| `/internal/openapi/v1/accounts/applications/registration_code` | GET | 获取企业开通码（创建空企业码） | `get_registration_code_v3` |
| `/internal/openapi/v1/accounts/applications/registration_code` | PATCH | 更新企业注册码（灌入企业信息） | `update_registration_code_v3` |
| `/internal/openapi/v1/accounts/applications/sso` | POST | 获取目标系统关联账号免登腾讯云的免登链接 | `get_shadow_account_sso_link_openapi_v3` |
| `/internal/openapi/v1/accounts/applications/sso` | POST | 获取应用SSO信息-API | `get_applications_sso_api` |
| `/internal/openapi/v1/accounts/applications/upgrade_plan` | PUT | 应用版本升降配 | `upgrade_account_app_plan` |
| `/internal/openapi/v1/accounts/applications/upgrade_plan` | PUT | 应用版本升降配 | `upgrade_account_app_plan` |
| `/internal/openapi/v1/accounts/open_application` | POST | 内部账号用户申请开通企业应用 | `internal_account_user_open_app` |
| `/internal/openapi/v1/accounts/platform/upgrade_plan` | PATCH | 平台版本升降配接口 | `upgrade_account_platform_plan` |
| `/internal/openapi/v1/accounts/platform/upgrade_plan` | PATCH | 平台版本升降配 | `upgrade_account_platform_plan` |
| `/internal/openapi/v1/accounts/uin` | POST | 获取腾讯云关联账号UIN | `get_uin_internal` |
| `/internal/person/v1/account/personal/certify/save_personal_account_job_certify_info` | POST | 绿色通道个人认证-API | `save_personal_account_job_certify_info` |
| `/internal/person/v1/accounts/app_open_available` | GET | 访问关联账号免登链接 | `access_shadow_account_sso_link` |
| `/internal/person/v1/accounts/app_open_available` | GET | 查询企业账号列表（关联个人账户） | `get_linked_person_accounts_v3_ai` |
| `/internal/safe/contacts/users` | GET | 查询企业信息(包含解散企业、开通的套件应用) | `get_account_info_internal` |
| `/internal/safe/contacts/users` | GET | 支持通过account_uid查询团队信息和团队成员信息（需要包含已解散的企业）给安全团队 | `get_safe_user_internal` |
| `/openapi/v1/account` | GET | 获取租户信息 | `query_account_info_api_v1` |
| `/openapi/v1/account` | PATCH | 更新租户信息 | `update_account_info_api_v1` |
| `/openapi/v1/account/emailDomain` | PATCH | 更新租户邮箱域名 | `update_domain_of_email_api_v1` |
| `/openapi/v1/account/settings` | GET | 获取租户级配置 | `get_account_settings_api_v1` |
| `/openapi/v2/account/users/tag` | POST | 批量添加标签 | `save_tag_api` |
| `/openapi/v2/account/users/tag` | DELETE | 批量删除标签 | `delete_tag_api` |
| `/openapi/v2/account/users/tag/batch_get` | POST | 批量获取标签 | `get_tag_api` |
| `/openapi/v2/accounts/contacts` | POST | 创建企业联系人 | `batch_create_account_contact_api` |
| `/openapi/v2/accounts/contacts` | PATCH | 通讯录修改企业联系人 | `update_account_contact_api` |
| `/openapi/v2/accounts/contacts` | DELETE | 通讯录删除企业联系人 | `delete_account_contact_api` |
| `/openapi/v2/accounts/contacts` | GET | 通讯录查询企业联系人 | `get_account_contacts_api` |
| `/openapi/v2/accounts/domain/check` | GET | 检查域名是否可用 | `check_domain_v2` |
| `/openapi/v1/accounts` | GET | 查询企业信息 | `get_accounts_openapi_v3` |
| `/v1/accounts` | POST | 创建企业并绑定账号 | `create_account` |
| `/v1/authn/accounts` | GET | 获取个人账户关联企业 | `get_accounts_for_authn_v1` |

---

## 来源文件

- ✅ `libs/interfaces/cgi_function/cgi_admin/account.py`
- ✅ `libs/interfaces/api_function/openapi_function/accounts.py`
- ✅ `libs/interfaces/api_function/internal_openapi_function/accounts.py`
- ✅ `libs/interfaces/api_function/internal_openapi_function/openapi_v3_account_internal.py`
- ✅ `libs/interfaces/api_function/openapi_function/openapi_v1/account.py`
- ✅ `libs/interfaces/api_function/internal_meeting_function/account.py`
