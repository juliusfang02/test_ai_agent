# 模板推理报告：腾讯云关联账号注销对接

**需求编号**：REQ-20260410-shadow-account-cancel
**生成日期**：2026-04-22
**工作流版本**：v3.0.1

---

## 1. 接口提取结果

从 `requirements-analysis.md` 和 `shadow_account_cancel.feature` 中提取的可拨测接口：

| # | 接口名称 | 接口路径 | HTTP方法 | 功能描述 | 可拨测 |
|---|---------|---------|---------|---------|--------|
| 1 | GetAppSso（SSO 免登扩展） | `/internal/openapi/v1/accounts/applications/sso` | POST | SSO 免登链接，新增 use_open_uin 参数 | ✅ |
| 2 | GetAccountAppDetail（免登降级） | `/api/v1/accounts/apps/{app_id}/detail` | GET | 应用详情，新增注销降级逻辑 | ✅ |
| 3 | BatchGetAccountByUinId | 内部 RPC | - | 查询 uin 关联企业 | ❌（内部 RPC） |
| 4 | UnregisterAccountUin | 内部 RPC | - | 聚合事务注销 | ❌（内部 RPC） |
| 5 | CleanupAppInstanceByType | 内部 RPC | - | IOA 应用清理 | ❌（内部 RPC） |
| 6 | SaveAsyncNotify | 内部 RPC | - | 事件通知 | ❌（内部 RPC） |
| 7 | GetTagResource | 内部 RPC | - | tag 表查询 | ❌（内部 RPC） |

**可拨测接口数**：2 / 7
**不可拨测原因**：F1-F4 均为内部 RPC 接口，无外部 HTTP 入口

---

## 2. 模板推理分析

### 接口 1：GetAppSso（SSO 免登扩展）

📋 **模板推荐分析**

**接口信息**：POST `/internal/openapi/v1/accounts/applications/sso`
**功能描述**：SSO 免登链接获取，新增 use_open_uin 参数

**判断依据**：
- 接口路径包含 `/accounts` → 匹配 R05 部分，但更精确是 `/internal/openapi` 路径
- 接口路径包含 `/sso` → 匹配 R13，但 R13 主要面向企业密码 SSO 登录
- 已有参考用例 `get_uin_openapi_v3.py`，使用 `ApiClientBase` + `u_openapi_header` 模式
- 鉴权方式：u_openapi_header（Bearer token）

**匹配规则**：R24 (default/兜底) — 使用现有参考用例模式
**推荐模板**：参考 `get_uin_openapi_v3.py` 代码模式
**匹配得分**：3（兜底匹配，但参考用例高度匹配）
**接口文件**：`libs/interfaces/api_function/internal_openapi_function/accounts.py`
**越权用例目录**：`op_testcase_new/internal_op/account/`

---

### 接口 2：GetAccountAppDetail（免登降级）

📋 **模板推荐分析**

**接口信息**：GET `/api/v1/accounts/apps/{app_id}/detail`
**功能描述**：企业自建应用详情，新增注销降级逻辑

**判断依据**：
- 接口路径包含 `/apps` → 匹配 R05 (self_app)
- 接口路径包含 `/accounts/apps` → 匹配 R05
- 已有参考用例 `get_account_app_detail_v3.py`，使用 `AppClient` + `cookie` 模式
- 鉴权方式：session-token (Cookie)

**匹配规则**：R05 (self_app)
**推荐模板**：`self_app_template.md`（实际使用参考用例模式）
**匹配得分**：5
**接口文件**：`libs/interfaces/cgi_function/cgi_admin/self_app.py`
**越权用例目录**：`op_testcase_new/cgi_op/apps_op/`

---

## 3. 生成脚本清单

| # | 测试脚本文件 | 接口 | 测试类数 | 正向 | 负向 | 越权 |
|---|------------|------|---------|------|------|------|
| 1 | `get_shadow_account_sso_link_use_open_uin_v3.py` | POST SSO 免登 | 8 | 3 | 2 | 2（OP01+OP02） |
| 2 | `get_account_app_detail_cancel_degrade_v3.py` | GET 应用详情降级 | 5 | 3 | 0 | 2（OP01+OP02） |
| **合计** | | | **13** | **6** | **2** | **4** |

注：F5 的 Test06（查询 openUin 服务异常）为内部服务故障场景，无法通过接口层模拟，已排除。
F6 的 Test04（tag 表查询失败）和 Test05（AdminSettings 为 nil）同理为服务端内部状态，已排除。

---

## 4. Gherkin 场景 → 测试类映射

| Gherkin 场景 | @auto/@manual | 测试类 | 映射状态 |
|-------------|--------------|--------|---------|
| SSO接口-不传use_open_uin走原有逻辑 | @auto | GetSsoLinkUseOpenUinV3Test01 | ✅ |
| SSO接口-use_open_uin为false走原有逻辑 | @auto | GetSsoLinkUseOpenUinV3Test02 | ✅ |
| SSO接口-use_open_uin为true且openUin匹配成功 | @auto | GetSsoLinkUseOpenUinV3Test03 | ✅ |
| SSO接口-use_open_uin为true且openUin不匹配 | @auto | GetSsoLinkUseOpenUinV3Test04 | ✅ |
| SSO接口-use_open_uin为true且当前应用uin非关联账号 | @auto | GetSsoLinkUseOpenUinV3Test05 | ✅ |
| SSO接口-use_open_uin为true且查询openUin失败 | @auto | ❌ 无法模拟（服务端异常） | ⚠️ 手工验证 |
| SSO接口-越权OP01-同企业低权限账号调用 | @auto | GetSsoLinkUseOpenUinV3TestOP01 | ✅ |
| SSO接口-越权OP02-跨租户调用 | @auto | GetSsoLinkUseOpenUinV3TestOP02 | ✅ |
| admin免登降级-uin不为空走正常逻辑 | @auto | GetAccountAppDetailCancelDegradeV3Test01 | ✅ |
| admin免登降级-uin为空且有注销标记返回降级信息 | @auto | GetAccountAppDetailCancelDegradeV3Test02 | ✅（需预置数据） |
| admin免登降级-uin为空且无注销标记正常返回 | @auto | GetAccountAppDetailCancelDegradeV3Test03 | ✅（需预置数据） |
| admin免登降级-tag表查询失败不中断 | @auto | ❌ 无法模拟（服务端异常） | ⚠️ 手工验证 |
| admin免登降级-AdminSettings为nil安全初始化 | @auto | ❌ 无法模拟（服务端内部状态） | ⚠️ 手工验证 |
| admin免登降级-越权OP01-同企业低权限账号调用 | @auto | GetAccountAppDetailCancelDegradeV3TestOP01 | ✅ |
| admin免登降级-越权OP02-跨租户调用 | @auto | GetAccountAppDetailCancelDegradeV3TestOP02 | ✅ |
| MQ消费-正常消费注销事件 | @manual | - | N/A（手工） |
| MQ消费-L1幂等去重 | @manual | - | N/A（手工） |
| MQ消费-L2数据兜底 | @manual | - | N/A（手工） |
| 聚合事务-UnregisterAccountUin执行成功 | @manual | - | N/A（手工） |
| 聚合事务-事务失败回滚重试 | @manual | - | N/A（手工） |
| IOA应用清理-正常清理 | @manual | - | N/A（手工） |
| IOA应用清理-企业无IOA应用 | @manual | - | N/A（手工） |
| IOA应用清理-部分删除失败 | @manual | - | N/A（手工） |
| 事件通知-通知发送成功 | @manual | - | N/A（手工） |
| 事件通知-通知发送失败不阻塞 | @manual | - | N/A（手工） |

---

## 5. 覆盖率统计

| 统计项 | 数量 |
|--------|------|
| Gherkin 总场景数 | 26 |
| @auto 场景数 | 16 |
| @manual 场景数 | 10 |
| 已生成测试类数 | 13 |
| @auto 覆盖率 | 13/16 = 81.3% |
| 未覆盖原因 | 3 个 @auto 场景为服务端内部状态/异常，无法通过接口层模拟 |

**说明**：
- 3 个未自动化的 @auto 场景（SSO查询openUin失败、tag表查询失败、AdminSettings为nil）
  属于服务端内部故障注入场景，需要 mock 或手工验证。
- 10 个 @manual 场景为内部 RPC 接口，无外部 HTTP 入口，仅能手工验证。

---

*报告生成时间：2026-04-22 12:15*
