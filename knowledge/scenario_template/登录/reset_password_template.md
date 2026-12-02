# 邮箱重置密码场景越权用例模板

基于 `ResetPasswordForUserWithMail01Test` 场景用例，适用于邮箱重置密码相关接口的越权测试。

## 场景用例模板（ResetPasswordForUserWithMail01Test）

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


class ResetPasswordForUserWithMail01Test(ApiTestCaseBase):
    """
    邮箱重置密码-正常场景测试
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

        # 生成企业账号随机密码
        self.start_step(f"为用户{self.new_union_id}生成企业账号随机密码")
        rsp = self.super_user.generate_enterprise_password(union_id=self.new_union_id)
        self.logger_info(f"为用户{self.new_union_id}生成企业账号随机密码{rsp}")
        generated_password = rsp["content"]["pwd"]

        # 加密密码
        self.start_step("加密密码")
        credential = self.super_user.encrypt_password_with_sso(
            username=self.new_user_name, pwd=generated_password)
        self.logger_info(f"加密后的credential: {credential}")

        self.start_step("重置用户密码")
        params = {
            "credential": credential
        }
        rsp = self.super_user.reset_password_admin_v3(union_id=self.new_union_id, **params)
        self.log_info(f"重置密码结果{rsp}")

        # 企业密码登录
        self.start_step("使用企业密码登录")
        rsp = self.super_user.login_by_enterprise_pwd(
            account_id=self.account_id, credential=credential)
        self.logger_info(f"企业密码登录结果{rsp}")

        new_password = "!Tencent目标系统1"

        self.start_step("加密密码")
        credential = self.super_user.encrypt_password_with_sso(
            username=self.new_user_name, pwd=new_password)
        self.logger_info(f"加密后的credential: {credential}")

        self.start_step("重置用户密码")
        params = {
            "credential": credential
        }
        rsp = self.super_user.reset_password_admin_v3(
            union_id=self.new_union_id, **params)
        self.log_info(f"重置密码结果{rsp}")

        # 企业密码登录
        self.start_step("使用企业密码登录")
        rsp = self.super_user.login_by_enterprise_pwd(
            account_id=self.account_id, credential=credential)
        self.logger_info(f"企业密码登录结果{rsp}")

        self.start_step("查看用户信息")
        rsp = self.super_user.get_account_user_api(union_id=self.new_union_id)
        self.logger_info(f"查看用户信息{rsp}")
        status = rsp["content"]["data"]["user"]["status"]
        self.assert_equal("用户状态不为已启用", status == "Enabled")

        self.start_step("重置用户密码，向邮箱发送验证码")
        params = {
            "setInvalid": True
        }
        rsp = self.super_user.reset_password_admin_v3(union_id=self.new_union_id, **params)
        self.log_info(f"重置密码结果{rsp}")

        self.start_step("发送重置密码邀请")
        params = {
            "notificationType": [
                "PasswordResetUrl"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送重置密码邀请{rsp}")

        self.start_step("获取邮箱重置密码连接")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱重置密码连接{rsp}")
        reset_token_info = rsp.split("resetPwd")[-1]
        reset_token = reset_token_info.split("\n")[0].replace("/", "")
        self.logger_info(f"reset_token: {reset_token}")

        self.start_step("验证邮箱重置密码连接可用性")
        rsp = self.super_user.verify_password_reset_url(reset_token=reset_token)
        self.logger_info(f"验证邮箱重置密码连接可用性{rsp}")
        isValid = rsp["content"]["isValid"]
        self.assert_equal("邮箱重置密码连接应有效", isValid is True)

        new_password = "!Tencent目标系统2"

        self.start_step("加密密码")
        credential = self.super_user.encrypt_password_with_sso(
            username=self.new_user_name, pwd=new_password)
        self.logger_info(f"加密后的credential: {credential}")

        # TODO, 接口调用
        self.start_step("重置链接重置租户账号密码")
        params = {
            "reset_token": reset_token,
            "credential": credential
        }
        rsp = self.super_user.url_reset_for_password(
            union_id=self.new_union_id, **params)
        self.logger_info(f"重置链接重置租户账号密码{rsp}")

        # 企业密码登录
        self.start_step("使用企业密码登录")
        rsp = self.super_user.login_by_enterprise_pwd(
            account_id=self.account_id, credential=credential)
        self.logger_info(f"企业密码登录结果{rsp}")
        option_type = rsp["content"]["next"]["type"]
        self.assert_equal("登录后next.type应为LOGIN_SUCCESS", option_type == "LOGIN_SUCCESS")
        set_cookie = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"set_cookie: {set_cookie}")

        self.start_step("获取用户信息")
        rsp = self.super_user.get_self_v3(cookie=set_cookie)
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


if __name__ == "__main__":
    ResetPasswordForUserWithMail01Test().debug_run()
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


class {接口名称}01Test(ApiTestCaseBase):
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

        if TEST_ENV == "prerelease":
            self.domain_name_suffix = "pre-account.tencent.com"
        elif TEST_ENV == "pub":
            self.domain_name_suffix = "account.tencent.com"
        if TEST_ENV.find("ci-") != -1 or TEST_ENV.find("CI-") != -1:
            self.domain_name_suffix = f"{TEST_ENV}-account.tencent.com"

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

        self.start_step("重置并获取用户密码")
        credential = self.super_user.encrypt_password(self.admin_phone, self.super_acc[1])
        self.super_user.reset_password_admin_v3(union_id=self.new_union_id, credential=credential)

        self.start_step("发送激活邀请-PasswordResetUrl")
        params = {
            "notificationType": [
                "PasswordResetUrl"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送激活邀请{rsp}")

        self.start_step("获取邮箱验证码")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱验证码{rsp}")
        reset_token = rsp.split("resetPwd/")[1].replace("\n", "")
        self.log_info("reset_token:" + reset_token)

        self.start_step("重置链接检查")
        params = {
            "reset_token": reset_token,
        }
        rsp = self.super_user.password_reset_url_check(**params)
        self.logger_info(f"重置链接检查{rsp}")

        credential = self.super_user.encrypt_password_with_email(email=cur_email, pwd="!Tencent目标系统1")

        # TODO, 接口调用
        # 在此处添加具体的接口测试逻辑
        #
        # 示例1：邮箱重置密码接口
        # self.start_step("重置链接重置租户账号密码")
        # params = {
        #     "reset_token": reset_token,
        #     "credential": credential
        # }
        # rsp = self.super_user.url_reset_for_password(**params)
        # self.log_info(f"重置链接重置租户账号密码{rsp}")
        #
        # 示例2：调用LDAP登录（如果需要验证重置后的密码）
        # 参考 ldap_login_template.md 中的LDAP登录流程
        #
        # 示例3：调用SSO用户名和密码登录（如果需要验证重置后的密码）
        # 参考 sso_login_template.md 中的SSO登录流程：
        # self.start_step("加密密码-SSO方式")
        # credential = self.super_user.encrypt_password_with_sso(username=self.new_user_name, pwd="!Tencent目标系统1")
        # self.logger_info(f"加密后的credential: {credential}")
        #
        # self.start_step("重置用户密码")
        # params = {
        #         "credential": credential
        # }
        # rsp = self.super_user.reset_password_admin_v3(union_id=self.new_union_id, **params)
        # self.log_info(f"重置密码结果{rsp}")
        #
        # self.start_step("使用企业密码登录")
        # rsp = self.super_user.login_by_enterprise_pwd(account_id=self.account_id, credential=credential)
        # self.logger_info(f"企业密码登录结果{rsp}")
        pass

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


class {接口名称}02Test(ApiTestCaseBase):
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

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取其他租户账号并实例化")
        self.other_acc = self.get_account_new(group_name="sogou_op", role=1)
        self.other_user = ApiClientBase(acc=self.other_acc, app="sogouinput", auth_type=cur_auth_type)
        self.other_account_id = self.other_acc[2]
        self.other_user_id = self.other_acc[3]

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

        self.start_step("重置并获取用户密码")
        credential = self.super_user.encrypt_password(self.admin_phone, self.super_acc[1])
        self.super_user.reset_password_admin_v3(union_id=self.new_union_id, credential=credential)

        self.start_step("发送激活邀请-PasswordResetUrl")
        params = {
            "notificationType": [
                "PasswordResetUrl"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送激活邀请{rsp}")

        self.start_step("获取邮箱验证码")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱验证码{rsp}")
        reset_token = rsp.split("resetPwd/")[1].replace("\n", "")
        self.log_info("reset_token:" + reset_token)

        self.start_step("重置链接检查")
        params = {
            "reset_token": reset_token,
        }
        rsp = self.super_user.password_reset_url_check(**params)
        self.logger_info(f"重置链接检查{rsp}")

        credential = self.super_user.encrypt_password_with_email(email=cur_email, pwd="!Tencent目标系统1")

        # TODO, 接口调用
        # 使用other_user（其他租户）调用接口，测试租户越权
        # 示例1：重置密码接口
        # self.start_step("重置链接重置租户账号密码-租户越权测试")
        # params = {
        #     "reset_token": reset_token,
        #     "credential": credential
        # }
        # rsp = self.other_user.url_reset_for_password(**params)
        # self.log_info(f"重置链接重置租户账号密码{rsp}")
        # 断言验证应返回401或403等越权错误码

        # 示例2：调用随机生成密码接口（如果需要生成随机密码）
        # self.start_step(f"为用户{self.new_union_id}生成企业账号随机密码-租户越权测试")
        # rsp = self.other_user.generate_enterprise_password(union_id=self.new_union_id)
        # self.logger_info(f"为用户{self.new_union_id}生成企业账号随机密码{rsp}")
        # 断言验证应返回401或403等越权错误码
        pass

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


class {接口名称}03Test(ApiTestCaseBase):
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

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="tenant_b", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取其他角色账号并实例化")
        self.other_acc = self.get_account_new(group_name="tenant_b", role=0)
        self.other_user = ApiClientBase(acc=self.other_acc, app="doc", auth_type=cur_auth_type)
        self.other_account_id = self.other_acc[2]
        self.other_user_id = self.other_acc[3]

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

        self.start_step("重置并获取用户密码")
        credential = self.super_user.encrypt_password(self.admin_phone, self.super_acc[1])
        self.super_user.reset_password_admin_v3(union_id=self.new_union_id, credential=credential)

        self.start_step("发送激活邀请-PasswordResetUrl")
        params = {
            "notificationType": [
                "PasswordResetUrl"
            ]
        }
        rsp = self.super_user.notify_user_v2(union_id=self.new_union_id, **params)
        self.logger_info(f"发送激活邀请{rsp}")

        self.start_step("获取邮箱验证码")
        rsp = self.super_user.get_verify_email_code(email=cur_email)
        self.logger_info(f"获取邮箱验证码{rsp}")
        reset_token = rsp.split("resetPwd/")[1].replace("\n", "")
        self.log_info("reset_token:" + reset_token)

        self.start_step("重置链接检查")
        params = {
            "reset_token": reset_token,
        }
        rsp = self.super_user.password_reset_url_check(**params)
        self.logger_info(f"重置链接检查{rsp}")

        credential = self.super_user.encrypt_password_with_email(email=cur_email, pwd="!Tencent目标系统1")

        # TODO, 接口调用
        # 使用other_user（普通成员）调用接口，测试角色越权
        # 示例：
        # self.start_step("重置链接重置租户账号密码-角色越权测试")
        # params = {
        #     "reset_token": reset_token,
        #     "credential": credential
        # }
        # rsp = self.other_user.url_reset_for_password(**params)
        # self.log_info(f"重置链接重置租户账号密码{rsp}")
        # 断言验证应返回401或403等越权错误码
        pass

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
    {接口名称}01Test().debug_run()
    # {接口名称}02Test().debug_run()
    # {接口名称}03Test().debug_run()
    pass

```

## 模板说明

### 适用场景
- 邮箱重置密码相关接口的越权测试
- 需要完整的用户创建、密码重置、邮箱验证流程的测试场景
- 包含租户越权和角色越权的测试场景
- 可结合LDAP登录模板或SSO登录模板验证密码重置后的登录流程

### 场景用例模板（ResetPasswordForUserWithMail01Test）说明

`ResetPasswordForUserWithMail01Test` 是邮箱重置密码的完整场景用例，包含以下完整流程：

1. **初始化阶段**：获取超管账号、配置环境域名、创建测试部门
2. **创建用户**：使用随机邮箱创建测试用户
3. **生成随机密码**：调用 `generate_enterprise_password` 生成企业账号随机密码
4. **首次密码重置**：加密密码并调用 `reset_password_admin_v3` 重置密码
5. **企业密码登录验证**：调用 `login_by_enterprise_pwd` 验证密码可用
6. **二次密码重置**：重置为固定密码 `!Tencent目标系统1` 并再次验证登录
7. **查看用户状态**：确认用户状态为 `Enabled`
8. **邮箱重置密码流程**：
   - 调用 `reset_password_admin_v3(setInvalid=True)` 使密码失效
   - 调用 `notify_user_v2(notificationType=["PasswordResetUrl"])` 发送重置邮件
   - 调用 `get_verify_email_code` 获取邮箱重置链接
   - 解析 `reset_token`
   - 调用 `verify_password_reset_url` 验证链接有效性
   - 加密新密码并调用 `url_reset_for_password` 完成重置（**TODO接口调用处**）
9. **登录验证**：使用新密码登录并验证用户信息

### 测试流程
1. **正常场景（Test01）**：
   - 获取超管账号并实例化
   - 创建部门和用户
   - 重置用户密码
   - 发送激活邀请
   - 获取邮箱验证码
   - 重置链接检查
   - 在 `# TODO, 接口调用` 处添加具体的密码重置接口调用
   - 清理测试数据

2. **租户越权场景（Test02）**：
   - 使用两个不同租户的账号（doc 和 sogou_op）
   - 租户A创建用户并获取重置token
   - 租户B尝试使用租户A的token重置密码
   - 验证应返回401或403错误

3. **角色越权场景（Test03）**：
   - 使用同一租户的不同角色账号（超管role=1 和 普通成员role=0）
   - 超管创建用户并获取重置token
   - 普通成员尝试使用超管的token重置密码
   - 验证应返回401或403错误

### 关键步骤
1. **获取根部门**：使用 U-OpenAPI 认证获取根部门ID
2. **创建测试部门**：在根部门下创建测试部门
3. **创建测试用户**：使用随机邮箱创建用户
4. **重置密码流程**：
   - 重置用户密码（`reset_password_admin_v3`）
   - 发送激活邮件（`notify_user_v2`）
   - 获取邮箱验证码（`get_verify_email_code`）
   - 提取reset_token
   - 检查重置链接（`password_reset_url_check` 或 `verify_password_reset_url`）
   - 在 `# TODO, 接口调用` 处添加密码重置接口（如 `url_reset_for_password`）
5. **数据清理**：删除测试用户和部门

### 认证方式
- CGI + OpenAPI + U-OpenAPI 认证
- 使用 `cur_auth_type = ["cgi", "openapi", "u-openapi"]`

### 注意事项
1. 必须在 `# TODO, 接口调用` 注释处添加具体的接口测试逻辑
2. 邮箱验证码获取后需要解析出reset_token
3. 密码加密使用 `encrypt_password_with_email` 或 `encrypt_password_with_sso` 方法
4. 租户越权使用不同app（doc vs sogouinput）
5. 角色越权使用相同租户不同角色（role=1 vs role=0）
6. 确保在post_test中清理所有创建的测试数据
7. 每个测试用例main块最后一行为空行
8. **如需验证重置后密码**：
   - 可调用LDAP登录模板（`ldap_login_template.md`）中的登录流程
   - 可调用SSO登录模板（`sso_login_template.md`）中的登录流程

### 变量替换说明
- `{当前时间}`: 生成用例时的当前时间
- `{文件名}`: 生成的测试文件名（不含.py后缀）
- `{接口名称}`: 测试的接口名称（驼峰命名）
- `{接口功能描述}`: 接口的功能描述文本
