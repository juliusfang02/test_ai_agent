# 协作平台集成 - 接口术语集

> **模块说明**：协作平台集成相关接口，包括会议账号管理、会议权限等
> **生成时间**：2026-04-03 14:59:09
> **接口总数**：34
> **来源文件**：1 个接口文件

---

## 接口术语列表

| 术语（功能描述） | 接口方法名 | HTTP方法 | 接口路径 | 来源文件 |
|----------------|-----------|---------|---------|---------|
| 查看租户信息 | `get_meeting_account` | GET | `/collab_app/v1/accounts` | collab_app.py |
| 条件查询租户接口 | `query_accounts_by_condition` | GET | `/collab_app/v1/accounts` | collab_app.py |
| 更新租户 | `update_meeting_account` | PATCH | `/collab_app/v1/accounts:init` | collab_app.py |
| 创建租户 | `init_meeting_account` | POST | `/collab_app/v1/accounts:init` | collab_app.py |
| 将企业账户与个人账户弱关联状态更新为强关联状态 | `update_association` | PUT | `/collab_app/v1/accountUser/updateAssociation` | collab_app.py |
| 批量查询企业用户信息 | `query_users_by_condition` | POST | `/collab_app/v1/accountUser:batchGet` | collab_app.py |
| 企业账号绑定到手机号所属个人账户 | `assign_account_user_to_person_by_mobile` | POST | `/collab_app/v1/accountUser:moveMobile` | collab_app.py |
| 企业账号绑定到微信号所属个人账户 | `assign_account_user_to_person_by_wechat` | POST | `/collab_app/v1/accountUser:moveWeChat` | collab_app.py |
| 查询个人账户 | `query_person_by_union_id` | GET | `/collab_app/v1/person` | collab_app.py |
| 创建个人账户 | `create_person` | POST | `/collab_app/v1/person` | collab_app.py |
| 查询个人账户信息 | `batch_get_persons_by_conditions` | POST | `/collab_app/v1/person:batchGetByCondition` | collab_app.py |
| 个人账户换绑手机号 | `person_bind_mobile` | POST | `/collab_app/v1/person:bindMobile` | collab_app.py |
| 个人账户换绑微信号 | `person_bind_wechat` | POST | `/collab_app/v1/person:bindWeChat` | collab_app.py |
| 个人账户解绑手机号 | `person_unbind_mobile` | POST | `/collab_app/v1/person:unbindMobile` | collab_app.py |
| 个人账户解绑微信号 | `person_unbind_wechat` | POST | `/collab_app/v1/person:unbindWeChat` | collab_app.py |
| 查询个人账户及账号信息 | `batch_query_persons_bind_account_by_condition` | POST | `/collab_app/v1/persons:batchQueryBindAccountByCondition` | collab_app.py |
| 通过unionId查询个人账户及账号信息 | `batch_query_persons_bind_account_by_union_id` | POST | `/collab_app/v1/persons:batchQueryBindAccountByUnionId` | collab_app.py |
| 网状用户结网手机接口 | `user_unify_mobile` | POST | `/collab_app/v1/user:unifyMobile` | collab_app.py |
| 网状用户结网微信接口 | `user_unify_wechat` | POST | `/collab_app/v1/user:unifyWeChat` | collab_app.py |
| 添加或更新用户 | `add_or_update_account_user` | POST | `/collab_app/v1/users:addOrUpdate` | collab_app.py |
| 批量添加或更新用户 | `batch_add_or_update_account_user` | POST | `/collab_app/v1/users:batchAddOrUpdate` | collab_app.py |
| 批量UnionId查询用户信息（跨租户） | `batch_get_users` | POST | `/collab_app/v1/users:batchGet` | collab_app.py |
| 批量条件查询企业用户信息 AliasId，Email，Mobile，WeComOpenid | `batch_get_users_by_conditions` | POST | `/collab_app/v1/users:batchGetByCondition` | collab_app.py |
| 单个条件查询企业用户信息 | `get_user_in_account_by_condition` | GET | `/collab_app/v1/users:getByCondition` | collab_app.py |
| 更新用户信息接口 | `update_account_user` | POST | `/collab_app/v1/users:update` | collab_app.py |
| 搜索用户接口 | `account_users_search` | POST | `/internal/meeting/contacts/accounts/users/search` | collab_app.py |
| 获取加密密钥 | `get_jwks` | GET | `/collab_app/v1/keys` | collab_app.py |
| 检查密码强度 | `check_credential_strength` | POST | `/collab_app/v1/person/credential/strength` | collab_app.py |
| 设置密码 | `set_credential` | POST | `/collab_app/v1/person/credential:set` | collab_app.py |
| 更新租户 | `update_account` | PATCH | `/v1/accounts:batchGet` | collab_app.py |
| 获取租户信息 | `get_account` | GET | `/v1/accounts:batchGet` | collab_app.py |
| 批量获取租户信息 | `batch_get_account` | POST | `/v1/accounts:batchGet` | collab_app.py |
| 删除租户--仅支持删除名称为test_开头的租户 | `delete_account_by_id` | DELETE | - | collab_app.py |
| 企微预注册场景数据同步接口 | `sync_qy_wechat_users1` | POST | `/collab_app/v1/users:syncQyWechatUsers` | collab_app.py |

---

## 接口路径速查

| 接口路径 | HTTP方法 | 功能描述 | 接口方法名 |
|---------|---------|---------|-----------|
| `/internal/meeting/contacts/accounts/users/search` | POST | 搜索用户接口 | `account_users_search` |
| `/v1/accounts:batchGet` | PATCH | 更新租户 | `update_account` |
| `/v1/accounts:batchGet` | GET | 获取租户信息 | `get_account` |
| `/v1/accounts:batchGet` | POST | 批量获取租户信息 | `batch_get_account` |
| `/collab_app/v1/accountUser/updateAssociation` | PUT | 将企业账户与个人账户弱关联状态更新为强关联状态 | `update_association` |
| `/collab_app/v1/accountUser:batchGet` | POST | 批量查询企业用户信息 | `query_users_by_condition` |
| `/collab_app/v1/accountUser:moveMobile` | POST | 企业账号绑定到手机号所属个人账户 | `assign_account_user_to_person_by_mobile` |
| `/collab_app/v1/accountUser:moveWeChat` | POST | 企业账号绑定到微信号所属个人账户 | `assign_account_user_to_person_by_wechat` |
| `/collab_app/v1/accounts` | GET | 查看租户信息 | `get_meeting_account` |
| `/collab_app/v1/accounts` | GET | 条件查询租户接口 | `query_accounts_by_condition` |
| `/collab_app/v1/accounts:init` | PATCH | 更新租户 | `update_meeting_account` |
| `/collab_app/v1/accounts:init` | POST | 创建租户 | `init_meeting_account` |
| `/collab_app/v1/keys` | GET | 获取加密密钥 | `get_jwks` |
| `/collab_app/v1/person` | GET | 查询个人账户 | `query_person_by_union_id` |
| `/collab_app/v1/person` | POST | 创建个人账户 | `create_person` |
| `/collab_app/v1/person/credential/strength` | POST | 检查密码强度 | `check_credential_strength` |
| `/collab_app/v1/person/credential:set` | POST | 设置密码 | `set_credential` |
| `/collab_app/v1/person:batchGetByCondition` | POST | 查询个人账户信息 | `batch_get_persons_by_conditions` |
| `/collab_app/v1/person:bindMobile` | POST | 个人账户换绑手机号 | `person_bind_mobile` |
| `/collab_app/v1/person:bindWeChat` | POST | 个人账户换绑微信号 | `person_bind_wechat` |
| `/collab_app/v1/person:unbindMobile` | POST | 个人账户解绑手机号 | `person_unbind_mobile` |
| `/collab_app/v1/person:unbindWeChat` | POST | 个人账户解绑微信号 | `person_unbind_wechat` |
| `/collab_app/v1/persons:batchQueryBindAccountByCondition` | POST | 查询个人账户及账号信息 | `batch_query_persons_bind_account_by_condition` |
| `/collab_app/v1/persons:batchQueryBindAccountByUnionId` | POST | 通过unionId查询个人账户及账号信息 | `batch_query_persons_bind_account_by_union_id` |
| `/collab_app/v1/user:unifyMobile` | POST | 网状用户结网手机接口 | `user_unify_mobile` |
| `/collab_app/v1/user:unifyWeChat` | POST | 网状用户结网微信接口 | `user_unify_wechat` |
| `/collab_app/v1/users:addOrUpdate` | POST | 添加或更新用户 | `add_or_update_account_user` |
| `/collab_app/v1/users:batchAddOrUpdate` | POST | 批量添加或更新用户 | `batch_add_or_update_account_user` |
| `/collab_app/v1/users:batchGet` | POST | 批量UnionId查询用户信息（跨租户） | `batch_get_users` |
| `/collab_app/v1/users:batchGetByCondition` | POST | 批量条件查询企业用户信息 AliasId，Email，Mobile，WeComOpenid | `batch_get_users_by_conditions` |
| `/collab_app/v1/users:getByCondition` | GET | 单个条件查询企业用户信息 | `get_user_in_account_by_condition` |
| `/collab_app/v1/users:syncQyWechatUsers` | POST | 企微预注册场景数据同步接口 | `sync_qy_wechat_users1` |
| `/collab_app/v1/users:update` | POST | 更新用户信息接口 | `update_account_user` |

---

## 来源文件

- ✅ `libs/interfaces/api_function/internal_meeting_function/collab_app.py`
