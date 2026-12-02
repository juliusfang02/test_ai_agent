# 用户手机号换绑接口用例模板

**接口信息**：POST /v1/internal/person/rebind/par
**功能描述**：C端用户手机号换绑，需先验证原手机号，再绑定新手机号
**接口方法**：`rebind_phone_for_doc`（已存在于 `libs/interfaces/new_person_function/doc_account.py`）
**参考用例**：`RebindAccountForDoc01Test`（`testcases/openapi_testcase/internal_doc_testcase/rebind_account_of_doc.py`）

---

## 模板代码

```python
# -*- coding: utf-8 -*-
# @Time    : {current_time}
# @Author  : {user_name}
# @FileName: rebind_phone_for_doc.py
"""
用户手机号换绑接口测试

接口: POST /v1/internal/person/rebind/par
功能: C端用户手机号换绑，需先验证原手机号，再绑定新手机号

测试场景:
1. 正常换绑流程：绑定手机号 → 登录 → 换绑（验证原手机号 + 绑定新手机号）→ 用新手机号登录验证
2. 无权限越权：空 Authorization header 调用换绑接口，预期返回 401
3. 用户越权：使用其他用户的 token 调用换绑接口，预期返回 401
"""
from libs.function.tools import rand_phone_num_for_doc, generate_unionid
from libs.interfaces.api_base import ApiTestCaseBase, DocClient


class RebindPhoneForDoc01Test(ApiTestCaseBase):
    """
    正常场景 - 用户手机号换绑
    1. 绑定手机号（创建C端虚拟用户）
    2. 发送验证码（绑定）
    3. 获取验证码（绑定）
    4. 校验短信验证码（绑定）
    5. 登录，发送验证码
    6. 获取验证码（登录）
    7. 校验短信验证码（登录）
    8. 获取企业列表
    9. 获取C端用户授权u-token
    10. 校验token
    11. 换绑手机号（发起换绑）
    12. 换绑，原手机号，发送验证码
    13. 换绑，原手机号，获取验证码
    14. 换绑，原手机号，校验短信验证码
    15. 换绑，新手机号，发送验证码
    16. 换绑，新手机号，获取验证码
    17. 换绑，新手机号，校验短信验证码
    18. 用新手机号登录，发送验证码
    19. 用新手机号登录，获取验证码
    20. 用新手机号登录，校验短信验证码
    21. 获取企业列表
    22. 获取C端用户授权u-token（新手机号）
    23. 校验token（新手机号）
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "c_account"

    super_acc, service = [None] * 2
    phone = ""
    new_phone = ""
    new_union_id = ""
    person_id = ""
    access_token = ""
    doc_app = "doc-c"

    def pre_test(self):
        self.phone = rand_phone_num_for_doc()
        self.new_phone = rand_phone_num_for_doc()
        self.new_union_id = generate_unionid()
        self.start_step("实例化--场景测试--模拟首次授权")
        self.service = DocClient(auth_type=[])

    def run_test(self):
        # 绑定用户
        self.start_step("绑定手机号")
        params = {
            "social_type": "mobile",
            "social_value": f"+86 {self.phone}",
            "source_ext_id": f"test_wechat_unionid_{self.new_union_id}",
        }
        rsp = self.service.bind_phone_for_doc(**params)
        self.log_info(f"绑定手机号{rsp}")
        state_token = rsp["content"]["state_token"]

        self.start_step("绑定，发送验证码")
        rsp = self.service.send_sms_code_for_doc(state_token=state_token, phone=self.phone)
        self.log_info(f"发送验证码{rsp}")

        self.start_step("绑定，获取验证码")
        body = {
            "event": "bind",
            "mobile": "+86" + self.phone
        }
        sms_code = self.get_verify_sms_code(**body)

        self.start_step("绑定，校验短信验证码")
        rsp = self.service.verify_sms_code_for_doc(state_token=state_token, code=sms_code, check_code=[400, 200])
        self.log_info(f"校验短信验证码{rsp}")

        self.start_step("登录，发送验证码")
        rsp = self.service.send_sms_code_for_doc_login(phone=self.phone)
        self.log_info(f"发送验证码{rsp}")
        state_token = rsp["content"]["state_token"]

        self.start_step("登录，获取验证码")
        body = {
            "event": "login",
            "mobile": "+86" + self.phone
        }
        sms_code = self.get_verify_sms_code(**body)

        self.start_step("登录，校验短信验证码")
        rsp = self.service.verify_sms_code_for_doc(state_token=state_token, code=sms_code)
        self.log_info(f"校验短信验证码{rsp}")
        state_token = rsp["content"]["state_token"]

        self.start_step("获取企业列表")
        rsp = self.service.get_accounts_for_doc(state_token=state_token)
        self.log_info(f"获取企业列表{rsp}")
        code = rsp["content"]["code"]

        if code != "":
            self.start_step("获取C端用户授权u-token")
            rsp = self.service.get_v1_person_token_for_doc(
                self.doc_app, code=code,
                redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri")
            result = rsp["content"]
            self.access_token = result["access_token"]
            self.person_id = str(result["person_id"])

        # 校验token
        self.start_step("校验token")
        rsp = self.service.introspect_token_for_doc(token=self.access_token)
        self.log_info(f"校验token{rsp}")
        active = rsp["content"]["active"]
        client_code = rsp["content"]["client_code"]
        self.assert_equal("校验token, 预期active=True", active is True)
        self.assert_equal(f"校验token, 预期client_code={self.doc_app}", client_code == self.doc_app)

        # 换绑手机号
        self.start_step("换绑手机号（发起换绑）")
        params = {
            "social_type": "mobile",
            "social_value": f"+86 {self.new_phone}",
            "source_ext_id": f"test_wechat_unionid_{self.new_union_id}",
        }
        rsp = self.service.rebind_phone_for_doc(**params)
        self.log_info(f"换绑手机号{rsp}")
        state_token = rsp["content"]["state_token"]

        self.start_step("换绑，原手机号，发送验证码")
        rsp = self.service.send_sms_code_for_doc(state_token=state_token, phone=self.phone)
        self.log_info(f"发送验证码{rsp}")

        self.start_step("换绑，原手机号，获取验证码")
        body = {
            "event": "rebind_verify_origin_mobile",
            "mobile": "+86" + self.phone
        }
        sms_code = self.get_verify_sms_code(**body)

        self.start_step("换绑，原手机号，校验短信验证码")
        rsp = self.service.verify_sms_code_for_doc(state_token=state_token, code=sms_code, check_code=[400, 200])
        self.log_info(f"校验短信验证码{rsp}")

        self.start_step("换绑，新手机号，发送验证码")
        rsp = self.service.send_sms_code_for_doc(state_token=state_token, phone=self.new_phone)
        self.log_info(f"发送验证码{rsp}")

        self.start_step("换绑，新手机号，获取验证码")
        body = {
            "event": "rebind_verify_new_mobile",
            "mobile": "+86" + self.new_phone
        }
        sms_code = self.get_verify_sms_code(**body)

        self.start_step("换绑，新手机号，校验短信验证码")
        rsp = self.service.verify_sms_code_for_doc(state_token=state_token, code=sms_code, check_code=[400, 200])
        self.log_info(f"校验短信验证码{rsp}")

        # 用新手机号登录验证换绑成功
        self.start_step("用新手机号登录，发送验证码")
        rsp = self.service.send_sms_code_for_doc_login(phone=self.new_phone)
        self.log_info(f"发送验证码{rsp}")
        state_token = rsp["content"]["state_token"]

        self.start_step("用新手机号登录，获取验证码")
        body = {
            "event": "login",
            "mobile": "+86" + self.new_phone
        }
        sms_code = self.get_verify_sms_code(**body)

        self.start_step("用新手机号登录，校验短信验证码")
        rsp = self.service.verify_sms_code_for_doc(state_token=state_token, code=sms_code)
        self.log_info(f"校验短信验证码{rsp}")
        state_token = rsp["content"]["state_token"]

        self.start_step("获取企业列表（新手机号）")
        rsp = self.service.get_accounts_for_doc(state_token=state_token)
        self.log_info(f"获取企业列表{rsp}")
        code = rsp["content"]["code"]

        self.start_step("获取C端用户授权u-token（新手机号）")
        rsp = self.service.get_v1_person_token_for_doc(
            self.doc_app, code=code,
            redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri")
        result = rsp["content"]
        new_access_token = result["access_token"]
        self.person_id = str(result["person_id"])

        # 校验新token
        self.start_step("校验新token（换绑后）")
        rsp = self.service.introspect_token_for_doc(token=new_access_token)
        self.log_info(f"校验token{rsp}")
        active = rsp["content"]["active"]
        client_code = rsp["content"]["client_code"]
        self.assert_equal("换绑后校验token, 预期active=True", active is True)
        self.assert_equal(f"换绑后校验token, 预期client_code={self.doc_app}", client_code == self.doc_app)

    def post_test(self):
        if self.person_id != "":
            self.start_step("解绑手机号（新手机号）")
            params = {
                "social_type": "mobile",
                "social_value": f"+86 {self.new_phone}",
                "person_id": self.person_id,
                "source_ext_id": f"test_wechat_unionid_{self.new_union_id}",
            }
            rsp = self.service.unbind_phone_for_doc(**params, check_code=200)
            self.log_info(f"解绑手机号{rsp}")
            state_token = rsp["content"]["state_token"]

            self.start_step("解绑，发送验证码")
            rsp = self.service.send_sms_code_for_doc(state_token=state_token, phone=self.new_phone)
            self.log_info(f"发送验证码{rsp}")

            self.start_step("解绑，获取验证码")
            body = {
                "event": "unbind",
                "mobile": "+86" + self.new_phone
            }
            sms_code = self.get_verify_sms_code(**body)

            self.start_step("解绑，校验短信验证码")
            rsp = self.service.verify_sms_code_for_doc(state_token=state_token, code=sms_code)
            self.log_info(f"校验短信验证码{rsp}")
            state_token = rsp["content"]["state_token"]

            self.start_step("获取企业列表（解绑后）")
            rsp = self.service.get_accounts_for_doc(state_token=state_token, check_code=409)
            self.log_info(f"获取企业列表{rsp}")

            self.start_step("删除测试数据产生的个人账户")
            self.service.delete_test_person_of_doc(self.person_id, check_code=[200, 400])


class RebindPhoneForDoc02Test(ApiTestCaseBase):
    """
    越权验证 - 空 Authorization header 调用换绑接口
    预期返回 401
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    service = None
    phone = ""
    new_union_id = ""
    doc_app = "doc-c"

    def pre_test(self):
        self.phone = rand_phone_num_for_doc()
        self.new_union_id = generate_unionid()
        self.start_step("实例化--越权测试--空Authorization")
        self.service = DocClient(auth_type=[])

    def run_test(self):
        self.start_step("【无权限】空Authorization header调用换绑接口")
        params = {
            "social_type": "mobile",
            "social_value": f"+86 {self.phone}",
            "source_ext_id": f"test_wechat_unionid_{self.new_union_id}",
        }
        rsp = self.service.rebind_phone_for_doc(**params, check_code=401)
        self.log_info(f"无权限换绑接口调用结果{rsp}")
        self.assert_equal("无权限越权应返回401", rsp["status_code"] == 401)

    def post_test(self):
        pass


class RebindPhoneForDoc03Test(ApiTestCaseBase):
    """
    越权验证 - 使用其他用户的 token 调用换绑接口
    用户B使用自己的token尝试换绑用户A的手机号，预期返回 401
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    service_a, service_b = [None] * 2
    phone_a, phone_b = "", ""
    new_union_id_a, new_union_id_b = "", ""
    person_id_a, person_id_b = "", ""
    access_token_b = ""
    doc_app = "doc-c"

    def pre_test(self):
        self.phone_a = rand_phone_num_for_doc()
        self.new_union_id_a = generate_unionid()
        self.start_step("实例化服务A")
        self.service_a = DocClient(auth_type=[])

        self.phone_b = rand_phone_num_for_doc()
        self.new_union_id_b = generate_unionid()
        self.start_step("实例化服务B")
        self.service_b = DocClient(auth_type=[])

    def run_test(self):
        # 用户A绑定手机号
        self.start_step("用户A绑定手机号")
        params_a = {
            "social_type": "mobile",
            "social_value": f"+86 {self.phone_a}",
            "source_ext_id": f"test_wechat_unionid_{self.new_union_id_a}",
        }
        rsp = self.service_a.bind_phone_for_doc(**params_a)
        state_token_a = rsp["content"]["state_token"]

        self.start_step("用户A绑定，发送验证码")
        self.service_a.send_sms_code_for_doc(state_token=state_token_a, phone=self.phone_a)

        self.start_step("用户A绑定，获取验证码")
        sms_code_a = self.get_verify_sms_code(**{"event": "bind", "mobile": "+86" + self.phone_a})

        self.start_step("用户A绑定，校验短信验证码")
        self.service_a.verify_sms_code_for_doc(state_token=state_token_a, code=sms_code_a, check_code=[400, 200])

        self.start_step("用户A登录，发送验证码")
        rsp = self.service_a.send_sms_code_for_doc_login(phone=self.phone_a)
        state_token_a = rsp["content"]["state_token"]

        self.start_step("用户A登录，获取验证码")
        sms_code_a = self.get_verify_sms_code(**{"event": "login", "mobile": "+86" + self.phone_a})

        self.start_step("用户A登录，校验短信验证码")
        rsp = self.service_a.verify_sms_code_for_doc(state_token=state_token_a, code=sms_code_a)
        state_token_a = rsp["content"]["state_token"]

        self.start_step("用户A获取企业列表")
        rsp = self.service_a.get_accounts_for_doc(state_token=state_token_a)
        code_a = rsp["content"]["code"]

        if code_a != "":
            self.start_step("用户A获取C端用户授权u-token")
            rsp = self.service_a.get_v1_person_token_for_doc(
                self.doc_app, code=code_a,
                redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri")
            result = rsp["content"]
            self.person_id_a = str(result["person_id"])

        # 用户B绑定手机号并获取token
        self.start_step("用户B绑定手机号")
        params_b = {
            "social_type": "mobile",
            "social_value": f"+86 {self.phone_b}",
            "source_ext_id": f"test_wechat_unionid_{self.new_union_id_b}",
        }
        rsp = self.service_b.bind_phone_for_doc(**params_b)
        state_token_b = rsp["content"]["state_token"]

        self.start_step("用户B绑定，发送验证码")
        self.service_b.send_sms_code_for_doc(state_token=state_token_b, phone=self.phone_b)

        self.start_step("用户B绑定，获取验证码")
        sms_code_b = self.get_verify_sms_code(**{"event": "bind", "mobile": "+86" + self.phone_b})

        self.start_step("用户B绑定，校验短信验证码")
        self.service_b.verify_sms_code_for_doc(state_token=state_token_b, code=sms_code_b, check_code=[400, 200])

        self.start_step("用户B登录，发送验证码")
        rsp = self.service_b.send_sms_code_for_doc_login(phone=self.phone_b)
        state_token_b = rsp["content"]["state_token"]

        self.start_step("用户B登录，获取验证码")
        sms_code_b = self.get_verify_sms_code(**{"event": "login", "mobile": "+86" + self.phone_b})

        self.start_step("用户B登录，校验短信验证码")
        rsp = self.service_b.verify_sms_code_for_doc(state_token=state_token_b, code=sms_code_b)
        state_token_b = rsp["content"]["state_token"]

        self.start_step("用户B获取企业列表")
        rsp = self.service_b.get_accounts_for_doc(state_token=state_token_b)
        code_b = rsp["content"]["code"]

        if code_b != "":
            self.start_step("用户B获取C端用户授权u-token")
            rsp = self.service_b.get_v1_person_token_for_doc(
                self.doc_app, code=code_b,
                redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri")
            result = rsp["content"]
            self.access_token_b = result["access_token"]
            self.person_id_b = str(result["person_id"])

        # 用户B尝试换绑用户A的手机号（越权）
        self.start_step("【用户越权】用户B使用自己的token尝试换绑用户A的手机号")
        new_phone_for_a = rand_phone_num_for_doc()
        params_rebind = {
            "social_type": "mobile",
            "social_value": f"+86 {new_phone_for_a}",
            "source_ext_id": f"test_wechat_unionid_{self.new_union_id_a}",
        }
        rsp = self.service_b.rebind_phone_for_doc(**params_rebind, check_code=401)
        self.log_info(f"用户越权换绑接口调用结果{rsp}")
        self.assert_equal("用户越权换绑应返回401", rsp["status_code"] == 401)

    def post_test(self):
        if self.person_id_a != "":
            self.start_step("解绑用户A手机号")
            params_a = {
                "social_type": "mobile",
                "social_value": f"+86 {self.phone_a}",
                "person_id": self.person_id_a,
                "source_ext_id": f"test_wechat_unionid_{self.new_union_id_a}",
            }
            rsp = self.service_a.unbind_phone_for_doc(**params_a, check_code=200)
            state_token_a = rsp["content"]["state_token"]

            self.start_step("解绑用户A，发送验证码")
            self.service_a.send_sms_code_for_doc(state_token=state_token_a, phone=self.phone_a)

            self.start_step("解绑用户A，获取验证码")
            sms_code_a = self.get_verify_sms_code(**{"event": "unbind", "mobile": "+86" + self.phone_a})

            self.start_step("解绑用户A，校验短信验证码")
            self.service_a.verify_sms_code_for_doc(state_token=state_token_a, code=sms_code_a)

            self.start_step("删除测试数据产生的个人账户A")
            self.service_a.delete_test_person_of_doc(self.person_id_a, check_code=[200, 400])

        if self.person_id_b != "":
            self.start_step("解绑用户B手机号")
            params_b = {
                "social_type": "mobile",
                "social_value": f"+86 {self.phone_b}",
                "person_id": self.person_id_b,
                "source_ext_id": f"test_wechat_unionid_{self.new_union_id_b}",
            }
            rsp = self.service_b.unbind_phone_for_doc(**params_b, check_code=200)
            state_token_b = rsp["content"]["state_token"]

            self.start_step("解绑用户B，发送验证码")
            self.service_b.send_sms_code_for_doc(state_token=state_token_b, phone=self.phone_b)

            self.start_step("解绑用户B，获取验证码")
            sms_code_b = self.get_verify_sms_code(**{"event": "unbind", "mobile": "+86" + self.phone_b})

            self.start_step("解绑用户B，校验短信验证码")
            self.service_b.verify_sms_code_for_doc(state_token=state_token_b, code=sms_code_b)

            self.start_step("删除测试数据产生的个人账户B")
            self.service_b.delete_test_person_of_doc(self.person_id_b, check_code=[200, 400])


if __name__ == '__main__':
    RebindPhoneForDoc01Test().debug_run()
    RebindPhoneForDoc02Test().debug_run()
    RebindPhoneForDoc03Test().debug_run()
```

---

## 模板说明

### 1. 适用场景

该模板适用于 **C端用户手机号换绑接口** 的测试，基于 `RebindAccountForDoc01Test` 设计，包含三种测试场景：

### 2. 测试场景说明

#### 2.1 Test01 - 正常换绑流程

**完整换绑流程**：
1. 绑定手机号（创建C端虚拟用户）
2. 登录获取 u-token
3. 发起换绑（`rebind_phone_for_doc`）
4. 验证原手机号（`rebind_verify_origin_mobile`）
5. 绑定新手机号（`rebind_verify_new_mobile`）
6. 用新手机号登录验证换绑成功
7. 校验新 token 有效性

**后置清理**：解绑新手机号 → 删除个人账户

#### 2.2 Test02 - 无权限越权（OP01）

- **场景**：空 Authorization header 调用换绑接口
- **预期返回码**：`401`

#### 2.3 Test03 - 用户越权（OP02）

- **场景**：用户B使用自己的 token 尝试换绑用户A的手机号
- **预期返回码**：`401`

### 3. 关键接口方法

| 方法名 | 接口路径 | 说明 |
|-------|---------|------|
| `rebind_phone_for_doc` | POST /v1/internal/person/rebind/par | 发起手机号换绑 |
| `send_sms_code_for_doc` | - | 发送短信验证码 |
| `verify_sms_code_for_doc` | - | 校验短信验证码 |
| `bind_phone_for_doc` | POST /v1/internal/person/bind/par | 绑定手机号 |
| `unbind_phone_for_doc` | - | 解绑手机号（清理用） |
| `get_accounts_for_doc` | - | 获取企业列表 |
| `get_v1_person_token_for_doc` | - | 获取C端用户授权u-token |
| `introspect_token_for_doc` | - | 校验token有效性 |

### 4. 换绑 event 类型说明

| event 值 | 说明 |
|---------|------|
| `rebind_verify_origin_mobile` | 换绑时验证原手机号 |
| `rebind_verify_new_mobile` | 换绑时验证新手机号 |
| `bind` | 绑定手机号 |
| `login` | 登录 |
| `unbind` | 解绑手机号 |

### 5. 断言规范

- 使用 `assert_equal` 方法（框架唯一断言方法）
- `status_code` 通过 `check_code` 参数验证，不在断言中重复验证
- 校验 token 时验证 `active=True` 和 `client_code=doc-c`

### 6. 注意事项

1. 换绑流程中 `state_token` 会在多个步骤间传递，注意变量更新
2. 验证码校验可能返回 `[400, 200]`，需使用列表形式的 `check_code`
3. 后置清理必须使用**新手机号**解绑（换绑后原手机号已失效）
4. 越权用例（Test02）无需后置清理，因为换绑未成功
