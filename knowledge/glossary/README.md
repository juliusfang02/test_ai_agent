# 目标系统 项目接口术语集（Glossary）

> **生成时间**：2026-04-03 14:59:09
> **模块总数**：22
> **接口总数**：836

---

## 模块索引

| 功能模块 | 接口数量 | 文件 | 模块说明 |
|---------|---------|------|---------|
| **认证登录** | 82 | [glossary_auth_login.md](glossary_auth_login.md) | 认证登录相关接口，包括短信登录、密码登录、SSO单点登录、J... |
| **账号管理** | 97 | [glossary_account.md](glossary_account.md) | 企业账号（租户）管理相关接口，包括账号信息查询、更新、联系人... |
| **用户管理** | 167 | [glossary_users.md](glossary_users.md) | 企业用户管理相关接口，包括创建用户、查询用户、更新用户、删除... |
| **部门管理** | 68 | [glossary_departments.md](glossary_departments.md) | 企业部门管理相关接口，包括创建部门、查询部门、更新部门、删除... |
| **角色管理** | 39 | [glossary_roles.md](glossary_roles.md) | 角色管理相关接口，包括创建角色、查询角色、更新角色、删除角色... |
| **权限管理** | 50 | [glossary_permissions.md](glossary_permissions.md) | 权限管理相关接口，包括应用权限查询、角色权限分配、权限验证等... |
| **许可证管理** | 31 | [glossary_licenses.md](glossary_licenses.md) | 许可证（License）管理相关接口，包括许可证查询、分配、... |
| **应用管理** | 35 | [glossary_apps.md](glossary_apps.md) | 应用管理相关接口，包括应用创建、配置、授权、自建应用管理等... |
| **用户组管理** | 36 | [glossary_user_group.md](glossary_user_group.md) | 用户组管理相关接口，包括用户组创建、查询、更新、删除、成员管... |
| **个人账户管理** | 95 | [glossary_person.md](glossary_person.md) | 个人账户管理相关接口，包括个人账户提炼、绑定、换绑、解绑，以及文... |
| **隐藏规则管理** | 10 | [glossary_hide_rule.md](glossary_hide_rule.md) | 通讯录隐藏规则管理相关接口，包括隐藏规则创建、查询、更新、删... |
| **单位管理** | 12 | [glossary_units.md](glossary_units.md) | 单位（Units）管理相关接口，包括单位创建、查询、更新、删... |
| **代理管理** | 6 | [glossary_agents.md](glossary_agents.md) | 代理（Agents）管理相关接口，包括代理创建、查询、更新、... |
| **认证实名** | 14 | [glossary_certify.md](glossary_certify.md) | 实名认证相关接口，包括企业认证、个人实名认证等... |
| **公开邀请** | 4 | [glossary_invitation.md](glossary_invitation.md) | 公开邀请相关接口，包括邀请链接创建、查询、管理等... |
| **通讯录联系人** | 5 | [glossary_contacts.md](glossary_contacts.md) | 通讯录联系人相关接口，包括联系人查询、通讯录账号管理等... |
| **搜索** | 2 | [glossary_search.md](glossary_search.md) | 搜索相关接口，包括用户搜索、部门搜索等... |
| **IDaaS** | 25 | [glossary_idaas.md](glossary_idaas.md) | IDaaS（身份即服务）相关接口，包括IDaaS账号管理、用... |
| **OpenAPI_IDP** | 16 | [glossary_openapi_idp.md](glossary_openapi_idp.md) | OpenAPI IDP（身份提供商）相关接口，包括IDP配置... |
| **个人中心** | 7 | [glossary_personal_center.md](glossary_personal_center.md) | 个人中心相关接口，包括个人账号查询、个人信息更新等... |
| **黑白名单** | 1 | [glossary_blackwhite_list.md](glossary_blackwhite_list.md) | 黑白名单管理相关接口... |
| **协作平台集成** | 34 | [glossary_collab_app.md](glossary_collab_app.md) | 协作平台集成相关接口，包括会议账号管理、会议权限等... |

---

## 快速术语速查

| 常用操作 | 所属模块 | 参考文件 |
|---------|---------|---------|
| 用户名/手机号/短信验证码登录 | 认证登录 | [glossary_auth_login.md](glossary_auth_login.md) |
| 创建/查询/更新/删除用户 | 用户管理 | [glossary_users.md](glossary_users.md) |
| 创建/查询/更新/删除部门 | 部门管理 | [glossary_departments.md](glossary_departments.md) |
| 角色创建/分配/删除 | 角色管理 | [glossary_roles.md](glossary_roles.md) |
| 许可证分配/回收 | 许可证管理 | [glossary_licenses.md](glossary_licenses.md) |
| 个人账户绑定/换绑/解绑 | 个人账户管理 | [glossary_person.md](glossary_person.md) |
| SSO/IDP配置 | 认证登录 | [glossary_auth_login.md](glossary_auth_login.md) |
| 应用权限管理 | 权限管理 | [glossary_permissions.md](glossary_permissions.md) |
