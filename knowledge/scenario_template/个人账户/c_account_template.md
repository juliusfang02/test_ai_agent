# C端账号场景用例模板

**用例生成模板：** main模块最后一行为空行

## 基于 GetRelations01Test 的C端账号场景模板

```python
# -*- coding: utf-8 -*-
# @Time    : {current_time}
# @Author  : {user_name}
# @File    : {test_case_name}.py
"""
{interface_description}

接口: {method} {uri}
功能: {function_description}

请求头:
    - Content-Type: application/json
    - Authorization: Bearer token

请求参数:
{request_params}

响应:
{response_format}

错误码:
{error_codes}

测试场景:
{test_scenarios}
"""
from libs.function.tools import rand_phone_num_for_doc, generate_unionid
from libs.interfaces.api_base import ApiTestCaseBase, DocClient


class {test_case_name}01Test(ApiTestCaseBase):
    """
    正常场景 - {test_description}
    绑定场景, 创建新虚拟用户, C端个人账号
    1.绑定手机号
    2.发送验证码
    3.获取验证码
    4.校验短信验证码
    5.登录发送验证码
    6.获取验证码
    7.校验短信验证码
    8.获取企业列表
    9.获取C端用户授权u-token
    10.校验token
    11.接口调用（TODO）
    12.解绑手机号
    13.解绑发送验证码
    14.获取验证码
    15.校验短信验证码
    16.获取企业列表
    17.删除测试数据产生的个人账户
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "c_account"

    super_acc, service = [None] * 2
    account_id = ""
    union_id = ""
    phone = ""
    new_union_id = ""
    person_id = ""
    doc_app = "doc-c"
    access_token = ""

    def pre_test(self):
        self.phone = rand_phone_num_for_doc()
        self.new_union_id = generate_unionid()
        self.start_step("实例化--场景测试--模拟首次授权")
        self.logger_info(f"场景-{self.casedataname}: {self.casedata}")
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

        # 手机号登录目标系统 / 手机号文档登录
        self.start_step("获取企业列表")
        rsp = self.service.get_accounts_for_doc(state_token=state_token)
        self.log_info(f"获取企业列表{rsp}")
        code = rsp["content"]["code"]

        if code != "":
            self.start_step("获取C端用户授权u-token")
            rsp = self.service.get_v1_person_token_for_doc(self.doc_app, code=code,
                                                      redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri")
            result = rsp["content"]
            self.access_token = result["access_token"]
            self.person_id = str(result["person_id"])

        if code == "":
            # 选企业， /v1/auth/select_account，返回code
            self.start_step("选择账号")
            rsp = self.service.select_account(account_id=self.account_id, state_token=state_token)
            self.log_info(f"选择账号{rsp}")
            code = rsp["content"]["code"]
            client_id = rsp["content"]["client_id"]
            is_client_id_of_c = self.service.is_client_id_of_c(client_id=client_id)
            if is_client_id_of_c is True:
                self.start_step("获取C端用户授权u-token")
                rsp = self.service.get_v1_person_token_for_doc(self.doc_app, code=code,
                                                          redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri")
                result = rsp["content"]
                self.access_token = result["access_token"]
                self.person_id = str(result["person_id"])
            else:
                self.start_step("获取B端用户授权u-token")
                rsp = self.service.get_utoken_for_b(session_code=code)
                result = rsp["content"]
                self.access_token = result["access_token"]
        
        # 校验token
        self.start_step("校验token")
        rsp = self.service.introspect_token_for_doc(token=self.access_token)
        self.log_info(f"校验token{rsp}")
        active = rsp["content"]["active"]
        client_code = rsp["content"]["client_code"]
        self.assert_equal(f"校验token, 预期active=True", active is True)
        self.assert_equal(f"校验token, 预期client_code={self.doc_app}", client_code == self.doc_app)

        # TODO, 接口调用
        self.start_step("调用目标接口")
        headers = {
            "Authorization": "Bearer " + self.access_token
        }
        # 在此处添加具体的接口调用逻辑
        # 示例：
        # rsp = self.service.target_interface_method(headers=headers, **params)
        # self.log_info(f"接口调用结果{rsp}")
        # self.assert_equal("验证接口调用成功", rsp["status_code"], 200)

    def post_test(self):
        if self.person_id != "":
            self.start_step("解绑手机号")
            params = {
                "social_type": "mobile",
                "social_value": f"+86 {self.phone}",
                "person_id": self.person_id,
                "source_ext_id": f"test_wechat_unionid_{self.new_union_id}",
            }
            rsp = self.service.unbind_phone_for_doc(**params, check_code=200)
            self.log_info(f"解绑手机号{rsp}")
            state_token = rsp["content"]["state_token"]
            
            self.start_step("解绑，发送验证码")
            rsp = self.service.send_sms_code_for_doc(state_token=state_token, phone=self.phone)
            self.log_info(f"发送验证码{rsp}")

            self.start_step("解绑，获取验证码")
            body = {
                "event": "unbind",
                "mobile": "+86" + self.phone
            }
            sms_code = self.get_verify_sms_code(**body)

            self.start_step("解绑，校验短信验证码")
            rsp = self.service.verify_sms_code_for_doc(state_token=state_token, code=sms_code)
            self.log_info(f"校验短信验证码{rsp}")
            state_token = rsp["content"]["state_token"]

            self.start_step("获取企业列表")
            rsp = self.service.get_accounts_for_doc(state_token=state_token, check_code=409)
            self.log_info(f"获取企业列表{rsp}")
            
            self.start_step("删除测试数据产生的个人账户")
            self.service.delete_test_person_of_doc(self.person_id, check_code=[200, 400])


class {test_case_name}02Test(ApiTestCaseBase):
    """
    越权验证 - 空Authorization header
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, service = [None] * 2
    phone = ""
    new_union_id = ""
    doc_app = "doc-c"

    def pre_test(self):
        self.phone = rand_phone_num_for_doc()
        self.new_union_id = generate_unionid()
        self.start_step("实例化--场景测试")
        self.service = DocClient(auth_type=[])

    def run_test(self):
        self.start_step("【无权限】使用空Authorization header调用接口")
        headers = {"Authorization": ""}
        
        # TODO, 接口调用
        # 在此处添加具体的接口调用逻辑（预期返回401）
        # 示例：
        # rsp = self.service.target_interface_method(headers=headers, check_code=401, **params)
        # self.log_info(f"无权限接口调用结果{rsp}")
        # status_code = rsp.get("status_code")
        # self.assert_equal("验证无权限访问返回401", status_code, 401)

    def post_test(self):
        pass


class {test_case_name}03Test(ApiTestCaseBase):
    """
    越权验证 - 使用其他用户的token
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
    access_token_a, access_token_b = "", ""
    doc_app = "doc-c"

    def pre_test(self):
        # 创建用户A
        self.phone_a = rand_phone_num_for_doc()
        self.new_union_id_a = generate_unionid()
        self.start_step("实例化服务A")
        self.service_a = DocClient(auth_type=[])

        # 创建用户B
        self.phone_b = rand_phone_num_for_doc()
        self.new_union_id_b = generate_unionid()
        self.start_step("实例化服务B")
        self.service_b = DocClient(auth_type=[])

    def run_test(self):
        # 用户A获取token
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
                self.doc_app, 
                code=code_a,
                redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri"
            )
            result = rsp["content"]
            self.access_token_a = result["access_token"]
            self.person_id_a = str(result["person_id"])

        # 用户B获取token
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
                self.doc_app, 
                code=code_b,
                redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri"
            )
            result = rsp["content"]
            self.access_token_b = result["access_token"]
            self.person_id_b = str(result["person_id"])

        # TODO, 接口调用
        # 使用用户B的token访问用户A的资源（预期失败）
        self.start_step("【租户越权】使用用户B的token访问用户A的资源")
        headers_b = {
            "Authorization": "Bearer " + self.access_token_b
        }
        # 在此处添加具体的接口调用逻辑（预期返回401或403）
        # 示例：
        # rsp = self.service_a.target_interface_method(headers=headers_b, check_code=401, **params)
        # self.log_info(f"租户越权接口调用结果{rsp}")
        # status_code = rsp.get("status_code")
        # self.assert_in("验证租户越权访问返回401或403", status_code, [401, 403])

    def post_test(self):
        # 清理用户A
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

        # 清理用户B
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
    {test_case_name}01Test().debug_run()
    {test_case_name}02Test().debug_run()
    {test_case_name}03Test().debug_run()

```

## 模板说明

### 1. 适用场景

该模板适用于C端账号相关接口的测试，基于 `GetRelations01Test` 设计，包含三种测试场景：

#### 1.1 Test01 - 正常场景测试
- **目的**：验证C端账号接口在正常情况下的完整流程
- **前置条件**：
  - 生成随机手机号和虚拟用户ID
  - 实例化 `DocClient` 客户端
- **测试执行**：
  1. 绑定手机号（创建C端虚拟用户）
  2. 发送验证码并校验（绑定流程）
  3. 发送验证码并校验（登录流程）
  4. 获取企业列表
  5. 获取C端用户授权u-token
  6. 校验token有效性
  7. **在 `# TODO, 接口调用` 处添加具体接口测试逻辑**
- **后置清理**：
  1. 解绑手机号
  2. 发送验证码并校验（解绑流程）
  3. 验证获取企业列表失败（预期409）
  4. 删除测试数据产生的个人账户

#### 1.2 Test02 - 无权限越权测试
- **目的**：验证使用空的Authorization header无法访问接口
- **前置条件**：实例化 `DocClient` 客户端
- **测试执行**：使用空的Authorization header调用接口，预期返回401
- **预期结果**：`status_code=401`, 认证失败

#### 1.3 Test03 - 用户越权测试
- **目的**：验证不同C端用户之间的数据隔离
- **前置条件**：
  - 创建用户A和用户B
  - 分别完成绑定、登录、获取token流程
- **测试执行**：使用用户B的token访问用户A的资源，预期返回401或403
- **后置清理**：清理用户A和用户B的测试数据

### 2. 模板特性

**完整的C端账号生命周期管理：**
1. **pre_test 阶段**：生成随机手机号、初始化客户端
2. **run_test 阶段**：绑定 → 登录 → 获取token → 接口调用
3. **post_test 阶段**：解绑 → 删除个人账户数据

**客户端类型说明：**
- **DocClient**：文档应用C端客户端，专门用于C端账号相关接口测试

**认证流程：**
- 绑定流程：绑定手机号 → 发送验证码 → 校验验证码
- 登录流程：发送验证码 → 校验验证码 → 获取企业列表
- Token获取：通过code获取C端用户授权u-token（person token）
- Token校验：验证token有效性和client_code

**数据隔离：**
- 使用不同的手机号和虚拟用户ID创建独立的C端账号
- 验证跨用户访问控制的有效性

### 3. 使用指南

#### 3.1 替换占位符

- `{current_time}`: 当前时间
- `{user_name}`: 测试用例作者
- `{test_case_name}`: 测试用例类名
- `{test_owner}`: 用例负责人
- `{interface_description}`: 接口说明
- `{method}`: HTTP方法（POST/GET/DELETE）
- `{uri}`: 接口URI
- `{function_description}`: 功能描述
- `{request_params}`: 请求参数说明
- `{response_format}`: 响应格式说明
- `{error_codes}`: 错误码说明
- `{test_scenarios}`: 测试场景描述
- `{test_description}`: 测试场景描述

#### 3.2 在 TODO 处添加接口调用

**Test01 - 正常场景示例：**
```python
# TODO, 接口调用
self.start_step("调用目标接口")
headers = {
    "Authorization": "Bearer " + self.access_token
}
# 示例：通过个人账户查询账号列表
rsp = self.service.get_relations(headers=headers)
self.log_info(f"通过个人账户查询账号列表{rsp}")
self.assert_equal("验证接口调用成功", rsp["status_code"], 200)
```

**Test02 - 无权限越权示例：**
```python
# TODO, 接口调用
self.start_step("【无权限】使用空Authorization header调用接口")
headers = {"Authorization": ""}
rsp = self.service.get_relations(headers=headers, check_code=401)
self.log_info(f"无权限接口调用结果{rsp}")
status_code = rsp.get("status_code")
self.assert_equal("验证无权限访问返回401", status_code, 401)
```

**Test03 - 用户越权示例：**
```python
# TODO, 接口调用
self.start_step("【租户越权】使用用户B的token访问用户A的资源")
headers_b = {
    "Authorization": "Bearer " + self.access_token_b
}
# 尝试访问用户A的资源
rsp = self.service_a.get_relations(headers=headers_b, check_code=401)
self.log_info(f"租户越权接口调用结果{rsp}")
status_code = rsp.get("status_code")
self.assert_in("验证租户越权访问返回401或403", status_code, [401, 403])
```

### 4. 注意事项

1. **手机号生成**：使用 `rand_phone_num_for_doc()` 生成测试专用手机号
2. **虚拟用户ID**：使用 `generate_unionid()` 生成唯一的虚拟用户标识
3. **验证码获取**：使用 `self.get_verify_sms_code()` 方法获取短信验证码
4. **Token类型**：C端账号使用person token，注意与B端的account token区分
5. **数据清理**：必须在 `post_test` 中完成解绑和删除个人账户，避免数据污染
6. **client_code判断**：通过 `is_client_id_of_c()` 判断是否为C端应用
7. **延迟处理**：验证码操作之间可能需要适当延迟
8. **错误处理**：绑定和解绑操作可能返回多个状态码，需要使用 `check_code=[400, 200]`
9. **app配置**：doc_app 默认为 "doc-c"，表示文档应用的C端版本

### 5. 权限说明

**所需权限：**
- C端账号绑定权限
- 验证码发送和校验权限
- C端用户token获取权限
- 接口访问权限（根据具体接口而定）

**权限验证规则：**
- 未授权访问（空Authorization）：返回401
- 跨用户访问（使用其他用户的token）：返回401或403
- Token有效性：通过introspect_token验证

### 6. 参考示例

该模板基于以下测试用例设计：
- `testcases/openapi_testcase/internal_token_testcases/get_relations.py`
  - `GetRelations01Test`：正常场景，完整的C端账号绑定、登录、获取token、接口调用、解绑流程
