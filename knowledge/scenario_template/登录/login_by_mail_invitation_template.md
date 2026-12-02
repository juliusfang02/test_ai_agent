# 邮箱验证码登录场景越权用例模板

基于 `LoginByMailOP01Test` 场景用例，适用于邮箱验证码登录相关接口的越权测试。

## 场景用例模板（LoginByMailOP01Test）

```python
# -*- coding: utf-8 -*-
# @Time    : {当前时间}
# @Author  : gillguo
# @File    : {文件名}.py
import time
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase
from libs.function.tools import timestamp, generate_random_string, get_random_email


class LoginByMailOP01Test(ApiTestCaseBase):
    """
    邮箱登录-正常场景测试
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
        cur_email = get_random_email()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": "",
            "email": cur_email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        # 接口调用 - 正常场景：超管发送激活邀请
        self.start_step("发送邀请")
        params = {
            "notificationType": [
                "Invitation"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送重置密码邀请{rsp}")

        self.start_step("获取邮箱邀请链接")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱邀请链接{rsp}")
        http_info = rsp.split("（链接7天有效）：")[1]
        invitation_url = http_info.split("前往加入")[0].replace("\n", "")
        self.logger_info(f"解析到invitation_url: {invitation_url}")

        handshake_info = rsp.split("invitation?")[1]
        params = handshake_info.split("&")[0]
        handshake_id = params.split("=")[1]
        self.logger_info(f"解析到handshake_id: {handshake_id}")

        self.start_step("点击邮箱链接")
        rsp = self.super_user.go_invitation_url(redirect_url=invitation_url, check_code=200, allow_redirects=True)
        self.logger_info(f"点击邮箱链接响应: {rsp}")

        self.start_step("邮箱激活")
        params = {
            "email": cur_email
        }
        rsp = self.super_user.take_handshake_with_mail(handshake_id=handshake_id, **params)
        self.logger_info(f"邮箱激活响应: {rsp}")

        self.start_step("向邮箱发送验证码")
        rsp = self.super_user.send_verification_code_to_mail(email=cur_email)
        self.logger_info(f"向邮箱发送验证码结果{rsp}")
        verification_session_id = rsp["content"]["verificationSessionId"]
        state_token = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"state_token: {state_token}")

        self.start_step("获取邮箱验证码")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱验证码{rsp}")
        verification_code = rsp

        # TODO, 接口调用
        # 邮箱验证码登录
        self.start_step("邮箱登录")
        rsp = self.super_user.login_by_email_with_code(
            cookie=state_token,
            verification_code=verification_code,
            session_id=verification_session_id,
            check_code=200)
        self.logger_info(f"邮箱登录结果{rsp}")
        new_cookie = rsp["headers"]["Set-Cookie"]
        if rsp["content"]["next"]["type"] == "ACCOUNT_OPTIONS":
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
    LoginByMailOP01Test().debug_run()
    pass

```

## 越权用例模板结构

```python
# -*- coding: utf-8 -*-
# @Time    : {当前时间}
# @Author  : gillguo
# @File    : {文件名}.py
import time
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase
from libs.function.tools import timestamp, generate_random_string, get_random_email
from settings import TEST_ENV


class {接口名称}OP01Test(ApiTestCaseBase):
    """
    {接口功能描述}-正常场景测试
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
        cur_email = get_random_email()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": "",
            "email": cur_email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        self.start_step("发送邀请")
        params = {
            "notificationType": [
                "Invitation"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送邀请{rsp}")

        self.start_step("获取邮箱邀请链接")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱邀请链接{rsp}")
        http_info = rsp.split("（链接7天有效）：")[1]
        invitation_url = http_info.split("前往加入")[0].replace("\n", "")
        self.logger_info(f"解析到invitation_url: {invitation_url}")

        handshake_info = rsp.split("invitation?")[1]
        params = handshake_info.split("&")[0]
        handshake_id = params.split("=")[1]
        self.logger_info(f"解析到handshake_id: {handshake_id}")

        self.start_step("点击邮箱链接")
        rsp = self.super_user.go_invitation_url(redirect_url=invitation_url, check_code=200, allow_redirects=True)
        self.logger_info(f"点击邮箱链接响应: {rsp}")

        self.start_step("邮箱激活")
        params = {
            "email": cur_email
        }
        rsp = self.super_user.take_handshake_with_mail(handshake_id=handshake_id, **params)
        self.logger_info(f"邮箱激活响应: {rsp}")

        self.start_step("向邮箱发送验证码")
        rsp = self.super_user.send_verification_code_to_mail(email=cur_email)
        self.logger_info(f"向邮箱发送验证码结果{rsp}")
        verification_session_id = rsp["content"]["verificationSessionId"]
        state_token = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"state_token: {state_token}")

        self.start_step("获取邮箱验证码")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱验证码{rsp}")
        verification_code = rsp

        # TODO, 接口调用
        # 邮箱验证码登录
        self.start_step("邮箱登录")
        rsp = self.super_user.login_by_email_with_code(
            cookie=state_token,
            verification_code=verification_code,
            session_id=verification_session_id,
            check_code=200)
        self.logger_info(f"邮箱登录结果{rsp}")
        self.assert_equal("邮箱登录成功", rsp["status_code"] == 200)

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
        cur_email = get_random_email()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": "",
            "email": cur_email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        self.start_step("发送邀请")
        params = {
            "notificationType": [
                "Invitation"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送邀请{rsp}")

        self.start_step("获取邮箱邀请链接")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱邀请链接{rsp}")
        http_info = rsp.split("（链接7天有效）：")[1]
        invitation_url = http_info.split("前往加入")[0].replace("\n", "")
        self.logger_info(f"解析到invitation_url: {invitation_url}")

        handshake_info = rsp.split("invitation?")[1]
        params = handshake_info.split("&")[0]
        handshake_id = params.split("=")[1]
        self.logger_info(f"解析到handshake_id: {handshake_id}")

        self.start_step("点击邮箱链接")
        rsp = self.super_user.go_invitation_url(redirect_url=invitation_url, check_code=200, allow_redirects=True)
        self.logger_info(f"点击邮箱链接响应: {rsp}")

        self.start_step("邮箱激活")
        params = {
            "email": cur_email
        }
        rsp = self.super_user.take_handshake_with_mail(handshake_id=handshake_id, **params)
        self.logger_info(f"邮箱激活响应: {rsp}")

        self.start_step("向邮箱发送验证码")
        rsp = self.super_user.send_verification_code_to_mail(email=cur_email)
        self.logger_info(f"向邮箱发送验证码结果{rsp}")
        verification_session_id = rsp["content"]["verificationSessionId"]
        self.logger_info(f"verification_session_id: {verification_session_id}")

        self.start_step("获取邮箱验证码")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱验证码{rsp}")
        verification_code = rsp

        # TODO, 接口调用
        # 使用空cookie或无效凭证调用接口，测试无权限越权
        # 邮箱登录-无权限越权测试（不携带 state_token cookie）
        self.start_step("邮箱登录-无权限越权测试")
        rsp = self.super_user.login_by_email_with_code(
            cookie="",
            verification_code=verification_code,
            session_id=verification_session_id,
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
        cur_email = get_random_email()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": "",
            "email": cur_email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        self.start_step("发送邀请")
        params = {
            "notificationType": [
                "Invitation"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送邀请{rsp}")

        self.start_step("获取邮箱邀请链接")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱邀请链接{rsp}")
        http_info = rsp.split("（链接7天有效）：")[1]
        invitation_url = http_info.split("前往加入")[0].replace("\n", "")
        self.logger_info(f"解析到invitation_url: {invitation_url}")

        handshake_info = rsp.split("invitation?")[1]
        params = handshake_info.split("&")[0]
        handshake_id = params.split("=")[1]
        self.logger_info(f"解析到handshake_id: {handshake_id}")

        self.start_step("点击邮箱链接")
        rsp = self.super_user.go_invitation_url(redirect_url=invitation_url, check_code=200, allow_redirects=True)
        self.logger_info(f"点击邮箱链接响应: {rsp}")

        self.start_step("邮箱激活")
        params = {
            "email": cur_email
        }
        rsp = self.super_user.take_handshake_with_mail(handshake_id=handshake_id, **params)
        self.logger_info(f"邮箱激活响应: {rsp}")

        self.start_step("向邮箱发送验证码")
        rsp = self.super_user.send_verification_code_to_mail(email=cur_email)
        self.logger_info(f"向邮箱发送验证码结果{rsp}")
        verification_session_id = rsp["content"]["verificationSessionId"]
        state_token = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"state_token: {state_token}")

        self.start_step("获取邮箱验证码")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱验证码{rsp}")
        verification_code = rsp

        # TODO, 接口调用
        # 使用other_user（其他租户）调用接口，测试租户越权
        # 邮箱登录-租户越权测试（使用其他租户账号携带 state_token 登录）
        self.start_step("邮箱登录-租户越权测试")
        rsp = self.other_user.login_by_email_with_code(
            cookie=state_token,
            verification_code=verification_code,
            session_id=verification_session_id,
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
        cur_email = get_random_email()
        params = {
            "name": self.new_user_name,
            "department_ids": [self.new_department_id],
            "username": self.new_user_name,
            "mobile": "",
            "email": cur_email,
            "join_time": curr_date,
            "alias_id": alias_id
        }
        self.start_step("【u-token】创建用户")
        rsp = self.super_user.create_user_openapi_v3(**params)
        self.logger_info(f"创建用户{rsp}")
        self.new_union_id = rsp["content"]["data"]["union_id"]

        self.start_step("发送邀请")
        params = {
            "notificationType": [
                "Invitation"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送邀请{rsp}")

        self.start_step("获取邮箱邀请链接")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱邀请链接{rsp}")
        http_info = rsp.split("（链接7天有效）：")[1]
        invitation_url = http_info.split("前往加入")[0].replace("\n", "")
        self.logger_info(f"解析到invitation_url: {invitation_url}")

        handshake_info = rsp.split("invitation?")[1]
        params = handshake_info.split("&")[0]
        handshake_id = params.split("=")[1]
        self.logger_info(f"解析到handshake_id: {handshake_id}")

        self.start_step("点击邮箱链接")
        rsp = self.super_user.go_invitation_url(redirect_url=invitation_url, check_code=200, allow_redirects=True)
        self.logger_info(f"点击邮箱链接响应: {rsp}")

        self.start_step("邮箱激活")
        params = {
            "email": cur_email
        }
        rsp = self.super_user.take_handshake_with_mail(handshake_id=handshake_id, **params)
        self.logger_info(f"邮箱激活响应: {rsp}")

        self.start_step("向邮箱发送验证码")
        rsp = self.super_user.send_verification_code_to_mail(email=cur_email)
        self.logger_info(f"向邮箱发送验证码结果{rsp}")
        verification_session_id = rsp["content"]["verificationSessionId"]
        state_token = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"state_token: {state_token}")

        self.start_step("获取邮箱验证码")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱验证码{rsp}")
        verification_code = rsp

        # TODO, 接口调用
        # 使用other_user（普通成员）调用接口，测试角色越权
        # 注意：部分接口可能允许普通用户邮箱登录，需根据实际权限要求调整
        # 邮箱登录-角色越权测试（使用普通成员账号携带 state_token 登录）
        self.start_step("邮箱登录-角色越权测试")
        rsp = self.other_user.login_by_email_with_code(
            cookie=state_token,
            verification_code=verification_code,
            session_id=verification_session_id,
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
- 邮箱验证码登录相关接口的越权测试
- 需要完整的用户创建、邮箱邀请激活、验证码发送、邮箱登录流程的测试场景
- 包含无权限越权、租户越权和角色越权的测试场景
- 可被其他需要邮箱验证码登录前置的接口测试调用

### 场景用例模板（LoginByMailOP01Test）说明

`LoginByMailOP01Test` 是邮箱验证码登录的完整场景用例，包含以下完整流程：

1. **初始化阶段**：获取超管账号、配置环境域名、创建测试部门
2. **创建测试用户**：使用随机用户名和随机邮箱（`get_random_email()`）创建用户
3. **发送邀请**：调用 `notify_user_v2(notificationType=["Invitation"])` 发送邮箱邀请
4. **获取邀请链接**：调用 `get_verify_email_code(email)` 获取邮件内容，解析 `invitation_url` 和 `handshake_id`
5. **点击邮箱链接**：调用 `go_invitation_url(redirect_url, allow_redirects=True)` 模拟点击邀请链接
6. **邮箱激活**：调用 `take_handshake_with_mail(handshake_id, email)` 完成邮箱激活
7. **发送验证码**：调用 `send_verification_code_to_mail(email)` 发送登录验证码，获取 `verification_session_id` 和 `state_token`（**TODO接口调用处**）
8. **获取验证码**：再次调用 `get_verify_email_code(email)` 获取验证码内容
9. **邮箱登录**：调用 `login_by_email_with_code(cookie=state_token, verification_code, session_id)`，预期返回 200

### 测试流程
1. **正常场景（OP01Test）**：
   - 获取超管账号并实例化
   - 创建部门和用户（用户需绑定邮箱）
   - 发送邀请（`notify_user_v2`）
   - 获取邮箱邀请链接，解析 `invitation_url` 和 `handshake_id`
   - 点击邮箱链接（`go_invitation_url`）
   - 邮箱激活（`take_handshake_with_mail`）
   - 向邮箱发送验证码（`send_verification_code_to_mail`），获取 `state_token`
   - 获取邮箱验证码（`get_verify_email_code`）
   - 在 `# TODO, 接口调用` 处：调用 `login_by_email_with_code(cookie=state_token, ...)` 完成邮箱登录
   - 清理测试数据

2. **无权限越权场景（OP02Test）**：
   - 完成邮箱激活和验证码获取流程
   - 在 `# TODO, 接口调用` 处：调用 `login_by_email_with_code(cookie="", ...)` 不携带 state_token
   - 验证应返回401错误

3. **租户越权场景（OP03Test）**：
   - 使用两个不同租户的账号（doc 和 sogou）
   - 租户A完成邮箱激活并获取验证码和 state_token
   - 在 `# TODO, 接口调用` 处：调用 `other_user.login_by_email_with_code(cookie=state_token, ...)` 使用其他租户账号登录
   - 验证应返回400错误

4. **角色越权场景（OP04Test）**：
   - 使用同一租户的不同角色账号（超管role=1 和 普通成员role=0）
   - 超管完成邮箱激活并获取验证码和 state_token
   - 在 `# TODO, 接口调用` 处：调用 `other_user.login_by_email_with_code(cookie=state_token, ...)` 使用普通成员账号登录
   - 根据业务规则验证（部分场景可能允许普通用户邮箱登录）

### 关键步骤
1. **创建用户**：使用 `get_random_email()` 生成随机邮箱，必须设置 `email` 字段
2. **发送邀请**：调用 `notify_user_v2(notificationType=["Invitation"])` 触发邮箱邀请
3. **解析邀请链接**：从 `get_verify_email_code` 返回内容中解析 `invitation_url` 和 `handshake_id`
4. **点击邮箱链接**：调用 `go_invitation_url(redirect_url, allow_redirects=True)` 模拟点击
5. **邮箱激活**：调用 `take_handshake_with_mail(handshake_id, email)` 完成激活（必须在发送验证码前完成）
6. **发送验证码**：调用 `send_verification_code_to_mail(email)` 获取 `verification_session_id` 和 `state_token`
7. **获取验证码**：再次调用 `get_verify_email_code(email)` 获取验证码
8. **邮箱登录**：在 `# TODO, 接口调用` 处添加 `login_by_email_with_code` 接口调用

### 认证方式
- CGI + OpenAPI + U-OpenAPI 认证
- 使用 `cur_auth_type = ["cgi", "openapi", "u-openapi"]`

### 关键接口
- `notify_user_v2`: 发送邮箱邀请通知
- `get_verify_email_code`: 获取邮箱邀请链接/验证码内容
- `go_invitation_url`: 点击邮箱邀请链接（模拟用户点击）
- `take_handshake_with_mail`: 邮箱激活（完成邮箱绑定）
- `send_verification_code_to_mail`: 向邮箱发送登录验证码（返回 `state_token`）
- `login_by_email_with_code`: 使用邮箱验证码登录（邮箱登录核心接口）

### 注意事项
1. 必须在 `# TODO, 接口调用` 注释处添加具体的接口测试逻辑
2. 创建用户时必须设置 `email` 字段（使用 `get_random_email()` 生成随机邮箱）
3. **邮箱激活必须在发送验证码之前完成**，否则验证码发送会失败
4. `login_by_email_with_code` 需要三个关键参数：`cookie=state_token`、`verification_code`、`session_id`
5. `state_token` 从 `send_verification_code_to_mail` 响应的 `headers["Set-Cookie"]` 中获取
6. 租户越权使用不同app（doc vs sogouinput）
7. 角色越权使用相同租户不同角色（role=1 vs role=0）
8. 确保在post_test中清理所有创建的测试数据（用户和部门）
9. 每个测试用例main块最后一行为空行
10. 环境配置（domain_name_suffix）根据 TEST_ENV 动态设置

### 与其他模板的区别
- **vs SSO登录模板**：邮箱登录使用验证码（`login_by_email_with_code`），SSO使用username和密码（`login_by_enterprise_pwd`）
- **vs LDAP登录模板**：邮箱登录使用邮箱验证码，LDAP使用IDP加密密码（`encrypt_password_for_idp`）
- **vs 邮箱重置密码模板**：邮箱登录专注于验证码登录流程，重置密码专注于密码管理（`url_reset_for_password`）

### 变量替换说明
- `{当前时间}`: 生成用例时的当前时间
- `{文件名}`: 生成的测试文件名（不含.py后缀）
- `{接口名称}`: 测试的接口名称（驼峰命名，如 `LoginByMail`）
- `{接口功能描述}`: 接口的功能描述文本（如 `邮箱验证码登录`）
