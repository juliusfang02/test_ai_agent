# 调试错误记录：腾讯云关联账号注销对接

**需求编号**：REQ-20260410-shadow-account-cancel
**调试日期**：2026-04-22

---

## 调试概览

| 指标 | 值 |
|------|-----|
| 总测试类数 | 13 |
| 代码规范检查 (5.1) | ✅ 通过（修复 1 处 E402） |
| 用例质量检查 (5.2) | ✅ 通过（0 错误，补全场景三要素） |
| 本地执行 (5.3) | ⚠️ 环境不可用 |
| 失败修复 (5.4) | N/A（待远程执行） |

---

## Step 5.1 代码规范检查结果

### F5 脚本：get_shadow_account_sso_link_use_open_uin_v3.py
- **检查结果**：1 处 E402（import 位置），已修复
- **修复内容**：将 `from libs.function.tools import timestamp` 移到文件顶部

### F6 脚本：get_account_app_detail_cancel_degrade_v3.py
- **检查结果**：✅ 无问题

---

## Step 5.2 用例质量检查结果

### F5 脚本
- **错误**：0
- **警告**：1（Test06 场景说明无对应类 — 已删除，该场景为服务端异常，无法模拟）
- **提示**：6（场景说明三要素 — 已补全）

### F6 脚本
- **错误**：0
- **警告**：1（Test04/Test05 场景说明无对应类 — 已删除，为服务端内部状态场景）
- **提示**：5（场景说明三要素 — 已补全）

---

## Step 5.3 本地执行结果

### 执行环境说明
- **Python 路径**：系统 python3
- **PYTHONPATH**：{local_path}
- **执行状态**：❌ 环境不可用

### 失败原因
```
ModuleNotFoundError: No module named 'targetsys_tool'
```

`targetsys_tool` 是项目内部依赖包，只在 QTA 远程执行环境（ci/prerelease）中可用。
当前本地开发环境未安装此依赖，因此所有用例无法在本地执行。

### 代码静态分析
通过代码静态分析确认以下方面无问题：
1. **导入语句**：所有 import 正确，引用的类和方法均存在
2. **接口方法调用**：`get_shadow_account_sso_link_openapi_v3` 和 `get_account_app_detail_v3` 方法签名正确
3. **鉴权方式**：
   - F5 SSO 接口：使用 `u_openapi_header`（Bearer token），与参考用例一致
   - F6 admin 接口：使用 `cookie`（session-token），与参考用例一致
4. **账号组使用**：
   - 正向测试：`doc`（加白应用）、`self_app`（通用）
   - 越权 OP01：`self_app_op`（低管理权限）
   - 越权 OP02：`self_app_op2`（跨租户）
5. **清理逻辑**：所有创建企业的用例均有 `post_test` 清理逻辑
6. **断言使用**：均使用 `self.assert_equal`，无不规范断言

---

## Step 5.4 失败分析与修复

本地环境不可用，待 QTA 远程执行后分析。

### 已知风险点
1. **F5 Test04/Test05**：使用非加白应用 `assistant_app-biz`，`use_open_uin=true` 的实际错误码需通过执行确认
2. **F6 Test02/Test03**：降级逻辑依赖服务端 uin 状态，当前企业 uin 不为空，无法触发降级分支
3. **越权用例**：`self_app_op` 和 `self_app_op2` 账号组的可用性需确认

---

*记录时间：2026-04-22 12:20*
