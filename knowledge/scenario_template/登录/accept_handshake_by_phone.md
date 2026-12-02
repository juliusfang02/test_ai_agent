# 手机号接受邀请场景越权用例模板

基于 `AuthnSmsTest02` 场景用例，适用于手机号接受邀请相关接口的越权测试。

## 场景用例模板（AuthnSmsTest02）

```python
# -*- coding: utf-8 -*
# @Time    : {当前时间}
# @Author  : gillguo
# @File    : {文件名}.py
import time
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase
from libs.function.tools import timestamp, generate_random_string, get_random_phone


class AuthnSmsTest02(ApiTestCaseBase):
    """
    手机号接受邀请-正常场景测试
    """

    owner = "gillguo"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    admin_phone = ""

    new_department_id = ""
    new_union_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]
        self.admin_phone = self.super_acc[0]

        # 获取根部门
        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        # 创建部门
        early_ctime = timestamp("MS")
        department_name = f"create_dept_{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": self.root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

    def run_test(self):
        # 创建用户
        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        cur_phone = get_random_phone()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": cur_phone,
            "email": "",
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        # 接口调用 - 正常场景：超管发送手机邀请
        self.start_step("发送手机邀请")
        params = {
            "notificationType": [
                "Invitation"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送手机邀请{rsp}")

        self.start_step("获取手机邀请链接")
        rsp = self.super_user.get_verify_sms_code(phone=cur_phone)
        self.logger_info(f"获取手机邀请链接{rsp}")
        http_info = rsp.split("（链接7天有效）：")[1]
        invitation_url = http_info.split("前往加入")[0].replace("\n", "")
        self.logger_info(f"解析到invitation_url: {invitation_url}")

        handshake_info = rsp.split("invitation?")[1]
        params = handshake_info.split("&")[0]
        handshake_id = params.split("=")[1]
        self.logger_info(f"解析到handshake_id: {handshake_id}")

        self.start_step("点击手机链接")
        rsp = self.super_user.go_invitation_url(redirect_url=invitation_url, check_code=200, allow_redirects=True)
        self.logger_info(f"点击手机链接响应: {rsp}")

        self.start_step("手机号激活")
        params = {
            "phone": cur_phone
        }
        rsp = self.super_user.take_handshake_with_phone(handshake_id=handshake_id, **params)
        self.logger_info(f"手机号激活响应: {rsp}")

        self.start_step("向手机发送验证码")
        rsp = self.super_user.send_verification_code_to_sms(phone=cur_phone)
        self.logger_info(f"向手机发送验证码结果{rsp}")
        verification_session_id = rsp["content"]["verificationSessionId"]
        state_token = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"state_token: {state_token}")

        self.start_step("获取手机验证码")
        rsp = self.super_user.get_verify_sms_code(phone=cur_phone)
        self.logger_info(f"获取手机验证码{rsp}")
        verification_code = rsp

        # TODO, 接口调用
        # 接受邀请
        self.start_step("接受邀请")
        params = {
            "handshakes": [{
                "mobile": f"+86 {cur_phone}",
                "handshakeId": handshake_id
            }],
            "app": "doc"
        }
        rsp = self.super_user.accept_handshakes(cookie=state_token, **params)
        self.logger_info(f"接受邀请{rsp}")
        option_type = rsp["content"]["next"]["type"]
        self.assert_equal(f"接受邀请，预期optionType=ACCOUNT_OPTIONS",
                          option_type == "ACCOUNT_OPTIONS")
        accounts = rsp["content"]["next"]["accountOptions"]["accounts"]
        has_account = False
        for account_info in accounts:
            account_id = account_info["id"]
            if f"{account_id}" == self.account_id:
                has_account = True
                break
        self.assert_equal(f"接受邀请，预期account_id={self.account_id}", has_account is True)
        new_cookie = rsp["headers"]["Set-Cookie"]
        if option_type == "ACCOUNT_OPTIONS":
            self.start_step("登录租户")
            body = {
                "id": self.account_id
            }
            rsp = self.super_user.choose_account(cookie=new_cookie, **body)
            login_cookie = rsp["headers"]["Set-Cookie"]
            self.logger_info(f"登录租户结果{rsp}")
            self.assert_equal("登录租户，预期返回成功",
                              rsp["content"]["next"]["type"] == "LOGIN_SUCCESS")
            self.start_step("获取用户信息")
            rsp = self.super_user.get_self_v3(cookie=login_cookie)
            self.logger_info(f"获取用户信息{rsp}")
            name = rsp["content"]["data"]["accountUser"]["name"]
            self.assert_equal("用户名称不一致", name == self.new_user_name)

    def post_test(self):
        self.start_step("清理测试数据")
        # 删除用户
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")

        # 删除部门
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")


if __name__ == "__main__":
    AuthnSmsTest02().debug_run()
    pass

```

## 越权用例模板结构

```python
# -*- coding: utf-8 -*
# @Time    : {当前时间}
# @Author  : gillguo
# @File    : {文件名}.py
import time
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase
from libs.function.tools import timestamp, generate_random_string, get_random_phone
from settings import TEST_ENV


class AcceptHandshakeByPhoneOP01Test(ApiTestCaseBase):
    """
    手机号接受邀请-正常场景测试
    """

    owner = "gillguo"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    admin_phone = ""

    new_department_id = ""
    new_union_id = ""
    domain_name_suffix = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]
        self.admin_phone = self.super_acc[0]

        if TEST_ENV == "prerelease":
            self.domain_name_suffix = "pre-account.tencent.com"
        elif TEST_ENV == "pub":
            self.domain_name_suffix = "account.tencent.com"
        if TEST_ENV.find("ci-") != -1 or TEST_ENV.find("CI-") != -1:
            self.domain_name_suffix = f"{TEST_ENV}-account.tencent.com"

        # 获取根部门
        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(
            headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        # 创建部门
        early_ctime = timestamp("MS")
        department_name = f"create_dept_{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": self.root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

    def run_test(self):
        # 创建用户
        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        cur_phone = get_random_phone()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": cur_phone,
            "email": "",
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        self.start_step("发送手机邀请")
        params = {
            "notificationType": [
                "Invitation"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送手机邀请{rsp}")

        self.start_step("获取手机邀请链接")
        rsp = self.super_user.get_verify_sms_code(phone=cur_phone)
        self.logger_info(f"获取手机邀请链接{rsp}")
        http_info = rsp.split("（链接7天有效）：")[1]
        invitation_url = http_info.split("前往加入")[0].replace("\n", "")
        self.logger_info(f"解析到invitation_url: {invitation_url}")

        handshake_info = rsp.split("invitation?")[1]
        params = handshake_info.split("&")[0]
        handshake_id = params.split("=")[1]
        self.logger_info(f"解析到handshake_id: {handshake_id}")

        self.start_step("点击手机链接")
        rsp = self.super_user.go_invitation_url(redirect_url=invitation_url, check_code=200, allow_redirects=True)
        self.logger_info(f"点击手机链接响应: {rsp}")

        self.start_step("手机号激活")
        params = {
            "phone": cur_phone
        }
        rsp = self.super_user.take_handshake_with_phone(handshake_id=handshake_id, **params)
        self.logger_info(f"手机号激活响应: {rsp}")

        self.start_step("向手机发送验证码")
        rsp = self.super_user.send_verification_code_to_sms(phone=cur_phone)
        self.logger_info(f"向手机发送验证码结果{rsp}")
        verification_session_id = rsp["content"]["verificationSessionId"]
        state_token = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"state_token: {state_token}")

        self.start_step("获取手机验证码")
        rsp = self.super_user.get_verify_sms_code(phone=cur_phone)
        self.logger_info(f"获取手机验证码{rsp}")
        verification_code = rsp

        # TODO, 接口调用
        # 接受邀请
        self.start_step("接受邀请")
        params = {
            "handshakes": [{
                "mobile": f"+86 {cur_phone}",
                "handshakeId": handshake_id
            }],
            "app": "doc"
        }
        rsp = self.super_user.accept_handshakes(cookie=state_token, **params)
        self.logger_info(f"接受邀请{rsp}")
        option_type = rsp["content"]["next"]["type"]
        self.assert_equal(f"接受邀请，预期optionType=ACCOUNT_OPTIONS",
                          option_type == "ACCOUNT_OPTIONS")
        accounts = rsp["content"]["next"]["accountOptions"]["accounts"]
        has_account = False
        for account_info in accounts:
            account_id = account_info["id"]
            if f"{account_id}" == self.account_id:
                has_account = True
                break
        self.assert_equal(f"接受邀请，预期account_id={self.account_id}", has_account is True)
        new_cookie = rsp["headers"]["Set-Cookie"]
        if option_type == "ACCOUNT_OPTIONS":
            self.start_step("登录租户")
            body = {
                "id": self.account_id
            }
            rsp = self.super_user.choose_account(cookie=new_cookie, **body)
            login_cookie = rsp["headers"]["Set-Cookie"]
            self.logger_info(f"登录租户结果{rsp}")
            self.assert_equal("登录租户，预期返回成功",
                              rsp["content"]["next"]["type"] == "LOGIN_SUCCESS")
            self.start_step("获取用户信息")
            rsp = self.super_user.get_self_v3(cookie=login_cookie)
            self.logger_info(f"获取用户信息{rsp}")
            name = rsp["content"]["data"]["accountUser"]["name"]
            self.assert_equal("用户名称不一致", name == self.new_user_name)

    def post_test(self):
        self.start_step("清理测试数据")
        # 删除用户
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")

        # 删除部门
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(
                department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")


class {接口名称}OP02Test(ApiTestCaseBase):
    """
    {接口功能描述}-无权限越权
    """

    owner = "gillguo"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    admin_phone = ""

    new_department_id = ""
    new_union_id = ""
    domain_name_suffix = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]
        self.admin_phone = self.super_acc[0]

        if TEST_ENV == "prerelease":
            self.domain_name_suffix = "pre-account.tencent.com"
        elif TEST_ENV == "pub":
            self.domain_name_suffix = "account.tencent.com"
        if TEST_ENV.find("ci-") != -1 or TEST_ENV.find("CI-") != -1:
            self.domain_name_suffix = f"{TEST_ENV}-account.tencent.com"

        # 获取根部门
        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(
            headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        # 创建部门
        early_ctime = timestamp("MS")
        department_name = f"create_dept_{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": self.root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

    def run_test(self):
        # 创建用户
        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        cur_phone = get_random_phone()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": cur_phone,
            "email": "",
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        self.start_step("发送手机邀请")
        params = {
            "notificationType": [
                "Invitation"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送手机邀请{rsp}")

        self.start_step("获取手机邀请链接")
        rsp = self.super_user.get_verify_sms_code(phone=cur_phone)
        self.logger_info(f"获取手机邀请链接{rsp}")
        http_info = rsp.split("（链接7天有效）：")[1]
        invitation_url = http_info.split("前往加入")[0].replace("\n", "")
        self.logger_info(f"解析到invitation_url: {invitation_url}")

        handshake_info = rsp.split("invitation?")[1]
        params = handshake_info.split("&")[0]
        handshake_id = params.split("=")[1]
        self.logger_info(f"解析到handshake_id: {handshake_id}")

        self.start_step("点击手机链接")
        rsp = self.super_user.go_invitation_url(redirect_url=invitation_url, check_code=200, allow_redirects=True)
        self.logger_info(f"点击手机链接响应: {rsp}")

        self.start_step("手机号激活")
        params = {
            "phone": cur_phone
        }
        rsp = self.super_user.take_handshake_with_phone(handshake_id=handshake_id, **params)
        self.logger_info(f"手机号激活响应: {rsp}")

        self.start_step("向手机发送验证码")
        rsp = self.super_user.send_verification_code_to_sms(phone=cur_phone)
        self.logger_info(f"向手机发送验证码结果{rsp}")
        verification_session_id = rsp["content"]["verificationSessionId"]
        state_token = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"state_token: {state_token}")

        self.start_step("获取手机验证码")
        rsp = self.super_user.get_verify_sms_code(phone=cur_phone)
        self.logger_info(f"获取手机验证码{rsp}")
        verification_code = rsp

        # TODO, 接口调用
        # 使用空cookie或无效凭证调用接口，测试无权限越权
        # 手机号接受邀请-无权限越权测试（不携带 state_token cookie）
        self.start_step("手机号接受邀请-无权限越权测试")
        rsp = self.super_user.accept_handshake_by_phone(
            cookie="",
            verification_code=verification_code,
            session_id=verification_session_id,
            handshake_id=handshake_id,
            check_code=401)
        self.logger_info(f"无权限越权测试结果{rsp}")
        self.assert_equal("无权限越权应返回401", rsp["status_code"] == 401)

    def post_test(self):
        self.start_step("清理测试数据")
        # 删除用户
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")

        # 删除部门
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(
                department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")


class {接口名称}OP03Test(ApiTestCaseBase):
    """
    {接口功能描述}-租户越权
    """

    owner = "gillguo"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    admin_phone = ""

    other_acc, other_user = [None] * 2
    other_account_id = ""
    other_user_id = ""

    new_department_id = ""
    new_union_id = ""
    domain_name_suffix = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]
        self.admin_phone = self.super_acc[0]

        self.start_step("获取其他租户账号并实例化")
        self.other_acc = self.get_account_new(group_name="sogou", role=1)
        self.other_user = ApiClientBase(acc=self.other_acc, app="sogouinput", auth_type=cur_auth_type)
        self.other_account_id = self.other_acc[2]
        self.other_user_id = self.other_acc[3]

        if TEST_ENV == "prerelease":
            self.domain_name_suffix = "pre-account.tencent.com"
        elif TEST_ENV == "pub":
            self.domain_name_suffix = "account.tencent.com"
        if TEST_ENV.find("ci-") != -1 or TEST_ENV.find("CI-") != -1:
            self.domain_name_suffix = f"{TEST_ENV}-account.tencent.com"

        # 获取根部门
        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(
            headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        # 创建部门
        early_ctime = timestamp("MS")
        department_name = f"create_dept_{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": self.root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

    def run_test(self):
        # 创建用户
        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        cur_phone = get_random_phone()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": cur_phone,
            "email": "",
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        self.start_step("发送手机邀请")
        params = {
            "notificationType": [
                "Invitation"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送手机邀请{rsp}")

        self.start_step("获取手机邀请链接")
        rsp = self.super_user.get_verify_sms_code(phone=cur_phone)
        self.logger_info(f"获取手机邀请链接{rsp}")
        http_info = rsp.split("（链接7天有效）：")[1]
        invitation_url = http_info.split("前往加入")[0].replace("\n", "")
        self.logger_info(f"解析到invitation_url: {invitation_url}")

        handshake_info = rsp.split("invitation?")[1]
        params = handshake_info.split("&")[0]
        handshake_id = params.split("=")[1]
        self.logger_info(f"解析到handshake_id: {handshake_id}")

        self.start_step("点击手机链接")
        rsp = self.super_user.go_invitation_url(redirect_url=invitation_url, check_code=200, allow_redirects=True)
        self.logger_info(f"点击手机链接响应: {rsp}")

        self.start_step("手机号激活")
        params = {
            "phone": cur_phone
        }
        rsp = self.super_user.take_handshake_with_phone(handshake_id=handshake_id, **params)
        self.logger_info(f"手机号激活响应: {rsp}")

        self.start_step("向手机发送验证码")
        rsp = self.super_user.send_verification_code_to_sms(phone=cur_phone)
        self.logger_info(f"向手机发送验证码结果{rsp}")
        verification_session_id = rsp["content"]["verificationSessionId"]
        state_token = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"state_token: {state_token}")

        self.start_step("获取手机验证码")
        rsp = self.super_user.get_verify_sms_code(phone=cur_phone)
        self.logger_info(f"获取手机验证码{rsp}")
        verification_code = rsp

        # TODO, 接口调用
        # 使用other_user（其他租户）调用接口，测试租户越权
        # 手机号接受邀请-租户越权测试（使用其他租户账号携带 state_token 接受邀请）
        self.start_step("手机号接受邀请-租户越权测试")
        rsp = self.other_user.accept_handshake_by_phone(
            cookie=state_token,
            verification_code=verification_code,
            session_id=verification_session_id,
            handshake_id=handshake_id,
            check_code=400)
        self.logger_info(f"租户越权测试结果{rsp}")
        self.assert_equal("租户越权应返回400", rsp["status_code"] == 400)

    def post_test(self):
        self.start_step("清理测试数据")
        # 删除用户
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")

        # 删除部门
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(
                department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")


class {接口名称}OP04Test(ApiTestCaseBase):
    """
    {接口功能描述}-角色越权
    """

    owner = "gillguo"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""
    admin_phone = ""

    other_acc, other_user = [None] * 2
    other_account_id = ""
    other_user_id = ""

    new_department_id = ""
    new_union_id = ""
    domain_name_suffix = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]
        self.admin_phone = self.super_acc[0]

        self.start_step("获取其他角色账号并实例化")
        self.other_acc = self.get_account_new(group_name="doc", role=0)
        self.other_user = ApiClientBase(acc=self.other_acc, app="doc", auth_type=cur_auth_type)
        self.other_account_id = self.other_acc[2]
        self.other_user_id = self.other_acc[3]

        if TEST_ENV == "prerelease":
            self.domain_name_suffix = "pre-account.tencent.com"
        elif TEST_ENV == "pub":
            self.domain_name_suffix = "account.tencent.com"
        if TEST_ENV.find("ci-") != -1 or TEST_ENV.find("CI-") != -1:
            self.domain_name_suffix = f"{TEST_ENV}-account.tencent.com"

        # 获取根部门
        self.start_step("【u-token】获取根部门")
        rsp = self.super_user.get_root_department_openapi_v3(
            headers=self.super_user.u_openapi_header)
        self.logger_info(f"获取根部门{rsp}")
        self.root_department_id = rsp["content"]["data"]["roots"][0]["department_id"]

        # 创建部门
        early_ctime = timestamp("MS")
        department_name = f"create_dept_{early_ctime}"
        params = {
            "department_name": department_name,
            "parent_id": self.root_department_id,
        }
        self.start_step("【u-token】创建部门")
        rsp = self.super_user.create_department_openapi_v3(**params)
        self.logger_info(f"创建部门{rsp}")
        self.new_department_id = rsp["content"]["data"]["department_id"]

    def run_test(self):
        # 创建用户
        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        current_time = time.strftime('%Y-%m-%d', time.localtime())
        curr_date = f"{current_time}"
        cur_phone = get_random_phone()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": cur_phone,
            "email": "",
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        self.start_step("发送手机邀请")
        params = {
            "notificationType": [
                "Invitation"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送手机邀请{rsp}")

        self.start_step("获取手机邀请链接")
        rsp = self.super_user.get_verify_sms_code(phone=cur_phone)
        self.logger_info(f"获取手机邀请链接{rsp}")
        http_info = rsp.split("（链接7天有效）：")[1]
        invitation_url = http_info.split("前往加入")[0].replace("\n", "")
        self.logger_info(f"解析到invitation_url: {invitation_url}")

        handshake_info = rsp.split("invitation?")[1]
        params = handshake_info.split("&")[0]
        handshake_id = params.split("=")[1]
        self.logger_info(f"解析到handshake_id: {handshake_id}")

        self.start_step("点击手机链接")
        rsp = self.super_user.go_invitation_url(redirect_url=invitation_url, check_code=200, allow_redirects=True)
        self.logger_info(f"点击手机链接响应: {rsp}")

        self.start_step("手机号激活")
        params = {
            "phone": cur_phone
        }
        rsp = self.super_user.take_handshake_with_phone(handshake_id=handshake_id, **params)
        self.logger_info(f"手机号激活响应: {rsp}")

        self.start_step("向手机发送验证码")
        rsp = self.super_user.send_verification_code_to_sms(phone=cur_phone)
        self.logger_info(f"向手机发送验证码结果{rsp}")
        verification_session_id = rsp["content"]["verificationSessionId"]
        state_token = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"state_token: {state_token}")

        self.start_step("获取手机验证码")
        rsp = self.super_user.get_verify_sms_code(phone=cur_phone)
        self.logger_info(f"获取手机验证码{rsp}")
        verification_code = rsp

        # TODO, 接口调用
        # 使用other_user（普通成员）调用接口，测试角色越权
        # 手机号接受邀请-角色越权测试（使用普通成员账号携带 state_token 接受邀请）
        self.start_step("手机号接受邀请-角色越权测试")
        rsp = self.other_user.accept_handshake_by_phone(
            cookie=state_token,
            verification_code=verification_code,
            session_id=verification_session_id,
            handshake_id=handshake_id,
            check_code=400)
        self.logger_info(f"角色越权测试结果{rsp}")
        self.assert_equal("角色越权测试", rsp["status_code"] == 400)  # 根据业务规则调整预期结果

    def post_test(self):
        self.start_step("清理测试数据")
        # 删除用户
        if self.new_union_id != "":
            self.start_step(f"【u-token】删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_openapi_v3(union_id=self.new_union_id)
            self.logger_info(f"删除用户{rsp}")

        # 删除部门
        if self.new_department_id != "":
            self.start_step("【u-token】删除部门")
            rsp = self.super_user.delete_department_openapi_v3(
                department_id=self.new_department_id)
            self.logger_info(f"删除部门{rsp}")


if __name__ == "__main__":
    {接口名称}OP01Test().debug_run()
    # {接口名称}OP02Test().debug_run()
    # {接口名称}OP03Test().debug_run()
    # {接口名称}OP04Test().debug_run()
    pass

```

## 模板说明

### 适用场景
- 手机号接受邀请相关接口的越权测试
- 需要完整的用户创建、手机邀请激活、验证码发送、接受邀请流程的测试场景
- 包含无权限越权、租户越权和角色越权的测试场景
- 可被其他需要手机号接受邀请前置的接口测试调用

### 场景用例模板（AuthnSmsTest02）说明

`AuthnSmsTest02` 是手机号接受邀请的完整场景用例，包含以下完整流程：

1. **初始化阶段**：获取超管账号、配置环境域名、创建测试部门
2. **创建测试用户**：使用随机用户名和随机手机号（`get_random_phone()`）创建用户
3. **发送邀请**：调用 `notify_user_v2(notificationType=["Invitation"])` 发送手机邀请
4. **获取邀请链接**：调用 `get_verify_sms_code(phone)` 获取短信内容，解析 `invitation_url` 和 `handshake_id`
5. **点击手机链接**：调用 `go_invitation_url(redirect_url, allow_redirects=True)` 模拟点击邀请链接
6. **手机号激活**：调用 `take_handshake_with_phone(handshake_id, phone)` 完成手机号激活
7. **发送验证码**：调用 `send_verification_code_to_sms(phone)` 发送登录验证码，获取 `verification_session_id` 和 `state_token`（**TODO接口调用处**）
8. **获取验证码**：再次调用 `get_verify_sms_code(phone)` 获取验证码内容
9. **手机号接受邀请**：调用 `accept_handshake_by_phone(cookie=state_token, verification_code, session_id, handshake_id)`，预期返回 200

### 测试流程
1. **正常场景（OP01Test）**：
   - 获取超管账号并实例化
   - 创建部门和用户（用户需绑定手机号）
   - 发送邀请（`notify_user_v2`）
   - 获取手机邀请链接，解析 `invitation_url` 和 `handshake_id`
   - 点击手机链接（`go_invitation_url`）
   - 手机号激活（`take_handshake_with_phone`）
   - 向手机发送验证码（`send_verification_code_to_sms`），获取 `state_token`
   - 获取手机验证码（`get_verify_sms_code`）
   - 在 `# TODO, 接口调用` 处：调用 `accept_handshake_by_phone(cookie=state_token, ...)` 完成手机号接受邀请
   - 清理测试数据

2. **无权限越权场景（OP02Test）**：
   - 完成手机号激活和验证码获取流程
   - 在 `# TODO, 接口调用` 处：调用 `accept_handshake_by_phone(cookie="", ...)` 不携带 state_token
   - 验证应返回401错误

3. **租户越权场景（OP03Test）**：
   - 使用两个不同租户的账号（doc 和 sogou）
   - 租户A完成手机号激活并获取验证码和 state_token
   - 在 `# TODO, 接口调用` 处：调用 `other_user.accept_handshake_by_phone(cookie=state_token, ...)` 使用其他租户账号接受邀请
   - 验证应返回400错误

4. **角色越权场景（OP04Test）**：
   - 使用同一租户的不同角色账号（超管role=1 和 普通成员role=0）
   - 超管完成手机号激活并获取验证码和 state_token
   - 在 `# TODO, 接口调用` 处：调用 `other_user.accept_handshake_by_phone(cookie=state_token, ...)` 使用普通成员账号接受邀请
   - 根据业务规则验证（部分场景可能允许普通用户接受邀请）

### 关键步骤
1. **创建用户**：使用 `get_random_phone()` 生成随机手机号，必须设置 `mobile` 字段
2. **发送邀请**：调用 `notify_user_v2(notificationType=["Invitation"])` 触发手机邀请
3. **解析邀请链接**：从 `get_verify_sms_code` 返回内容中解析 `invitation_url` 和 `handshake_id`
4. **点击手机链接**：调用 `go_invitation_url(redirect_url, allow_redirects=True)` 模拟点击
5. **手机号激活**：调用 `take_handshake_with_phone(handshake_id, phone)` 完成激活（必须在发送验证码前完成）
6. **发送验证码**：调用 `send_verification_code_to_sms(phone)` 获取 `verification_session_id` 和 `state_token`
7. **获取验证码**：再次调用 `get_verify_sms_code(phone)` 获取验证码
8. **手机号接受邀请**：在 `# TODO, 接口调用` 处添加 `accept_handshake_by_phone` 接口调用

### 认证方式
- CGI + OpenAPI + U-OpenAPI 认证
- 使用 `cur_auth_type = ["cgi", "openapi", "u-openapi"]`

### 关键接口
- `notify_user_v2`: 发送手机邀请通知
- `get_verify_sms_code`: 获取手机邀请链接/验证码内容
- `go_invitation_url`: 点击手机邀请链接（模拟用户点击）
- `take_handshake_with_phone`: 手机号激活（完成手机号绑定）
- `send_verification_code_to_sms`: 向手机发送登录验证码（返回 `state_token`）
- `accept_handshake_by_phone`: 使用手机验证码接受邀请（手机号接受邀请核心接口）

### 注意事项
1. 必须在 `# TODO, 接口调用` 注释处添加具体的接口测试逻辑
2. 创建用户时必须设置 `mobile` 字段（使用 `get_random_phone()` 生成随机手机号）
3. **手机号激活必须在发送验证码之前完成**，否则验证码发送会失败
4. `accept_handshake_by_phone` 需要四个关键参数：`cookie=state_token`、`verification_code`、`session_id`、`handshake_id`
5. `state_token` 从 `send_verification_code_to_sms` 响应的 `headers["Set-Cookie"]` 中获取
6. 租户越权使用不同app（doc vs sogouinput）
7. 角色越权使用相同租户不同角色（role=1 vs role=0）
8. 确保在post_test中清理所有创建的测试数据（用户和部门）
9. 每个测试用例main块最后一行为空行
10. 环境配置（domain_name_suffix）根据 TEST_ENV 动态设置

### 与其他模板的区别
- **vs 邮箱登录模板**：手机号接受邀请使用手机验证码（`accept_handshake_by_phone`），邮箱登录使用邮箱验证码（`login_by_email_with_code`）
- **vs SSO登录模板**：手机号接受邀请专注于验证码接受邀请流程，SSO使用username和密码（`login_by_enterprise_pwd`）
- **vs LDAP登录模板**：手机号接受邀请使用手机验证码，LDAP使用IDP加密密码（`encrypt_password_for_idp`）

### 变量替换说明
- `{当前时间}`: 生成用例时的当前时间
- `{文件名}`: 生成的测试文件名（不含.py后缀）
- `{接口名称}`: 测试的接口名称（驼峰命名，如 `AcceptHandshakeByPhone`）
- `{接口功能描述}`: 接口的功能描述文本（如 `手机号接受邀请`）

... EOF no more lines ...