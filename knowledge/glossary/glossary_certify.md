# 认证实名 - 接口术语集

> **模块说明**：实名认证相关接口，包括企业认证、个人实名认证等
> **生成时间**：2026-04-03 14:59:09
> **接口总数**：14
> **来源文件**：3 个接口文件

---

## 接口术语列表

| 术语（功能描述） | 接口方法名 | HTTP方法 | 接口路径 | 来源文件 |
|----------------|-----------|---------|---------|---------|
| 查询企业认证信息 | `get_certify_openapi_v2` | GET | `/openapi/v2/account/certify/info` | certify.py |
| 重置企业认证状态 | `reset_certify_openapi_v2` | POST | `/openapi/v2/accounts/certify/reset` | certify.py |
| 查询企业认证主动授权记录 | `get_auth_record_of_certify_openapi_v2` | POST | `/openapi/v2/account/certify/auth_record` | certify.py |
| 批量查询企业认证信息 | `get_certify_info_openapi_v2` | POST | `/openapi/v2/account/certify/info/batch_get` | certify.py |
| 批量查询企业认证信息 | `get_cos_url_openapi_v2` | POST | `/openapi/v2/account/certify/info/cos/url` | certify.py |
| 获取个人认证信息 | `get_personal_account_job_certify_info_for_external` | POST | `/person/v1/account/personal/certify/get_personal_account_job_certify_info_for_external` | personal_certify.py |
| 撤回认证信息授权 | `revoke_permission_api` | PUT | `/person/v1/account/personal/certify/permission/revoke` | personal_certify.py |
| 个人认证发送手机验证码 | `personal_account_job_certify_send_sms_code` | POST | `/person/v1/account/personal/certify/personal_account_job_certify_info_send_sms_code` | account_personal_certify.py |
| 保存认证信息 | `save_personal_account_job_certify_info` | - | - | account_personal_certify.py |
| 获取认证信息 | `get_personal_account_job_certify_info` | GET | `/person/v1/account/personal/certify/get_personal_account_job_certify_info` | account_personal_certify.py |
| 认证信息授权 | `certify_authorize` | PUT | `/person/v1/account/personal/certify/authorize` | account_personal_certify.py |
| 上传企业标识 | `upload_auth` | POST | `/person/v1/account/personal/certify/upload_auth` | account_personal_certify.py |
| 检查图片是否安全 | `check_image` | POST | `/admin/v2/account/image_safe_check` | account_personal_certify.py |
| 上传营业执照 | `upload_image_of_enterprise` | PUT | - | account_personal_certify.py |

---

## 接口路径速查

| 接口路径 | HTTP方法 | 功能描述 | 接口方法名 |
|---------|---------|---------|-----------|
| `/admin/v2/account/image_safe_check` | POST | 检查图片是否安全 | `check_image` |
| `/openapi/v2/account/certify/auth_record` | POST | 查询企业认证主动授权记录 | `get_auth_record_of_certify_openapi_v2` |
| `/openapi/v2/account/certify/info` | GET | 查询企业认证信息 | `get_certify_openapi_v2` |
| `/openapi/v2/account/certify/info/batch_get` | POST | 批量查询企业认证信息 | `get_certify_info_openapi_v2` |
| `/openapi/v2/account/certify/info/cos/url` | POST | 批量查询企业认证信息 | `get_cos_url_openapi_v2` |
| `/openapi/v2/accounts/certify/reset` | POST | 重置企业认证状态 | `reset_certify_openapi_v2` |
| `/person/v1/account/personal/certify/authorize` | PUT | 认证信息授权 | `certify_authorize` |
| `/person/v1/account/personal/certify/get_personal_account_job_certify_info` | GET | 获取认证信息 | `get_personal_account_job_certify_info` |
| `/person/v1/account/personal/certify/get_personal_account_job_certify_info_for_external` | POST | 获取个人认证信息 | `get_personal_account_job_certify_info_for_external` |
| `/person/v1/account/personal/certify/permission/revoke` | PUT | 撤回认证信息授权 | `revoke_permission_api` |
| `/person/v1/account/personal/certify/personal_account_job_certify_info_send_sms_code` | POST | 个人认证发送手机验证码 | `personal_account_job_certify_send_sms_code` |
| `/person/v1/account/personal/certify/upload_auth` | POST | 上传企业标识 | `upload_auth` |

---

## 来源文件

- ✅ `libs/interfaces/api_function/openapi_function/certify.py`
- ✅ `libs/interfaces/api_function/openapi_function/personal_certify.py`
- ✅ `libs/interfaces/cgi_function/cgi_person/account_personal_certify.py`
