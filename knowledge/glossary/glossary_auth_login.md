# 认证登录 - 接口术语集

> **模块说明**：认证登录相关接口，包括短信登录、密码登录、SSO单点登录、JWT登录、IDP认证源配置等
> **生成时间**：2026-04-03 14:59:09
> **接口总数**：82
> **来源文件**：5 个接口文件

---

## 接口术语列表

| 术语（功能描述） | 接口方法名 | HTTP方法 | 接口路径 | 来源文件 |
|----------------|-----------|---------|---------|---------|
| 用户名密码登录 | `login_enterprise_username_by_pwd` | - | - | login.py |
| 手机密码登录 | `login_phone_by_pwd` | - | - | login.py |
| 手机验证码登录 | `login_phone_by_sms` | - | - | login.py |
| 获取加密密钥信息 | `get_encrypt_settings` | GET | `/v1/authn/encrypt_setting` | login.py |
| 加密密码信息 | `encrypt_password` | - | - | login.py |
| 加密密码信息 | `encrypt_password_with_email` | - | - | login.py |
| 加密密码信息 | `encrypt_password_with_sso` | - | - | login.py |
| idp加密密码信息 | `encrypt_password_for_idp` | POST | `/v1/authn/account` | login.py |
| 登陆某个租户 | `login_account_by_id` | POST | `/v1/authn/account` | login.py |
| 密码登录 | `login_by_enterprise_pwd` | POST | `/v1/authn/enterprise` | login.py |
| 密码登录 | `login_by_password` | POST | `/v1/authn` | login.py |
| 密码登录 | `get_access_token` | POST | `/v1/token` | login.py |
| 解析token | `get_token` | GET | `/v1/token` | login.py |
| 获取用户级token | `get_u_access_token` | - | - | login.py |
| 获取自建应用access_token接口. | `get_custom_token` | POST | - | login.py |
| 获取应用级token | `get_a_access_token` | - | - | login.py |
| 获取租户级token | `get_t_access_token` | - | - | login.py |
| 获取自建应用access_token | `get_custom_app_token` | - | - | login.py |
| 获取自建应用u_token | `get_u_token` | POST | `/v1/authn/enterprise/password:reset` | login.py |
| 重置用户密码 | `reset_password_admin_v1` | POST | `/v1/authn/enterprise/password:reset` | login.py |
| 获取当前登录用户命中的密码策略 | `get_user_password_policy` | GET | `/v1/account/user/passwordPolicy` | login.py |
| 获取图片上传token | `get_image_upload_token` | POST | `/admin/v2/account/cos/upload_token` | login.py |
| 获取邮箱验证码 | `get_verify_email_code` | POST | `/v1/notification/email_code:get` | login.py |
| 获取短信验证码 | `get_verify_sms_code` | POST | `/v1/notification/sms_code:get` | login.py |
| 验证短信验证码 | `verify_sms_code` | POST | `/v1/authn/credentials/sms:verify` | login.py |
| 发送验证码到邮箱 | `send_verification_code_to_mail` | POST | `/v1/authn/credentials/email:send` | login.py |
| 邮箱验证码登录 | `login_by_email_with_code` | POST | `/v1/authn/email` | login.py |
| 验证邮箱重置密码连接可用性 | `verify_password_reset_url` | POST | `/user/v1/user/enterprise/password_reset_url_check` | login.py |
| 验证邮箱重置密码连接可用性 | `take_handshake_with_mail` | POST | - | login.py |
| 请求邮箱邀请邀请链接 | `go_invitation_url` | GET | - | login.py |
| 发送验证码 | `send_verification_code` | POST | `/v1/authn/credentials/sms:send` | sso.py |
| 发送验证码 | `send_verification_code_for_dismiss` | POST | `/user/v1/user/sms:send` | sso.py |
| 短信验证码登录 | `login_sms` | POST | `/v1/authn/sms` | sso.py |
| 精确获取邮箱验证码（通过 verificationSessionId 精确匹配） | `exact_verify_email_code` | POST | `/v1/notification/email_code:exact` | sso.py |
| 获取短信验证码 | `exact_verify_sms_code` | POST | `/v1/notification/sms_code:exact` | sso.py |
| 获取个人账户未处理的软绑定 | `list_unhandled_handshakes` | GET | `/v1/authn/handshakes` | sso.py |
| 接受邀请 | `accept_handshakes` | POST | `/v1/authn/handshakes:accept` | sso.py |
| 拒绝邀请 | `reject_handshakes` | POST | `/v1/authn/handshakes:reject` | sso.py |
| 选择组织登录、切换登录企业 | `choose_account` | POST | `/v1/authn/account` | sso.py |
| 获取当前用户的个人信息 | `get_self_user_v2` | GET | `/v1/authn:get_self_v2` | sso.py |
| 获取当前用户的个人信息 | `get_self_user` | GET | `/v1/authn:get_self` | sso.py |
| 获取登录可访问的应用列表 | `get_apps_with_authn` | GET | `/v1/authn/apps` | sso.py |
| 安全验证手机号验证, mfa | `verify_sms_code_for_mfa` | POST | `/user/v1/user/mfa/sms:verify` | sso.py |
| 安全验证手机号发送, mfa | `send_sms_code_for_mfa` | POST | `/user/v1/user/mfa/sms:send` | sso.py |
| 根据域名前缀，获取企业登录方式 | `get_sso_uri_by_domain` | GET | - | sso.py |
| 根据域名前缀，获取企业登录方式 | `get_sso_uri_by_domain_name` | GET | - | sso.py |
| 根据邮箱后缀，获取企业登录方式 | `get_sso_uri_by_email` | GET | - | sso.py |
| 根据企业id，获取企业登录方式 | `get_sso_uri_by_account_id` | GET | `/v1/authn/self/management_access` | sso.py |
| 获取用户管理权限信息 | `get_self_management_access` | GET | `/v1/authn/self/management_access` | sso.py |
| 获取当前用户的个人信息 | `get_self_user_v3` | GET | `/v1/authn:get_self_v3` | sso.py |
| 获取登录页配置信息 | `get_login_settings` | GET | - | sso.py |
| 获取租户配置信息 | `get_settings_by_account_id` | GET | - | sso.py |
| 查询企业SSO登录认证源列表 | `get_account_sso_list` | GET | - | sso.py |
| 申请sso登录 | `apply_sso_login` | GET | - | sso.py |
| SSO发起登录 | `sso_login` | GET | - | sso.py |
| oauth2授权登录 | `oauth2_authorize_v1` | GET | - | sso.py |
| oauth2获取token：code换token | `get_oauth2_token_v1` | POST | `/oauth2/v1/token` | sso.py |
| oauth2获取用户信息：token换userinfo | `get_oauth2_userinfo_v1` | GET | `/oauth2/v1/userinfo` | sso.py |
| oauth2解析token详情 | `parse_oauth2_token_info_v1` | GET | `/oauth2/v1/token_info` | sso.py |
| 前往使用 | `take_handshakes` | POST | `/v1/authn/handshakes:take_effect` | sso.py |
| 获取手机发送的邀请链接 | `get_invitation_from_phone` | POST | `/v1/notification/sms:link` | sso.py |
| 发送邮箱验证码（邮箱人登录） | `send_email_verification_code` | POST | `/v1/authn/credentials/email:send` | sso.py |
| 邮箱验证码登录 | `login_email` | POST | `/v1/authn/email` | sso.py |
| JWT认证源登录 | `login_by_jwt_v1` | GET | - | jwt.py |
| 获取当前支持的认证源列表 | `list_idp_meta_v1` | GET | `/admin/v1/idpMeta` | idp.py |
| 获取当前支持某个认证源详情 | `get_idp_meta_v1` | GET | `/admin/v1/idps` | idp.py |
| 创建认证源 | `create_identity_provider_v1` | POST | `/admin/v1/idps` | idp.py |
| 删除认证源 | `delete_identity_provider_v1` | DELETE | `/admin/v1/idps` | idp.py |
| 获取已配置的认证源列表 | `list_identity_providers_v1` | GET | `/admin/v1/idps` | idp.py |
| 获取认证源详情 | `get_identity_providers_v1` | GET | - | idp.py |
| 更新认证源 | `update_identity_providers_v1` | - | - | idp.py |
| 启用认证源 | `enable_identity_providers_v1` | POST | - | idp.py |
| 禁用认证源 | `disable_identity_providers_v1` | POST | `/admin/v2/idp_meta/jwt/sdks` | idp.py |
| JWT SDK列表 | `get_sdks_of_jwt` | GET | `/admin/v2/idp_meta/jwt/sdks` | idp.py |
| 获取IDP列表 | `get_identities_for_idp` | GET | `/admin/v1/idps` | idp.py |
| 检查认证源是否可用 | `check_idp` | POST | - | idp.py |
| ldap类型的认证源账号密码登录 | `login_by_idp` | POST | - | idp.py |
| 启动IDP | `enable_idp` | POST | - | idp.py |
| 获取数据源实例列表 | `get_id_src_list` | GET | `/admin/v1/idSrcInstances` | id_src.py |
| 创建数据源 | `create_id_source_instance_v1` | POST | `/admin/v1/idSrcInstances` | id_src.py |
| 更新数据源配置 | `update_id_source_instance_v1` | - | - | id_src.py |
| 删除数据源 | `delete_id_source_instance_v1` | DELETE | - | id_src.py |

---

## 接口路径速查

| 接口路径 | HTTP方法 | 功能描述 | 接口方法名 |
|---------|---------|---------|-----------|
| `/admin/v1/idSrcInstances` | GET | 获取数据源实例列表 | `get_id_src_list` |
| `/admin/v1/idSrcInstances` | POST | 创建数据源 | `create_id_source_instance_v1` |
| `/admin/v1/idpMeta` | GET | 获取当前支持的认证源列表 | `list_idp_meta_v1` |
| `/admin/v1/idps` | GET | 获取当前支持某个认证源详情 | `get_idp_meta_v1` |
| `/admin/v1/idps` | POST | 创建认证源 | `create_identity_provider_v1` |
| `/admin/v1/idps` | DELETE | 删除认证源 | `delete_identity_provider_v1` |
| `/admin/v1/idps` | GET | 获取已配置的认证源列表 | `list_identity_providers_v1` |
| `/admin/v1/idps` | GET | 获取IDP列表 | `get_identities_for_idp` |
| `/admin/v2/account/cos/upload_token` | POST | 获取图片上传token | `get_image_upload_token` |
| `/admin/v2/idp_meta/jwt/sdks` | POST | 禁用认证源 | `disable_identity_providers_v1` |
| `/admin/v2/idp_meta/jwt/sdks` | GET | JWT SDK列表 | `get_sdks_of_jwt` |
| `/oauth2/v1/token` | POST | oauth2获取token：code换token | `get_oauth2_token_v1` |
| `/oauth2/v1/token_info` | GET | oauth2解析token详情 | `parse_oauth2_token_info_v1` |
| `/oauth2/v1/userinfo` | GET | oauth2获取用户信息：token换userinfo | `get_oauth2_userinfo_v1` |
| `/user/v1/user/enterprise/password_reset_url_check` | POST | 验证邮箱重置密码连接可用性 | `verify_password_reset_url` |
| `/user/v1/user/mfa/sms:send` | POST | 安全验证手机号发送, mfa | `send_sms_code_for_mfa` |
| `/user/v1/user/mfa/sms:verify` | POST | 安全验证手机号验证, mfa | `verify_sms_code_for_mfa` |
| `/user/v1/user/sms:send` | POST | 发送验证码 | `send_verification_code_for_dismiss` |
| `/v1/account/user/passwordPolicy` | GET | 获取当前登录用户命中的密码策略 | `get_user_password_policy` |
| `/v1/authn` | POST | 密码登录 | `login_by_password` |
| `/v1/authn/account` | POST | idp加密密码信息 | `encrypt_password_for_idp` |
| `/v1/authn/account` | POST | 登陆某个租户 | `login_account_by_id` |
| `/v1/authn/account` | POST | 选择组织登录、切换登录企业 | `choose_account` |
| `/v1/authn/apps` | GET | 获取登录可访问的应用列表 | `get_apps_with_authn` |
| `/v1/authn/credentials/email:send` | POST | 发送验证码到邮箱 | `send_verification_code_to_mail` |
| `/v1/authn/credentials/email:send` | POST | 发送邮箱验证码（邮箱人登录） | `send_email_verification_code` |
| `/v1/authn/credentials/sms:send` | POST | 发送验证码 | `send_verification_code` |
| `/v1/authn/credentials/sms:verify` | POST | 验证短信验证码 | `verify_sms_code` |
| `/v1/authn/email` | POST | 邮箱验证码登录 | `login_by_email_with_code` |
| `/v1/authn/email` | POST | 邮箱验证码登录 | `login_email` |
| `/v1/authn/encrypt_setting` | GET | 获取加密密钥信息 | `get_encrypt_settings` |
| `/v1/authn/enterprise` | POST | 密码登录 | `login_by_enterprise_pwd` |
| `/v1/authn/enterprise/password:reset` | POST | 获取自建应用u_token | `get_u_token` |
| `/v1/authn/enterprise/password:reset` | POST | 重置用户密码 | `reset_password_admin_v1` |
| `/v1/authn/handshakes` | GET | 获取个人账户未处理的软绑定 | `list_unhandled_handshakes` |
| `/v1/authn/handshakes:accept` | POST | 接受邀请 | `accept_handshakes` |
| `/v1/authn/handshakes:reject` | POST | 拒绝邀请 | `reject_handshakes` |
| `/v1/authn/handshakes:take_effect` | POST | 前往使用 | `take_handshakes` |
| `/v1/authn/self/management_access` | GET | 根据企业id，获取企业登录方式 | `get_sso_uri_by_account_id` |
| `/v1/authn/self/management_access` | GET | 获取用户管理权限信息 | `get_self_management_access` |
| `/v1/authn/sms` | POST | 短信验证码登录 | `login_sms` |
| `/v1/authn:get_self` | GET | 获取当前用户的个人信息 | `get_self_user` |
| `/v1/authn:get_self_v2` | GET | 获取当前用户的个人信息 | `get_self_user_v2` |
| `/v1/authn:get_self_v3` | GET | 获取当前用户的个人信息 | `get_self_user_v3` |
| `/v1/notification/email_code:exact` | POST | 精确获取邮箱验证码（通过 verificationSessionId 精确匹配） | `exact_verify_email_code` |
| `/v1/notification/email_code:get` | POST | 获取邮箱验证码 | `get_verify_email_code` |
| `/v1/notification/sms:link` | POST | 获取手机发送的邀请链接 | `get_invitation_from_phone` |
| `/v1/notification/sms_code:exact` | POST | 获取短信验证码 | `exact_verify_sms_code` |
| `/v1/notification/sms_code:get` | POST | 获取短信验证码 | `get_verify_sms_code` |
| `/v1/token` | POST | 密码登录 | `get_access_token` |
| `/v1/token` | GET | 解析token | `get_token` |

---

## 来源文件

- ✅ `libs/interfaces/cgi_function/cgi_admin/login.py`
- ✅ `libs/interfaces/cgi_function/cgi_admin/sso.py`
- ✅ `libs/interfaces/cgi_function/cgi_admin/jwt.py`
- ✅ `libs/interfaces/cgi_function/cgi_admin/idp.py`
- ✅ `libs/interfaces/cgi_function/cgi_admin/id_src.py`
