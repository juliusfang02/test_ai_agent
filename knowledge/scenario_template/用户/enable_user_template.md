# 启用用户场景用例模板

**用例生成模板：** main模块最后一行为空行

## 基于 EnableUser01Test 的启用用户场景模板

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
import time

from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase
from libs.function.tools import rand_phone_num, generate_random_string


class {test_case_name}01Test(ApiTestCaseBase):
    """
        启用用户 - 正常场景
        1.创建用户
        2.新用户登录目标系统
        3.停用用户
        4.获取用户详情
        5.启用用户
        6.获取用户详情
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, super_user, body, create_rsp, new_cookie = [None] * 5
    account_id = ""
    union_id = ""
    new_union_id = ""
    new_cookie = ""
    new_account_id = ""

    def pre_test(self):
        self.start_step("获取账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        auth_type = ["cgi", "internal", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(auth_type=auth_type, app="doc", acc=self.super_acc)
        self.account_id = self.super_acc[2]
        self.union_id = self.super_acc[3]

        self.new_account_id = self.account_id

    def run_test(self):
        self.start_step("获取租户根部门")
        rsp = self.super_user.get_root_unit_id_api()
        self.parent_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取租户{{self.new_account_id}}的根部门{{self.parent_id}}")

        self.new_user_name = f"AddUserWith目标系统_{{generate_random_string(5)}}"
        phone = rand_phone_num()
        alias_id = generate_random_string(10)
        self.start_step("在新部门下创建用户")
        params = {{
            "name": self.new_user_name,
            "mobile": f"+86 {{phone}}",
            "unitIds": [self.parent_id],
            "aliasId": alias_id,
            "username": phone
        }}
        rsp = self.super_user.create_user_v2(**params, check_code=200)
        self.new_union_id = rsp["content"]["unionId"]
        self.sleep(5)

        if self.config.get('CUR_ENV').startswith("private"):
            self.start_step("重置并获取用户密码")
            self.log_info(f"当前环境为private, 跳过发送验证码")
            credential = self.super_user.encrypt_password(phone, self.super_acc[1])
            self.super_user.reset_password_admin_v3(union_id=self.new_union_id, credential=credential)
            self.start_step("普通用户密码登录获取Cookie")
            self.normal_acc = [phone, self.super_acc[1], self.super_acc[2], self.new_union_id]
            self.normal_user = ApiClientBase(auth_type=["cgi"], app="doc", acc=self.normal_acc)
            self.new_cookie = self.normal_user.cookie
        else:
            self.start_step("发送验证码")
            params = {{
                "event": "login",
                "mobile": "+86 " + phone
            }}
            rsp = self.super_user.send_verification_code(**params)
            verificationSessionId = rsp["content"]["verificationSessionId"]
            if 'Set-Cookie' in rsp["headers"]:
                self.new_cookie = rsp["headers"]["Set-Cookie"]
            self.log_info(f"[send_verification_code] cookie={{self.new_cookie}}")

            self.start_step("获取验证码")
            body = {{
                "event": "login",
                "mobile": "+86" + phone
            }}
            sms_code = self.get_verify_sms_code(**body)

            self.start_step("验证码登录")
            body = {{
                "verificationCode": sms_code,
                "verificationSessionId": verificationSessionId
            }}
            rsp = self.super_user.login_sms(cookie=self.new_cookie, **body)
            if 'Set-Cookie' in rsp["headers"]:
                self.new_cookie = rsp["headers"]["Set-Cookie"]
            self.log_info(f"[login_sms] cookie={{self.new_cookie}}")

            option_type = rsp["content"]["next"]["type"]
            if option_type == "ACCOUNT_OPTIONS" or option_type == "ACCOUNT_CREATE":
                self.start_step("登录租户")
                body = {{
                    "id": self.account_id
                }}
                rsp = self.super_user.choose_account(cookie=self.new_cookie, **body)
                if "Set-Cookie" in rsp["headers"]:
                    self.new_cookie = rsp["headers"]["Set-Cookie"]
                self.log_info(f"[choose_account] cookie={{self.new_cookie}}")
            elif option_type == "HANDSHAKE_OPTIONS":
                handshakes = []
                for handshake in rsp["content"]["next"]["handshakeOptions"]["handshakes"]:
                    handshake_info = {{
                        "mobile": "+86 " + phone,
                        "handshakeId": handshake["handshakeId"]
                    }}
                    handshakes.append(handshake_info)

                self.start_step("加入租户")
                body = {{
                    "handshakes": handshakes
                }}
                rsp = self.super_user.accept_handshakes(cookie=self.new_cookie, **body)
                if "Set-Cookie" in rsp["headers"]:
                    self.new_cookie = rsp["headers"]["Set-Cookie"]
                self.log_info(f"[accept_handshakes] cookie={{self.new_cookie}}")
                if rsp["content"]["next"]["type"] == "ACCOUNT_OPTIONS":
                    self.start_step("登录租户")
                    body = {{
                        "id": self.account_id
                    }}
                    rsp = self.super_user.choose_account(cookie=self.new_cookie, **body)
                    self.new_cookie = rsp["headers"]["Set-Cookie"]
            time.sleep(5)

        self.start_step("查看用户详情")
        rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
        self.log_info(f"查看用户详情{{self.new_union_id}}结果{{rsp}}")
        status = rsp["content"]["status"]
        self.assert_equal("查看用户详情, 预期status=Enabled", status == "Enabled")

        self.start_step("停用用户")
        rsp = self.super_user.disable_users_of_admin_v3(union_id=self.new_union_id)
        self.log_info(f"停用用户{{self.new_union_id}}结果{{rsp}}")

        self.start_step("查看用户详情")
        rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
        self.log_info(f"查看用户详情{{self.new_union_id}}结果{{rsp}}")
        status = rsp["content"]["status"]
        self.assert_equal("查看用户详情, 预期status=Disabled", status == "Disabled")

        # TODO, 接口调用
        self.start_step("启用用户")
        rsp = self.super_user.enable_users_of_admin_v3(union_id=self.new_union_id)
        self.log_info(f"启用用户{{self.new_union_id}}结果{{rsp}}")

        self.start_step("查看用户详情")
        rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
        self.log_info(f"查看用户详情{{self.new_union_id}}结果{{rsp}}")
        status = rsp["content"]["status"]
        self.assert_equal("查看用户详情, 预期status=Enabled", status == "Enabled")

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"删除用户{{self.new_union_id}}")
            rsp = self.super_user.delete_user_v2(union_id=self.new_union_id)
            self.log_info(f"删除用户{{self.new_union_id}}结果{{rsp}}")


class {test_case_name}02Test(ApiTestCaseBase):
    """
        启用用户, 启用非本租户的用户（租户越权）
        1.创建用户
        2.新用户登录目标系统
        3.停用用户
        4.获取用户详情
        5.启用用户
        6.获取用户详情
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user, body, create_rsp, new_cookie = [None] * 5
    super_user_x, super_acc_x = [None] * 2
    account_id = ""
    union_id = ""
    new_union_id = ""
    new_cookie = ""
    new_account_id = ""

    def pre_test(self):
        self.start_step("获取账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        auth_type = ["cgi", "internal", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(auth_type=auth_type, app="doc", acc=self.super_acc)
        self.account_id = self.super_acc[2]
        self.union_id = self.super_acc[3]

        self.new_account_id = self.account_id

        self.start_step("获取超管账号并实例化")
        self.super_acc_x = self.get_account_new(group_name="sogou", role=1)
        self.super_user_x = ApiClientBase(acc=self.super_acc_x, auth_type=["cgi"])

    def run_test(self):
        self.start_step("获取租户根部门")
        rsp = self.super_user.get_root_unit_id_api()
        self.parent_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取租户{{self.new_account_id}}的根部门{{self.parent_id}}")

        self.new_user_name = f"AddUserWith目标系统_{{generate_random_string(5)}}"
        phone = rand_phone_num()
        alias_id = generate_random_string(10)
        self.start_step("在新部门下创建用户")
        params = {{
            "name": self.new_user_name,
            "mobile": f"+86 {{phone}}",
            "unitIds": [self.parent_id],
            "aliasId": alias_id,
            "username": phone
        }}
        rsp = self.super_user.create_user_v2(**params, check_code=200)
        self.new_union_id = rsp["content"]["unionId"]
        self.sleep(5)

        if self.config.get('CUR_ENV').startswith("private"):
            self.start_step("重置并获取用户密码")
            self.log_info(f"当前环境为private, 跳过发送验证码")
            credential = self.super_user.encrypt_password(phone, self.super_acc[1])
            self.super_user.reset_password_admin_v3(union_id=self.new_union_id, credential=credential)
            self.start_step("普通用户密码登录获取Cookie")
            self.normal_acc = [phone, self.super_acc[1], self.super_acc[2], self.new_union_id]
            self.normal_user = ApiClientBase(auth_type=["cgi"], app="doc", acc=self.normal_acc)
            self.new_cookie = self.normal_user.cookie
        else:
            self.start_step("发送验证码")
            params = {{
                "event": "login",
                "mobile": "+86 " + phone
            }}
            rsp = self.super_user.send_verification_code(**params)
            verificationSessionId = rsp["content"]["verificationSessionId"]
            if 'Set-Cookie' in rsp["headers"]:
                self.new_cookie = rsp["headers"]["Set-Cookie"]
            self.log_info(f"[send_verification_code] cookie={{self.new_cookie}}")

            self.start_step("获取验证码")
            body = {{
                "event": "login",
                "mobile": "+86" + phone
            }}
            sms_code = self.get_verify_sms_code(**body)

            self.start_step("验证码登录")
            body = {{
                "verificationCode": sms_code,
                "verificationSessionId": verificationSessionId
            }}
            rsp = self.super_user.login_sms(cookie=self.new_cookie, **body)
            if 'Set-Cookie' in rsp["headers"]:
                self.new_cookie = rsp["headers"]["Set-Cookie"]
            self.log_info(f"[login_sms] cookie={{self.new_cookie}}")

            option_type = rsp["content"]["next"]["type"]
            if option_type == "ACCOUNT_OPTIONS" or option_type == "ACCOUNT_CREATE":
                self.start_step("登录租户")
                body = {{
                    "id": self.account_id
                }}
                rsp = self.super_user.choose_account(cookie=self.new_cookie, **body)
                if "Set-Cookie" in rsp["headers"]:
                    self.new_cookie = rsp["headers"]["Set-Cookie"]
                self.log_info(f"[choose_account] cookie={{self.new_cookie}}")
            elif option_type == "HANDSHAKE_OPTIONS":
                handshakes = []
                for handshake in rsp["content"]["next"]["handshakeOptions"]["handshakes"]:
                    handshake_info = {{
                        "mobile": "+86 " + phone,
                        "handshakeId": handshake["handshakeId"]
                    }}
                    handshakes.append(handshake_info)

                self.start_step("加入租户")
                body = {{
                    "handshakes": handshakes
                }}
                rsp = self.super_user.accept_handshakes(cookie=self.new_cookie, **body)
                if "Set-Cookie" in rsp["headers"]:
                    self.new_cookie = rsp["headers"]["Set-Cookie"]
                self.log_info(f"[accept_handshakes] cookie={{self.new_cookie}}")
                if rsp["content"]["next"]["type"] == "ACCOUNT_OPTIONS":
                    self.start_step("登录租户")
                    body = {{
                        "id": self.account_id
                    }}
                    rsp = self.super_user.choose_account(cookie=self.new_cookie, **body)
                    self.new_cookie = rsp["headers"]["Set-Cookie"]
            time.sleep(5)

        self.start_step("查看用户详情")
        rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
        self.log_info(f"查看用户详情{{self.new_union_id}}结果{{rsp}}")
        status = rsp["content"]["status"]
        self.assert_equal("查看用户详情, 预期status=Enabled", status == "Enabled")

        self.start_step("停用用户")
        rsp = self.super_user.disable_users_of_admin_v3(union_id=self.new_union_id)
        self.log_info(f"停用用户{{self.new_union_id}}结果{{rsp}}")

        self.start_step("查看用户详情")
        rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
        self.log_info(f"查看用户详情{{self.new_union_id}}结果{{rsp}}")
        status = rsp["content"]["status"]
        self.assert_equal("查看用户详情, 预期status=Disabled", status == "Disabled")

        # TODO, 接口调用
        self.start_step("启用用户")
        rsp = self.super_user_x.enable_users_of_admin_v3(union_id=self.new_union_id, check_code=400)
        self.log_info(f"启用用户{{self.new_union_id}}结果{{rsp}}")

        self.start_step("查看用户详情")
        rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
        self.log_info(f"查看用户详情{{self.new_union_id}}结果{{rsp}}")
        status = rsp["content"]["status"]
        self.assert_equal("查看用户详情, 预期status=Disabled", status == "Disabled")

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"删除用户{{self.new_union_id}}")
            rsp = self.super_user.delete_user_v2(union_id=self.new_union_id)
            self.log_info(f"删除用户{{self.new_union_id}}结果{{rsp}}")


class {test_case_name}03Test(ApiTestCaseBase):
    """
        启用用户, 非管理员启用租户（角色越权）
        1.创建用户
        2.新用户登录目标系统
        3.停用用户
        4.获取用户详情
        5.启用用户
        6.获取用户详情
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user, body, create_rsp, new_cookie = [None] * 5
    super_user_x, super_acc_x = [None] * 2
    account_id = ""
    union_id = ""
    new_union_id = ""
    new_cookie = ""
    new_account_id = ""

    def pre_test(self):
        self.start_step("获取账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        auth_type = ["cgi", "internal", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(auth_type=auth_type, app="doc", acc=self.super_acc)
        self.account_id = self.super_acc[2]
        self.union_id = self.super_acc[3]

        self.new_account_id = self.account_id

        self.start_step("获取超管账号并实例化")
        self.super_acc_x = self.get_account_new(group_name="doc", role=0)
        self.super_user_x = ApiClientBase(acc=self.super_acc_x, auth_type=["cgi"])

    def run_test(self):
        self.start_step("获取租户根部门")
        rsp = self.super_user.get_root_unit_id_api()
        self.parent_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取租户{{self.new_account_id}}的根部门{{self.parent_id}}")

        self.new_user_name = f"AddUserWith目标系统_{{generate_random_string(5)}}"
        phone = rand_phone_num()
        alias_id = generate_random_string(10)
        self.start_step("在新部门下创建用户")
        params = {{
            "name": self.new_user_name,
            "mobile": f"+86 {{phone}}",
            "unitIds": [self.parent_id],
            "aliasId": alias_id,
            "username": phone
        }}
        rsp = self.super_user.create_user_v2(**params, check_code=200)
        self.new_union_id = rsp["content"]["unionId"]
        self.sleep(5)

        if self.config.get('CUR_ENV').startswith("private"):
            self.start_step("重置并获取用户密码")
            self.log_info(f"当前环境为private, 跳过发送验证码")
            credential = self.super_user.encrypt_password(phone, self.super_acc[1])
            self.super_user.reset_password_admin_v3(union_id=self.new_union_id, credential=credential)
            self.start_step("普通用户密码登录获取Cookie")
            self.normal_acc = [phone, self.super_acc[1], self.super_acc[2], self.new_union_id]
            self.normal_user = ApiClientBase(auth_type=["cgi"], app="doc", acc=self.normal_acc)
            self.new_cookie = self.normal_user.cookie
        else:
            self.start_step("发送验证码")
            params = {{
                "event": "login",
                "mobile": "+86 " + phone
            }}
            rsp = self.super_user.send_verification_code(**params)
            verificationSessionId = rsp["content"]["verificationSessionId"]
            if 'Set-Cookie' in rsp["headers"]:
                self.new_cookie = rsp["headers"]["Set-Cookie"]
            self.log_info(f"[send_verification_code] cookie={{self.new_cookie}}")

            self.start_step("获取验证码")
            body = {{
                "event": "login",
                "mobile": "+86" + phone
            }}
            sms_code = self.get_verify_sms_code(**body)

            self.start_step("验证码登录")
            body = {{
                "verificationCode": sms_code,
                "verificationSessionId": verificationSessionId
            }}
            rsp = self.super_user.login_sms(cookie=self.new_cookie, **body)
            if 'Set-Cookie' in rsp["headers"]:
                self.new_cookie = rsp["headers"]["Set-Cookie"]
            self.log_info(f"[login_sms] cookie={{self.new_cookie}}")

            option_type = rsp["content"]["next"]["type"]
            if option_type == "ACCOUNT_OPTIONS" or option_type == "ACCOUNT_CREATE":
                self.start_step("登录租户")
                body = {{
                    "id": self.account_id
                }}
                rsp = self.super_user.choose_account(cookie=self.new_cookie, **body)
                if "Set-Cookie" in rsp["headers"]:
                    self.new_cookie = rsp["headers"]["Set-Cookie"]
                self.log_info(f"[choose_account] cookie={{self.new_cookie}}")
            elif option_type == "HANDSHAKE_OPTIONS":
                handshakes = []
                for handshake in rsp["content"]["next"]["handshakeOptions"]["handshakes"]:
                    handshake_info = {{
                        "mobile": "+86 " + phone,
                        "handshakeId": handshake["handshakeId"]
                    }}
                    handshakes.append(handshake_info)

                self.start_step("加入租户")
                body = {{
                    "handshakes": handshakes
                }}
                rsp = self.super_user.accept_handshakes(cookie=self.new_cookie, **body)
                if "Set-Cookie" in rsp["headers"]:
                    self.new_cookie = rsp["headers"]["Set-Cookie"]
                self.log_info(f"[accept_handshakes] cookie={{self.new_cookie}}")
                if rsp["content"]["next"]["type"] == "ACCOUNT_OPTIONS":
                    self.start_step("登录租户")
                    body = {{
                        "id": self.account_id
                    }}
                    rsp = self.super_user.choose_account(cookie=self.new_cookie, **body)
                    self.new_cookie = rsp["headers"]["Set-Cookie"]
            time.sleep(5)

        self.start_step("查看用户详情")
        rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
        self.log_info(f"查看用户详情{{self.new_union_id}}结果{{rsp}}")
        status = rsp["content"]["status"]
        self.assert_equal("查看用户详情, 预期status=Enabled", status == "Enabled")

        self.start_step("停用用户")
        rsp = self.super_user.disable_users_of_admin_v3(union_id=self.new_union_id)
        self.log_info(f"停用用户{{self.new_union_id}}结果{{rsp}}")

        self.start_step("查看用户详情")
        rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
        self.log_info(f"查看用户详情{{self.new_union_id}}结果{{rsp}}")
        status = rsp["content"]["status"]
        self.assert_equal("查看用户详情, 预期status=Disabled", status == "Disabled")

        # TODO, 接口调用
        self.start_step("启用用户")
        rsp = self.super_user_x.enable_users_of_admin_v3(union_id=self.new_union_id, check_code=403)
        self.log_info(f"启用用户{{self.new_union_id}}结果{{rsp}}")

        self.start_step("查看用户详情")
        rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
        self.log_info(f"查看用户详情{{self.new_union_id}}结果{{rsp}}")
        status = rsp["content"]["status"]
        self.assert_equal("查看用户详情, 预期status=Disabled", status == "Disabled")

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"删除用户{{self.new_union_id}}")
            rsp = self.super_user.delete_user_v2(union_id=self.new_union_id)
            self.log_info(f"删除用户{{self.new_union_id}}结果{{rsp}}")


if __name__ == '__main__':
    {test_case_name}01Test().debug_run()
    {test_case_name}02Test().debug_run()
    {test_case_name}03Test().debug_run()

```

## 模板说明

### 1. 适用场景

该模板适用于启用用户相关接口的测试，基于 `EnableUser01Test` 设计，包含三种测试场景：

#### 1.1 Test01 - 正常场景测试
- **目的**：验证启用用户功能在正常情况下的完整流程
- **前置条件**：
  - 获取超管账号（`group_name="doc"`, `role=1`）
  - 实例化 `ApiClientBase` 客户端（支持多种认证方式）
- **测试执行**：
  1. 获取租户根部门
  2. 创建新用户
  3. 新用户登录目标系统（包含验证码登录流程）
  4. 查看用户详情（预期status=Enabled）
  5. 停用用户
  6. 查看用户详情（预期status=Disabled）
  7. **在 `# TODO, 接口调用` 处添加具体接口测试逻辑**（启用用户）
  8. 查看用户详情（预期status=Enabled）
- **后置清理**：删除创建的用户

#### 1.2 Test02 - 租户越权验证测试
- **目的**：验证不同租户之间的用户操作隔离
- **前置条件**：
  - 获取两个不同租户的超管账号
  - 租户A：`group_name="doc"`
  - 租户B：`group_name="sogou"`
- **测试执行**：使用租户B的超管账号启用租户A的用户，预期返回400
- **后置清理**：删除创建的用户

#### 1.3 Test03 - 角色越权验证测试
- **目的**：验证不同角色之间的权限控制
- **前置条件**：
  - 获取同一租户的两个不同角色的账号
  - 超管账号：`group_name="doc"`, `role=1`
  - 普通成员：`group_name="doc"`, `role=0`
- **测试执行**：使用普通成员账号启用用户，预期返回403
- **后置清理**：删除创建的用户

### 2. 模板特性

**完整的用户生命周期管理：**
1. **pre_test 阶段**：获取测试账号和初始化客户端
2. **run_test 阶段**：创建用户 → 用户登录 → 停用用户 → 启用用户（在TODO处添加）
3. **post_test 阶段**：清理创建的用户

**客户端类型说明：**
- **ApiClientBase**：通用客户端，支持多种认证方式（`["cgi", "internal", "openapi", "u-openapi"]`）

**认证方式：**
- **CGI认证**：使用cookie方式
- **内部认证**：internal认证
- **OpenAPI认证**：使用 `self.super_user.openapi_header`
- **U-OpenAPI认证**：使用 `self.super_user.u_openapi_header`

**登录流程处理：**
- 支持private环境和非private环境的不同登录方式
- 包含验证码发送、验证码登录、租户选择、加入租户等完整流程
- 自动处理cookie传递和更新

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

#### 3.2 在 TODO 处添加接口调用

**关键点：** 在模板中的 `# TODO, 接口调用` 处添加具体的接口测试逻辑。

**Test01 - 正常场景示例：**
```python
# TODO, 接口调用
self.start_step("启用用户")
rsp = self.super_user.enable_users_of_admin_v3(union_id=self.new_union_id)
self.log_info(f"启用用户{self.new_union_id}结果{rsp}")

self.start_step("查看用户详情")
rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
self.log_info(f"查看用户详情{self.new_union_id}结果{rsp}")
status = rsp["content"]["status"]
self.assert_equal("查看用户详情, 预期status=Enabled", status == "Enabled")
```

**Test02 - 租户越权示例：**
```python
# TODO, 接口调用
self.start_step("启用用户")
rsp = self.super_user_x.enable_users_of_admin_v3(union_id=self.new_union_id, check_code=400)
self.log_info(f"启用用户{self.new_union_id}结果{rsp}")

self.start_step("查看用户详情")
rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
self.log_info(f"查看用户详情{self.new_union_id}结果{rsp}")
status = rsp["content"]["status"]
self.assert_equal("查看用户详情, 预期status=Disabled", status == "Disabled")
```

**Test03 - 角色越权示例：**
```python
# TODO, 接口调用
self.start_step("启用用户")
rsp = self.super_user_x.enable_users_of_admin_v3(union_id=self.new_union_id, check_code=403)
self.log_info(f"启用用户{self.new_union_id}结果{rsp}")

self.start_step("查看用户详情")
rsp = self.super_user.get_user_api_v1(union_id=self.new_union_id)
self.log_info(f"查看用户详情{self.new_union_id}结果{rsp}")
status = rsp["content"]["status"]
self.assert_equal("查看用户详情, 预期status=Disabled", status == "Disabled")
```

### 4. 注意事项

1. **用户创建**：使用随机生成的手机号、alias_id和用户名避免冲突
2. **用户登录**：完整的登录流程包含验证码发送、验证码验证、租户选择等步骤
3. **用户清理**：必须在 `post_test` 中删除创建的用户，避免数据污染
4. **认证方式**：
   - 正常场景使用默认check_code（通常200）
   - 租户越权场景使用 `check_code=400`
   - 角色越权场景使用 `check_code=403`
5. **延迟处理**：
   - 创建用户后需要 `self.sleep(5)` 等待用户同步
   - 登录完成后需要 `time.sleep(5)` 等待会话建立
6. **状态验证**：每次操作后都需要查看用户详情验证状态变化
7. **环境适配**：private环境和非private环境的登录流程不同，模板已做处理

### 5. 权限说明

**所需权限：**
- 用户创建权限
- 用户启用权限
- 用户停用权限
- 用户删除权限
- 用户详情查看权限

**权限验证规则：**
- 超管（`role=1`）：拥有所有权限
- 普通成员（`role=0`）：无管理权限，返回403
- 跨租户访问：返回400

### 6. 参考示例

该模板基于以下测试用例设计：
- `testcases/cgi_testcase/admin_testcase/users/enable_users_of_admin_v3.py`
  - `EnableUser01Test`：正常场景
  - `EnableUser02Test`：租户越权验证
  - `EnableUser03Test`：角色越权验证
