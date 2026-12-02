# 邮箱邀请登录规则文档

> 基于 `LoginByMailOP01Test` 场景用例整理，描述邮箱邀请登录的完整流程与验证规则。

---

## 一、前置条件

### 1.1 创建用户时必须设置邮箱

创建用户时，`email` 字段为必填项，使用 `get_random_email()` 生成随机邮箱地址：

```python
from libs.function.tools import get_random_email

cur_email = get_random_email()
params = {
    "name": user_name,
    "department_ids": [department_id],
    "username": user_name,
    "mobile": "",          # 手机号可为空
    "email": cur_email,    # 必须设置邮箱
    "join_time": curr_date,
    "alias_id": alias_id
}
rsp = super_user.create_user_openapi_v3(**params)
union_id = rsp["content"]["data"]["union_id"]
```

**关键约束**：
- `email` 字段不能为空，否则后续邮箱邀请流程无法进行
- 邮箱地址必须是有效格式，系统会向该邮箱发送邀请链接
- 创建成功后获取 `union_id`，用于后续发送邀请

### 1.2 环境准备

- 需要超管账号（`role=1`）进行用户创建和邀请操作
- 认证方式：`["cgi", "openapi", "u-openapi"]`
- 需要预先创建测试部门，用于关联新用户

---

## 二、邮箱邀请登录步骤

邮箱邀请登录分为两个阶段：**邮箱激活阶段** 和 **验证码登录阶段**。

### 阶段一：邮箱激活（首次登录必须完成）

#### 步骤 1：发送邮箱邀请

超管调用 `notify_user_v2` 接口，向用户邮箱发送邀请通知：

```python
params = {
    "notificationType": ["Invitation"]
}
rsp = super_user.notify_user_v2(union_id=new_union_id, **params)
```

**说明**：
- `notificationType` 必须包含 `"Invitation"`
- 系统会向用户邮箱发送包含邀请链接的邮件
- 邀请链接有效期为 **7天**

#### 步骤 2：获取邮箱邀请链接

调用 `get_verify_email_code` 接口获取邮件内容，并解析出 `invitation_url` 和 `handshake_id`：

```python
rsp = super_user.get_verify_email_code(email=cur_email)

# 解析邀请链接
http_info = rsp.split("（链接7天有效）：")[1]
invitation_url = http_info.split("前往加入")[0].replace("\n", "")

# 解析 handshake_id
handshake_info = rsp.split("invitation?")[1]
params = handshake_info.split("&")[0]
handshake_id = params.split("=")[1]
```

**邮件内容示例**：
```
企业邀请通知
尊敬的用户，您好：
管理员邀请您使用统一身份系统，点击链接可进行加入，加入后您可通过「邮箱」方式快捷登录该企业。
请及时点击邀请链接（链接7天有效）：
https://account.tencent.com/#/invitation?handshakeId=<handshake_id>&account=...
前往加入
```

**解析结果**：
- `invitation_url`：完整的邀请链接，格式为 `https://account.tencent.com/#/invitation?handshakeId=...`
- `handshake_id`：握手 ID，用于邮箱激活

#### 步骤 3：点击邮箱链接

调用 `go_invitation_url` 接口，模拟用户点击邀请链接：

```python
rsp = super_user.go_invitation_url(
    redirect_url=invitation_url,
    check_code=200,
    allow_redirects=True
)
```

**说明**：
- `allow_redirects=True` 允许跟随重定向
- 预期返回状态码 `200`

#### 步骤 4：邮箱激活

调用 `take_handshake_with_mail` 接口，完成邮箱激活（绑定邮箱到账号）：

```python
params = {
    "email": cur_email
}
rsp = super_user.take_handshake_with_mail(handshake_id=handshake_id, **params)
```

**激活成功响应示例**：
```json
{
    "next": null,
    "accountId": null,
    "domain": "",
    "redirectInfo": {
        "redirectUrl": "https://account.tencent.com/#/login",
        "promptText": "您已加入\"企业名称\"企业，点击前往使用，开启高效协作。",
        "buttonText": "前往使用"
    }
}
```

> ⚠️ **重要**：邮箱激活必须在发送验证码之前完成，否则验证码发送会失败。

---

### 阶段二：验证码登录

#### 步骤 5：向邮箱发送验证码

调用 `send_verification_code_to_mail` 接口，向邮箱发送登录验证码：

```python
rsp = super_user.send_verification_code_to_mail(email=cur_email)
verification_session_id = rsp["content"]["verificationSessionId"]
state_token = rsp["headers"]["Set-Cookie"]
```

**响应关键字段**：
- `verificationSessionId`：验证会话 ID，登录时必须携带
- `Set-Cookie`（`state_token`）：状态令牌，登录时作为 Cookie 携带
- `expire`：验证码有效期（秒），通常为 60 秒

**响应示例**：
```json
{
    "verificationSessionId": "823289df914c4e2ebba6a090c24a8242",
    "expire": 60,
    "state": "unexpired",
    "next": null
}
```

#### 步骤 6：获取邮箱验证码

再次调用 `get_verify_email_code` 接口，获取邮箱中的验证码内容：

```python
rsp = super_user.get_verify_email_code(email=cur_email)
verification_code = rsp  # 验证码为纯数字字符串，如 "104299"
```

#### 步骤 7：邮箱验证码登录

调用 `login_by_email_with_code` 接口，使用验证码完成登录：

```python
rsp = super_user.login_by_email_with_code(
    cookie=state_token,
    verification_code=verification_code,
    session_id=verification_session_id,
    check_code=200
)
new_cookie = rsp["headers"]["Set-Cookie"]
```

**三个必要参数**：
| 参数 | 来源 | 说明 |
|------|------|------|
| `cookie` | `send_verification_code_to_mail` 响应头 `Set-Cookie` | 状态令牌 |
| `verification_code` | `get_verify_email_code` 返回内容 | 邮箱验证码 |
| `session_id` | `send_verification_code_to_mail` 响应体 `verificationSessionId` | 验证会话 ID |

#### 步骤 8：选择登录租户（多租户场景）

若用户属于多个租户，登录后 `next.type` 为 `ACCOUNT_OPTIONS`，需要选择目标租户：

```python
if rsp["content"]["next"]["type"] == "ACCOUNT_OPTIONS":
    body = {"id": account_id}
    rsp = super_user.choose_account(cookie=new_cookie, **body)
    login_cookie = rsp["headers"]["Set-Cookie"]
```

**预期响应**：
```json
{
    "next": {
        "type": "LOGIN_SUCCESS",
        "mobile": "",
        "wechat": "",
        "subType": "DUMMY"
    }
}
```

---

## 三、如何验证邮箱邀请登录成功

### 3.1 验证登录流程各步骤返回码

| 步骤 | 接口 | 预期状态码 | 说明 |
|------|------|-----------|------|
| 发送邀请 | `notify_user_v2` | 200 | 邀请发送成功 |
| 点击邮箱链接 | `go_invitation_url` | 200 | 链接有效 |
| 邮箱激活 | `take_handshake_with_mail` | 200 | 激活成功 |
| 发送验证码 | `send_verification_code_to_mail` | 200 | 验证码发送成功 |
| 邮箱登录 | `login_by_email_with_code` | 200 | 登录成功 |
| 选择租户 | `choose_account` | 200 | 租户选择成功 |

### 3.2 验证登录成功的核心断言

#### 断言一：登录后 next.type 为 LOGIN_SUCCESS

```python
self.assert_equal(
    "登录租户，预期返回成功",
    rsp["content"]["next"]["type"] == "LOGIN_SUCCESS"
)
```

#### 断言二：获取用户信息验证用户名一致

```python
rsp = super_user.get_self_v3(cookie=login_cookie)
name = rsp["content"]["data"]["accountUser"]["name"]
self.assert_equal("用户名称不一致", name == self.new_user_name)
```

**`get_self_v3` 响应关键字段**：
```json
{
    "data": {
        "accountUser": {
            "name": "LoginByMailOP01Test_fZSrU",
            "unionId": "1427571886979559182",
            "username": "LoginByMailOP01Test_fZSrU",
            "aliasId": "KNgORv8NEG",
            "fuzzyMobile": "",
            "units": ["企业名称/部门名称"]
        }
    }
}
```

### 3.3 越权场景验证规则

| 越权场景 | 测试方式 | 预期结果 |
|---------|---------|---------|
| 无权限越权 | 不携带 `state_token`（`cookie=""`）调用登录接口 | 返回 `401` |
| 租户越权 | 使用其他租户账号携带 `state_token` 登录 | 返回 `400` |
| 角色越权 | 使用普通成员账号（`role=0`）携带 `state_token` 登录 | 返回 `400`（根据业务规则调整） |

---

## 四、完整流程图

```mermaid
sequenceDiagram
    participant Admin as 超管
    participant System as 目标系统系统
    participant Email as 邮箱服务

    Admin->>System: 1. 创建用户（设置email字段）
    System-->>Admin: 返回 union_id

    Admin->>System: 2. 发送邀请 notify_user_v2(Invitation)
    System->>Email: 发送邀请邮件（含invitation_url）

    Admin->>Email: 3. 获取邮箱邀请链接 get_verify_email_code
    Email-->>Admin: 返回邮件内容（含invitation_url和handshake_id）

    Admin->>System: 4. 点击邮箱链接 go_invitation_url
    System-->>Admin: 返回 200

    Admin->>System: 5. 邮箱激活 take_handshake_with_mail(handshake_id, email)
    System-->>Admin: 激活成功，返回 redirectInfo

    Admin->>System: 6. 发送验证码 send_verification_code_to_mail
    System->>Email: 发送验证码邮件
    System-->>Admin: 返回 verificationSessionId + state_token(Cookie)

    Admin->>Email: 7. 获取验证码 get_verify_email_code
    Email-->>Admin: 返回验证码

    Admin->>System: 8. 邮箱登录 login_by_email_with_code(cookie, code, session_id)
    System-->>Admin: 返回 ACCOUNT_OPTIONS（多租户）或 LOGIN_SUCCESS

    Admin->>System: 9. 选择租户 choose_account（多租户时）
    System-->>Admin: 返回 LOGIN_SUCCESS + login_cookie

    Admin->>System: 10. 获取用户信息 get_self_v3(login_cookie)
    System-->>Admin: 返回用户信息（验证name一致）
```

---

## 五、推荐模板

参考 `login_by_mail_template.md` 邮箱登录场景用例模板，该模板包含：

- **OP01Test**：正常场景 - 完整邮箱邀请登录流程
- **OP02Test**：无权限越权 - 不携带 `state_token` 登录，预期返回 `401`
- **OP03Test**：租户越权 - 使用其他租户账号登录，预期返回 `400`
- **OP04Test**：角色越权 - 使用普通成员账号登录，预期返回 `400`

### 关键接口汇总

| 接口方法 | 功能 | 关键参数 |
|---------|------|---------|
| `create_user_openapi_v3` | 创建用户 | `email`（必填） |
| `notify_user_v2` | 发送邮箱邀请 | `union_id`, `notificationType=["Invitation"]` |
| `get_verify_email_code` | 获取邮件内容 | `email` |
| `go_invitation_url` | 点击邀请链接 | `redirect_url`, `allow_redirects=True` |
| `take_handshake_with_mail` | 邮箱激活 | `handshake_id`, `email` |
| `send_verification_code_to_mail` | 发送登录验证码 | `email` |
| `login_by_email_with_code` | 邮箱验证码登录 | `cookie`, `verification_code`, `session_id` |
| `choose_account` | 选择登录租户 | `cookie`, `id`（account_id） |
| `get_self_v3` | 获取当前用户信息 | `cookie`（login_cookie） |

### 注意事项

1. **邮箱激活必须在发送验证码之前完成**，顺序不能颠倒
2. `state_token` 从 `send_verification_code_to_mail` 响应头 `Set-Cookie` 中获取
3. `verification_session_id` 从 `send_verification_code_to_mail` 响应体 `verificationSessionId` 中获取
4. 邀请链接有效期为 **7天**，验证码有效期为 **60秒**
5. 多租户场景下，登录后需要调用 `choose_account` 选择目标租户
6. 清理测试数据时，需要按顺序删除用户和部门
