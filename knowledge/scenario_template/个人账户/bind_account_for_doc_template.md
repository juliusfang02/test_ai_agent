# 文档绑定账号场景越权用例模板

基于 `BindAccountForDoc01Test` 场景用例，适用于文档C端绑定手机号相关接口的越权测试。

## 场景用例模板（BindAccountForDoc01Test）

```python
# -*- coding: utf-8 -*-
# @Time    : {当前时间}
# @Author  : gillguo
# @File    : {文件名}.py
from function.api_base import TeseCaseBase
from libs.function.tools import generate_unionid, rand_phone_num_for_doc
from libs.interfaces.api_base import ApiTestCaseBase, DocClient


class BindAccountForDoc01Test(TeseCaseBase, ApiTestCaseBase):
    """
    绑定场景, 创建新虚拟用户, C端是个人账号
    1.绑定手机号
    4.发送验证码
    5.获取验证码
    6.选择账号: 申请
    7.校验短信验证码
    8.获取企业列表
    9.获取u-token
    10.校验token
    11.解绑
    12.解绑，发送验证码
    13.获取验证码
    14.验证
    15.获取企业列表
    """

    owner = "gillguo"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, service = [None] * 2
    account_id = ""
    union_id = ""
    phone = ""
    new_union_id = ""
    person_id = ""
    doc_app = "doc-c"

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
        self.log_info(f"选择账号: 申请{rsp}")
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
        client_id = rsp["content"]["client_id"]

        is_client_id_of_c = self.service.is_client_id_of_c(client_id=client_id)

        self.start_step("获取C端用户授权u-token")
        rsp = self.service.get_v1_person_token_for_doc(self.doc_app, code=code,
                                                       redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri")
        result = rsp["content"]
        access_token = result["access_token"]
        self.person_id = str(result["person_id"])

        # TODO, 接口调用
        # 校验token
        self.start_step("校验token")
        rsp = self.service.introspect_token_for_doc(token=access_token)
        self.log_info(f"校验token{rsp}")
        active = rsp["content"]["active"]
        if is_client_id_of_c is True:
            self.assert_equal("校验token, 预期active=True", active is True)
        else:
            self.assert_equal("校验token, 预期active=False", active is False)
        if "client_code" in rsp["content"]:
            client_code = rsp["content"]["client_code"]
            self.assert_equal(f"校验token, 预期client_code={self.doc_app}", client_code == self.doc_app)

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


if __name__ == "__main__":
    BindAccountForDoc01Test().debug_run()
    pass

```

## 越权用例模板结构

```python
# -*- coding: utf-8 -*-
# @Time    : {当前时间}
# @Author  : gillguo
# @File    : {文件名}.py
from function.api_base import TeseCaseBase
from libs.function.tools import generate_unionid, rand_phone_num_for_doc
from libs.interfaces.api_base import ApiTestCaseBase, DocClient


class {接口名称}OP01Test(TeseCaseBase, ApiTestCaseBase):
    """
    {接口功能描述}-正常场景测试
    """

    owner = "gillguo"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, service = [None] * 2
    account_id = ""
    union_id = ""
    phone = ""
    new_union_id = ""
    person_id = ""
    doc_app = "doc-c"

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
        self.log_info(f"选择账号: 申请{rsp}")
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
        client_id = rsp["content"]["client_id"]

        is_client_id_of_c = self.service.is_client_id_of_c(client_id=client_id)

        self.start_step("获取C端用户授权u-token")
        rsp = self.service.get_v1_person_token_for_doc(self.doc_app, code=code,
                                                       redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri")
        result = rsp["content"]
        access_token = result["access_token"]
        self.person_id = str(result["person_id"])

        # TODO, 接口调用
        # 校验token
        self.start_step("校验token")
        rsp = self.service.introspect_token_for_doc(token=access_token)
        self.log_info(f"校验token{rsp}")
        active = rsp["content"]["active"]
        if is_client_id_of_c is True:
            self.assert_equal("校验token, 预期active=True", active is True)
        else:
            self.assert_equal("校验token, 预期active=False", active is False)
        if "client_code" in rsp["content"]:
            client_code = rsp["content"]["client_code"]
            self.assert_equal(f"校验token, 预期client_code={self.doc_app}", client_code == self.doc_app)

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


class {接口名称}OP02Test(TeseCaseBase, ApiTestCaseBase):
    """
    {接口功能描述}-无权限越权
    """

    owner = "gillguo"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, service = [None] * 2
    account_id = ""
    union_id = ""
    phone = ""
    new_union_id = ""
    person_id = ""
    doc_app = "doc-c"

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
        self.log_info(f"选择账号: 申请{rsp}")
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

        self.start_step("获取C端用户授权u-token")
        rsp = self.service.get_v1_person_token_for_doc(self.doc_app, code=code,
                                                       redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri")
        result = rsp["content"]
        access_token = result["access_token"]
        self.person_id = str(result["person_id"])

        # TODO, 接口调用
        # 使用空 state_token 或无效凭证调用接口，测试无权限越权
        # 文档绑定账号-无权限越权测试（不携带有效 state_token）
        self.start_step("文档绑定账号-无权限越权测试")
        params = {
            "social_type": "mobile",
            "social_value": f"+86 {self.phone}",
            "source_ext_id": f"test_wechat_unionid_{self.new_union_id}",
        }
        rsp = self.service.bind_phone_for_doc(**params, check_code=401)
        self.log_info(f"无权限越权测试结果{rsp}")
        self.assert_equal("无权限越权应返回401", rsp["status_code"] == 401)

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


class {接口名称}OP03Test(TeseCaseBase, ApiTestCaseBase):
    """
    {接口功能描述}-跨用户越权（使用他人 person_id 操作）
    """

    owner = "gillguo"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, service = [None] * 2
    other_service = None
    account_id = ""
    union_id = ""
    phone = ""
    other_phone = ""
    new_union_id = ""
    other_union_id = ""
    person_id = ""
    other_person_id = ""
    doc_app = "doc-c"

    def pre_test(self):
        self.phone = rand_phone_num_for_doc()
        self.new_union_id = generate_unionid()
        self.other_phone = rand_phone_num_for_doc()
        self.other_union_id = generate_unionid()
        self.start_step("实例化--场景测试--模拟首次授权")
        self.logger_info(f"场景-{self.casedataname}: {self.casedata}")
        self.service = DocClient(auth_type=[])
        self.other_service = DocClient(auth_type=[])

    def run_test(self):
        # 绑定用户A
        self.start_step("用户A绑定手机号")
        params = {
            "social_type": "mobile",
            "social_value": f"+86 {self.phone}",
            "source_ext_id": f"test_wechat_unionid_{self.new_union_id}",
        }
        rsp = self.service.bind_phone_for_doc(**params)
        self.log_info(f"用户A选择账号: 申请{rsp}")
        state_token = rsp["content"]["state_token"]

        self.start_step("用户A绑定，发送验证码")
        rsp = self.service.send_sms_code_for_doc(state_token=state_token, phone=self.phone)
        self.log_info(f"发送验证码{rsp}")

        self.start_step("用户A绑定，获取验证码")
        body = {
            "event": "bind",
            "mobile": "+86" + self.phone
        }
        sms_code = self.get_verify_sms_code(**body)

        self.start_step("用户A绑定，校验短信验证码")
        rsp = self.service.verify_sms_code_for_doc(state_token=state_token, code=sms_code, check_code=[400, 200])
        self.log_info(f"校验短信验证码{rsp}")

        self.start_step("用户A登录，发送验证码")
        rsp = self.service.send_sms_code_for_doc_login(phone=self.phone)
        self.log_info(f"发送验证码{rsp}")
        state_token = rsp["content"]["state_token"]

        self.start_step("用户A登录，获取验证码")
        body = {
            "event": "login",
            "mobile": "+86" + self.phone
        }
        sms_code = self.get_verify_sms_code(**body)

        self.start_step("用户A登录，校验短信验证码")
        rsp = self.service.verify_sms_code_for_doc(state_token=state_token, code=sms_code)
        self.log_info(f"校验短信验证码{rsp}")
        state_token = rsp["content"]["state_token"]

        self.start_step("用户A获取企业列表")
        rsp = self.service.get_accounts_for_doc(state_token=state_token)
        self.log_info(f"获取企业列表{rsp}")
        code = rsp["content"]["code"]

        self.start_step("用户A获取C端用户授权u-token")
        rsp = self.service.get_v1_person_token_for_doc(self.doc_app, code=code,
                                                       redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri")
        result = rsp["content"]
        self.person_id = str(result["person_id"])

        # 绑定用户B
        self.start_step("用户B绑定手机号")
        params = {
            "social_type": "mobile",
            "social_value": f"+86 {self.other_phone}",
            "source_ext_id": f"test_wechat_unionid_{self.other_union_id}",
        }
        rsp = self.other_service.bind_phone_for_doc(**params)
        self.log_info(f"用户B选择账号: 申请{rsp}")
        other_state_token = rsp["content"]["state_token"]

        self.start_step("用户B绑定，发送验证码")
        rsp = self.other_service.send_sms_code_for_doc(state_token=other_state_token, phone=self.other_phone)
        self.log_info(f"发送验证码{rsp}")

        self.start_step("用户B绑定，获取验证码")
        body = {
            "event": "bind",
            "mobile": "+86" + self.other_phone
        }
        sms_code = self.get_verify_sms_code(**body)

        self.start_step("用户B绑定，校验短信验证码")
        rsp = self.other_service.verify_sms_code_for_doc(
            state_token=other_state_token, code=sms_code, check_code=[400, 200])
        self.log_info(f"校验短信验证码{rsp}")

        self.start_step("用户B登录，发送验证码")
        rsp = self.other_service.send_sms_code_for_doc_login(phone=self.other_phone)
        self.log_info(f"发送验证码{rsp}")
        other_state_token = rsp["content"]["state_token"]

        self.start_step("用户B登录，获取验证码")
        body = {
            "event": "login",
            "mobile": "+86" + self.other_phone
        }
        sms_code = self.get_verify_sms_code(**body)

        self.start_step("用户B登录，校验短信验证码")
        rsp = self.other_service.verify_sms_code_for_doc(state_token=other_state_token, code=sms_code)
        self.log_info(f"校验短信验证码{rsp}")
        other_state_token = rsp["content"]["state_token"]

        self.start_step("用户B获取企业列表")
        rsp = self.other_service.get_accounts_for_doc(state_token=other_state_token)
        self.log_info(f"获取企业列表{rsp}")
        other_code = rsp["content"]["code"]

        self.start_step("用户B获取C端用户授权u-token")
        rsp = self.other_service.get_v1_person_token_for_doc(
            self.doc_app, code=other_code,
            redirect_uri="https://127.0.0.1/oauth2/assistant_apptest/redirect_uri")
        other_result = rsp["content"]
        self.other_person_id = str(other_result["person_id"])

        # TODO, 接口调用
        # 使用用户B的凭证操作用户A的 person_id，测试跨用户越权
        # 文档绑定账号-跨用户越权测试（用户B尝试解绑用户A的手机号）
        self.start_step("文档绑定账号-跨用户越权测试")
        params = {
            "social_type": "mobile",
            "social_value": f"+86 {self.phone}",
            "person_id": self.person_id,
            "source_ext_id": f"test_wechat_unionid_{self.new_union_id}",
        }
        rsp = self.other_service.unbind_phone_for_doc(**params, check_code=400)
        self.log_info(f"跨用户越权测试结果{rsp}")
        self.assert_equal("跨用户越权应返回400", rsp["status_code"] == 400)

    def post_test(self):
        if self.person_id != "":
            self.start_step("清理用户A数据")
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
            self.start_step("删除用户A个人账户")
            self.service.delete_test_person_of_doc(self.person_id, check_code=[200, 400])

        if self.other_person_id != "":
            self.start_step("清理用户B数据")
            params = {
                "social_type": "mobile",
                "social_value": f"+86 {self.other_phone}",
                "person_id": self.other_person_id,
                "source_ext_id": f"test_wechat_unionid_{self.other_union_id}",
            }
            rsp = self.other_service.unbind_phone_for_doc(**params, check_code=200)
            self.log_info(f"解绑手机号{rsp}")
            other_state_token = rsp["content"]["state_token"]

            self.start_step("解绑，发送验证码")
            rsp = self.other_service.send_sms_code_for_doc(state_token=other_state_token, phone=self.other_phone)
            self.log_info(f"发送验证码{rsp}")

            self.start_step("解绑，获取验证码")
            body = {
                "event": "unbind",
                "mobile": "+86" + self.other_phone
            }
            sms_code = self.get_verify_sms_code(**body)

            self.start_step("解绑，校验短信验证码")
            rsp = self.other_service.verify_sms_code_for_doc(state_token=other_state_token, code=sms_code)
            self.log_info(f"校验短信验证码{rsp}")
            other_state_token = rsp["content"]["state_token"]

            self.start_step("获取企业列表")
            rsp = self.other_service.get_accounts_for_doc(state_token=other_state_token, check_code=409)
            self.log_info(f"获取企业列表{rsp}")
            self.start_step("删除用户B个人账户")
            self.other_service.delete_test_person_of_doc(self.other_person_id, check_code=[200, 400])


if __name__ == "__main__":
    {接口名称}OP01Test().debug_run()
    # {接口名称}OP02Test().debug_run()
    # {接口名称}OP03Test().debug_run()
    pass

```

## 模板说明

### 适用场景
- 文档C端绑定手机号相关接口的越权测试
- 需要完整的手机号绑定、验证码校验、登录、获取token流程的测试场景
- 包含无权限越权、跨用户越权的测试场景
- 可被其他需要文档C端绑定手机号前置的接口测试调用

### 场景用例模板（BindAccountForDoc01Test）说明

`BindAccountForDoc01Test` 是文档C端绑定手机号的完整场景用例，包含以下完整流程：

1. **初始化阶段**：生成随机手机号（`rand_phone_num_for_doc()`）和虚拟 union_id（`generate_unionid()`），实例化 `DocClient`
2. **绑定手机号**：调用 `bind_phone_for_doc(social_type, social_value, source_ext_id)` 发起绑定，获取 `state_token`
3. **绑定验证码流程**：调用 `send_sms_code_for_doc(state_token, phone)` 发送验证码，`get_verify_sms_code(event="bind", mobile)` 获取验证码，`verify_sms_code_for_doc(state_token, code)` 校验验证码
4. **登录验证码流程**：调用 `send_sms_code_for_doc_login(phone)` 发送登录验证码，`get_verify_sms_code(event="login", mobile)` 获取验证码，`verify_sms_code_for_doc(state_token, code)` 校验验证码，获取新 `state_token`
5. **获取企业列表**：调用 `get_accounts_for_doc(state_token)` 获取 `code` 和 `client_id`
6. **获取C端授权token**：调用 `get_v1_person_token_for_doc(doc_app, code, redirect_uri)` 获取 `access_token` 和 `person_id`
7. **校验token**：调用 `introspect_token_for_doc(token)` 校验 token 有效性（**TODO接口调用处**）
8. **清理数据**：调用 `unbind_phone_for_doc` 解绑手机号，完成解绑验证码流程，最终调用 `delete_test_person_of_doc` 删除个人账户

### 测试流程
1. **正常场景（OP01Test）**：
   - 生成随机手机号和虚拟 union_id，实例化 `DocClient`
   - 绑定手机号（`bind_phone_for_doc`），获取 `state_token`
   - 发送绑定验证码（`send_sms_code_for_doc`），获取并校验验证码（`verify_sms_code_for_doc`）
   - 发送登录验证码（`send_sms_code_for_doc_login`），获取并校验验证码，获取新 `state_token`
   - 获取企业列表（`get_accounts_for_doc`），获取 `code` 和 `client_id`
   - 获取C端授权token（`get_v1_person_token_for_doc`），获取 `access_token` 和 `person_id`
   - 在 `# TODO, 接口调用` 处：调用 `introspect_token_for_doc(token)` 校验 token
   - 清理测试数据（解绑手机号、删除个人账户）

2. **无权限越权场景（OP02Test）**：
   - 完成绑定和登录流程，获取有效 `access_token` 和 `person_id`
   - 在 `# TODO, 接口调用` 处：不携带有效 `state_token` 调用目标接口
   - 验证应返回 401 错误

3. **跨用户越权场景（OP03Test）**：
   - 创建两个独立的 `DocClient` 实例（用户A和用户B）
   - 用户A和用户B分别完成绑定和登录流程，各自获取 `person_id`
   - 在 `# TODO, 接口调用` 处：用户B使用自己的凭证操作用户A的 `person_id`
   - 验证应返回 400 错误

### 关键步骤
1. **生成测试数据**：使用 `rand_phone_num_for_doc()` 生成随机手机号，`generate_unionid()` 生成虚拟 union_id
2. **绑定手机号**：调用 `bind_phone_for_doc(social_type="mobile", social_value="+86 {phone}", source_ext_id)` 发起绑定
3. **绑定验证码**：`event="bind"` 获取绑定验证码，`verify_sms_code_for_doc` 校验（`check_code=[400, 200]` 兼容已绑定场景）
4. **登录验证码**：`event="login"` 获取登录验证码，`verify_sms_code_for_doc` 校验，获取新 `state_token`
5. **获取企业列表**：`get_accounts_for_doc(state_token)` 获取 `code` 和 `client_id`
6. **获取C端token**：`get_v1_person_token_for_doc(doc_app, code, redirect_uri)` 获取 `access_token` 和 `person_id`
7. **清理数据**：`unbind_phone_for_doc` → 解绑验证码流程 → `get_accounts_for_doc(check_code=409)` → `delete_test_person_of_doc`

### 认证方式
- 无认证模式（`DocClient(auth_type=[])`）
- 适用于C端文档应用的手机号绑定场景

### 关键接口
- `bind_phone_for_doc`: 绑定手机号（发起绑定，返回 `state_token`）
- `send_sms_code_for_doc`: 发送绑定/解绑验证码（需要 `state_token`）
- `send_sms_code_for_doc_login`: 发送登录验证码（不需要 `state_token`）
- `verify_sms_code_for_doc`: 校验短信验证码（返回新 `state_token`）
- `get_accounts_for_doc`: 获取企业列表（返回 `code` 和 `client_id`）
- `get_v1_person_token_for_doc`: 获取C端用户授权token（返回 `access_token` 和 `person_id`）
- `introspect_token_for_doc`: 校验token有效性（返回 `active` 和 `client_code`）
- `unbind_phone_for_doc`: 解绑手机号（返回 `state_token`，用于清理数据）
- `delete_test_person_of_doc`: 删除测试个人账户（清理数据）
- `is_client_id_of_c`: 判断是否为C端 client_id（影响 token 校验预期）

### 注意事项
1. 必须在 `# TODO, 接口调用` 注释处添加具体的接口测试逻辑
2. 绑定验证码校验使用 `check_code=[400, 200]`，兼容手机号已绑定（400）和未绑定（200）两种场景
3. **绑定验证码和登录验证码的 `event` 参数不同**：绑定用 `event="bind"`，登录用 `event="login"`，解绑用 `event="unbind"`
4. `get_v1_person_token_for_doc` 的 `redirect_uri` 固定为 `"https://127.0.0.1/oauth2/assistant_apptest/redirect_uri"`
5. `person_id` 从 `get_v1_person_token_for_doc` 响应的 `content["person_id"]` 中获取，需转为字符串
6. 清理数据时，`get_accounts_for_doc` 预期返回 409（手机号已解绑后无法获取企业列表）
7. 跨用户越权场景需要创建两个独立的 `DocClient` 实例，分别完成各自的绑定和登录流程
8. 确保在 `post_test` 中清理所有创建的测试数据（解绑手机号、删除个人账户）
9. 每个测试用例 main 块最后一行为空行
10. `doc_app` 固定为 `"doc-c"`，对应C端文档应用

### 与其他模板的区别
- **vs 手机号接受邀请模板**：文档绑定账号使用 `DocClient`（无认证），手机号接受邀请使用 `ApiClientBase`（含认证）；文档绑定账号面向C端个人用户，手机号接受邀请面向企业用户
- **vs 企业信息模板**：文档绑定账号不需要创建部门和企业用户，直接使用随机手机号和虚拟 union_id
- **vs 用户模板**：文档绑定账号的清理流程更复杂，需要完整的解绑验证码流程才能删除个人账户

### 变量替换说明
- `{当前时间}`: 生成用例时的当前时间
- `{文件名}`: 生成的测试文件名（不含 .py 后缀）
- `{接口名称}`: 测试的接口名称（驼峰命名，如 `BindAccountForDoc`）
- `{接口功能描述}`: 接口的功能描述文本（如 `文档绑定账号`）
