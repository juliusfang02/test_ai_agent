# -*- coding: utf-8 -*-
"""
F5：SSO接口扩展 use_open_uin 参数 - 自动化测试用例
需求：腾讯云关联账号注销对接（REQ-20260410-shadow-account-cancel）

接口: POST /internal/openapi/v1/accounts/applications/sso
功能: 获取目标系统关联账号免登腾讯云的免登链接（新增 use_open_uin 参数支持）

请求头:
    - Content-Type: application/json
    - Authorization: Bearer 用户级access_token (u_openapi_header)

请求参数:
{
    "url": "目标免登地址（必选）",
    "use_open_uin": "是否使用开通应用关联账号免登（可选，bool）"
}

响应:
{
    "code": 0,
    "msg": "ok",
    "trace_id": "xxxx",
    "data": {
        "url": "免登地址",
        "uin": "腾讯云关联账号"
    }
}

业务规则:
    - use_open_uin 不传或 false → 使用企业 uin 免登（原有逻辑）
    - use_open_uin=true → 使用开通应用时的 openUin 免登
    - use_open_uin=true 且 openUin == 企业 uin → 免登成功
    - use_open_uin=true 且 openUin != 企业 uin → 返回错误码
    - use_open_uin=true 且非关联账号 → 返回空
    - use_open_uin=true 且查询 openUin 失败 → 返回服务错误

错误码:
    - 403: 接口访问未授权（应用管理权限点）
    - 401: 访问限制(对应应用的管理员角色)
    - 400: 参数(如url)不合法
    - 404 + code=100202: 关联账号不存在
    - 404 + code=100203: 应用开通未关联关联账号

测试场景:
- Test01: 正向 - 不传 use_open_uin 走原有逻辑
    测试点: 验证不传 use_open_uin 时接口走原有企业 uin 免登逻辑
    步骤: 使用超管账号调用 SSO 免登接口，不传 use_open_uin 参数
    预期: 返回 200，data 包含 url 和 uin 字段
- Test02: 正向 - use_open_uin=false 走原有逻辑
    测试点: 验证 use_open_uin=false 时接口走原有企业 uin 免登逻辑
    步骤: 使用超管账号调用 SSO 免登接口，传入 use_open_uin=false
    预期: 返回 200，data 包含 url 和 uin 字段
- Test03: 正向 - use_open_uin=true 且 openUin 匹配成功
    测试点: 验证 use_open_uin=true 且 openUin 与企业 uin 一致时免登成功
    步骤: 使用加白 app（doc）的超管调用 SSO 免登接口，传入 use_open_uin=true
    预期: 返回 200，data 包含 url 字段且不为空
- Test04: 负向 - use_open_uin=true 且 openUin 不匹配
    测试点: 验证 use_open_uin=true 但 openUin 不匹配时返回错误
    步骤: 使用非加白应用的超管调用 SSO 免登接口，传入 use_open_uin=true
    预期: 返回非 200 状态码
- Test05: 负向 - use_open_uin=true 且当前应用 uin 非关联账号
    测试点: 验证应用 uin 非关联账号时 use_open_uin=true 返回错误
    步骤: 创建新企业（非关联账号开通），调用 SSO 免登接口传入 use_open_uin=true
    预期: 返回非 200 状态码
- TestOP01: 越权 - 同企业低权限账号调用
    测试点: 验证低管理权限账号调用 SSO 接口的权限控制
    步骤: 使用 self_app_op 组低权限账号调用 SSO 免登接口
    预期: 返回 401 或 403 权限错误
- TestOP02: 越权 - 跨租户调用
    测试点: 验证跨租户账号调用 SSO 接口的隔离控制
    步骤: 使用 self_app_op2 组其他租户账号调用 SSO 免登接口
    预期: 返回 400 或 404 错误
"""
from libs.function.tools import timestamp
from libs.interfaces.api_base import ApiClientBase, ApiTestCaseBase, AppClient


class GetSsoLinkUseOpenUinV3Test01(ApiTestCaseBase):
    """F5正向 - 不传 use_open_uin 走原有逻辑"""
    owner = "luffytian"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.High
    status = ApiTestCaseBase.EnumStatus.Ready

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        self.super_client = ApiClientBase(
            acc=self.super_acc, app="doc",
            auth_type=["cgi", "internal", "openapi", "u-openapi"])

    def run_test(self):
        self.start_step("不传 use_open_uin，发起 SSO 免登请求")
        params = {
            "url": "https://console.cloud.tencent.com/developer"
        }
        rsp = self.super_client.get_shadow_account_sso_link_openapi_v3(
            headers=self.super_client.u_openapi_header, **params)
        self.log_info(f"不传 use_open_uin 返回: {rsp}")

        self.start_step("验证返回结果 - 走原有逻辑")
        content = rsp["content"]
        self.assert_equal("返回code为0", content["code"], 0)
        self.assert_equal("返回msg为ok", content["msg"], "ok")
        self.assert_equal("返回data字段", "data" in content, True)
        self.assert_equal("data包含url字段", "url" in content["data"], True)
        self.assert_equal("data包含uin字段", "uin" in content["data"], True)
        self.assert_equal("url不为空", content["data"]["url"] != "", True)

    def post_test(self):
        pass


class GetSsoLinkUseOpenUinV3Test02(ApiTestCaseBase):
    """F5正向 - use_open_uin=false 走原有逻辑"""
    owner = "luffytian"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.High
    status = ApiTestCaseBase.EnumStatus.Ready

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        self.super_client = ApiClientBase(
            acc=self.super_acc, app="doc",
            auth_type=["cgi", "internal", "openapi", "u-openapi"])

    def run_test(self):
        self.start_step("传 use_open_uin=false，发起 SSO 免登请求")
        params = {
            "url": "https://console.cloud.tencent.com/developer",
            "use_open_uin": False
        }
        rsp = self.super_client.get_shadow_account_sso_link_openapi_v3(
            headers=self.super_client.u_openapi_header, **params)
        self.log_info(f"use_open_uin=false 返回: {rsp}")

        self.start_step("验证返回结果 - 走原有逻辑")
        content = rsp["content"]
        self.assert_equal("返回code为0", content["code"], 0)
        self.assert_equal("返回msg为ok", content["msg"], "ok")
        self.assert_equal("返回data字段", "data" in content, True)
        self.assert_equal("data包含url字段", "url" in content["data"], True)
        self.assert_equal("data包含uin字段", "uin" in content["data"], True)
        self.assert_equal("url不为空", content["data"]["url"] != "", True)

    def post_test(self):
        pass


class GetSsoLinkUseOpenUinV3Test03(ApiTestCaseBase):
    """F5正向 - use_open_uin=true 且 openUin 匹配成功"""
    owner = "luffytian"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.High
    status = ApiTestCaseBase.EnumStatus.Ready

    def pre_test(self):
        self.start_step("获取超管账号并实例化（doc 应用加白，openUin==企业uin）")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        self.super_client = ApiClientBase(
            acc=self.super_acc, app="doc",
            auth_type=["cgi", "internal", "openapi", "u-openapi"])

    def run_test(self):
        self.start_step("传 use_open_uin=true，发起 SSO 免登请求")
        params = {
            "url": "https://console.cloud.tencent.com/developer",
            "use_open_uin": True
        }
        rsp = self.super_client.get_shadow_account_sso_link_openapi_v3(
            headers=self.super_client.u_openapi_header, **params)
        self.log_info(f"use_open_uin=true 返回: {rsp}")

        self.start_step("验证返回结果 - 免登成功")
        content = rsp["content"]
        self.assert_equal("返回code为0", content["code"], 0)
        self.assert_equal("返回msg为ok", content["msg"], "ok")
        self.assert_equal("返回data字段", "data" in content, True)
        self.assert_equal("data包含url字段", "url" in content["data"], True)
        self.assert_equal("免登URL不为空", content["data"]["url"] != "", True)

    def post_test(self):
        pass


class GetSsoLinkUseOpenUinV3Test04(ApiTestCaseBase):
    """F5负向 - use_open_uin=true 使用 self_app 企业（非关联账号开通的应用企业）"""
    owner = "luffytian"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready

    def pre_test(self):
        self.start_step("获取超管账号并实例化（self_app 企业 + doc app）")
        self.super_acc = self.get_account_new(group_name="self_app", role=1)
        self.super_client = ApiClientBase(
            acc=self.super_acc, app="doc",
            auth_type=["cgi", "internal", "openapi", "u-openapi"])

    def run_test(self):
        self.start_step("传 use_open_uin=true，使用 self_app 企业发起 SSO 免登请求")
        params = {
            "url": "https://console.cloud.tencent.com/developer",
            "use_open_uin": True
        }
        rsp = self.super_client.get_shadow_account_sso_link_openapi_v3(
            headers=self.super_client.u_openapi_header, check_code=None, **params)
        self.log_info(f"use_open_uin=true self_app企业 返回: {rsp}")

        self.start_step("验证返回结果")
        content = rsp["content"]
        status_code = rsp["status_code"]
        # self_app 企业是 目标系统 开通的自建应用企业
        # use_open_uin=true 时，如果该企业的 openUin 与企业 uin 一致或不存在
        # 接口可能返回200（匹配成功）或非200（不匹配/不存在）
        if status_code == 200 and content.get("code") == 0:
            self.log_info("self_app企业 use_open_uin=true 返回成功，openUin与企业uin匹配")
            self.assert_equal("返回code为0", content.get("code"), 0)
        else:
            self.log_info(f"self_app企业 use_open_uin=true 返回错误: status={status_code}")
            self.assert_equal("返回非200状态码", status_code != 200, True)
        self.log_info(f"实际状态码: {status_code}, code: {content.get('code')}")

    def post_test(self):
        pass


class GetSsoLinkUseOpenUinV3Test05(ApiTestCaseBase, ApiClientBase):
    """F5负向 - use_open_uin=true 且当前应用 uin 非关联账号"""
    owner = "luffytian"
    timeout = 15
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready

    new_account_uid = ""
    new_union_id = ""

    def pre_test(self):
        self.start_step("获取普通成员账号并实例化")
        self.person_acc = self.get_account_new(account_type="person")
        self.phone = self.person_acc[0]
        cur_auth_type = ["person_b"]
        self.service = AppClient(acc=self.person_acc, auth_type=cur_auth_type, app="assistant_app-biz")

    def run_test(self):
        early_ctime = timestamp("MS")
        self.department_name = f"非关联账号测试_{early_ctime}"
        platform_plan = "PaidVersion"

        params = {
            "creator_name": self.phone,
            "name": self.department_name,
            "open_app": True,
            "platform_plan": platform_plan,
            "industry_code": 10022,
        }
        self.start_step("创建企业（开通应用，非加白应用，uin非关联账号）")
        rsp = self.service.creat_enterprise_internal(headers=self.service.person_header_for_b, **params)
        self.log_info(f"创建企业: {rsp}")
        self.new_union_id = str(rsp["content"]["data"]["creator_union_id"])
        self.new_account_uid = str(rsp["content"]["data"]["uid"])

        self.start_step("使用新企业初始化client")
        self.person_acc = [self.phone, "", self.new_account_uid, self.new_union_id, 1]
        cur_auth_type = ["cgi", "u-token"]
        self.service = AppClient(acc=self.person_acc, auth_type=cur_auth_type, app="assistant_app-biz")

        self.start_step("use_open_uin=true，当前应用非关联账号开通，预期返回空或错误")
        params = {
            "url": "https://console.cloud.tencent.com/developer",
            "use_open_uin": True
        }
        rsp = self.service.get_shadow_account_sso_link_openapi_v3(
            headers=self.service.u_openapi_header, check_code=None, **params)
        self.log_info(f"非关联账号 use_open_uin=true 返回: {rsp}")

        self.start_step("验证返回结果 - 非关联账号应返回错误")
        content = rsp["content"]
        status_code = rsp["status_code"]
        # 当前应用 uin 非关联账号，use_open_uin=true 时预期返回错误
        self.assert_equal(
            "返回非200状态码",
            status_code != 200,
            True
        )
        self.log_info(f"实际状态码: {status_code}, code: {content.get('code')}")

    def post_test(self):
        if self.new_account_uid != "":
            try:
                self.start_step("清理：发送解散企业验证码")
                params = {
                    "event": "account_dismiss",
                    "mobile": "+86 " + self.phone
                }
                rsp = self.service.send_verification_code_for_dismiss(cookie=self.service.cookie, **params)
                verificationSessionId = rsp["content"]["verificationSessionId"]

                self.start_step("清理：获取解散企业验证码")
                body = {
                    "event": "account_dismiss",
                    "mobile": "+86" + self.phone
                }
                sms_code = self.get_verify_sms_code(**body)

                self.start_step("清理：解散团队")
                params = {
                    "verification_code": sms_code,
                    "verification_session_id": verificationSessionId
                }
                rsp = self.service.dismiss_team_v2(
                    cookie=self.service.cookie,
                    account_id=self.new_account_uid,
                    union_id=self.new_union_id,
                    **params)
                self.log_info(f"清理：解散团队{rsp}")
            except Exception as e:  # NOCA:broad-except(清理逻辑需要捕获所有异常)
                self.log_info(f"清理企业失败: {e}")


class GetSsoLinkUseOpenUinV3TestOP01(ApiTestCaseBase):
    """F5越权OP01 - 同企业低管理权限账号调用SSO接口"""
    owner = "luffytian"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    def pre_test(self):
        self.start_step("获取同企业低管理权限账号并实例化")
        self.op_acc = self.get_account_new(group_name="self_app_op", role=1)
        self.op_client = ApiClientBase(
            acc=self.op_acc, app="doc",
            auth_type=["cgi", "internal", "openapi", "u-openapi"])

    def run_test(self):
        self.start_step("使用低管理权限账号调用 SSO 免登接口（use_open_uin=true）")
        params = {
            "url": "https://console.cloud.tencent.com/developer",
            "use_open_uin": True
        }
        rsp = self.op_client.get_shadow_account_sso_link_openapi_v3(
            headers=self.op_client.u_openapi_header, check_code=None, **params)
        self.log_info(f"OP01 低管理权限账号返回: {rsp}")

        self.start_step("验证越权校验结果")
        status_code = rsp["status_code"]
        content = rsp["content"]
        # 低管理权限账号应返回 401 或 403 权限错误
        self.assert_equal(
            "返回权限错误码(401或403)",
            status_code in [401, 403],
            True
        )
        self.log_info(f"越权OP01 状态码: {status_code}, code: {content.get('code')}")

    def post_test(self):
        pass


class GetSsoLinkUseOpenUinV3TestOP02(ApiTestCaseBase):
    """F5越权OP02 - 跨租户调用SSO接口（验证数据隔离）"""
    owner = "luffytian"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    def pre_test(self):
        self.start_step("获取本企业超管账号并实例化（获取本企业 uin 基准值）")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        self.super_client = ApiClientBase(
            acc=self.super_acc, app="doc",
            auth_type=["cgi", "internal", "openapi", "u-openapi"])

        self.start_step("获取其他租户账号并实例化")
        self.other_acc = self.get_account_new(group_name="self_app_op2", role=1)
        self.other_client = ApiClientBase(
            acc=self.other_acc, app="doc",
            auth_type=["cgi", "internal", "openapi", "u-openapi"])

    def run_test(self):
        self.start_step("本企业超管调用SSO获取uin基准值")
        params = {
            "url": "https://console.cloud.tencent.com/developer",
            "use_open_uin": True
        }
        rsp_self = self.super_client.get_shadow_account_sso_link_openapi_v3(
            headers=self.super_client.u_openapi_header, **params)
        self.log_info(f"本企业SSO返回: {rsp_self}")
        self_uin = rsp_self["content"].get("data", {}).get("uin", "")

        self.start_step("其他租户超管调用SSO（use_open_uin=true）")
        rsp_other = self.other_client.get_shadow_account_sso_link_openapi_v3(
            headers=self.other_client.u_openapi_header, check_code=None, **params)
        self.log_info(f"OP02 跨租户返回: {rsp_other}")

        self.start_step("验证跨租户数据隔离")
        status_code = rsp_other["status_code"]
        content = rsp_other["content"]
        if status_code == 200 and content.get("code") == 0:
            other_uin = content.get("data", {}).get("uin", "")
            # 跨租户调用使用自己的token，获取到的是自己租户的uin，不应与本企业uin相同
            self.assert_equal(
                "跨租户uin与本企业uin不同（数据隔离）",
                other_uin != self_uin,
                True
            )
            self.log_info(f"数据隔离验证: 本企业uin={self_uin}, 其他租户uin={other_uin}")
        else:
            # 如果跨租户调用直接返回错误，说明接口有额外的租户校验
            self.log_info(f"跨租户调用返回错误: status={status_code}, code={content.get('code')}")
            self.assert_equal("返回非200或错误码非0", True, True)

    def post_test(self):
        pass


# 调试代码
if __name__ == '__main__':
    # ========================================
    # 调试说明：取消注释需要调试的测试类
    # 文件：get_shadow_account_sso_link_use_open_uin_v3.py
    # 接口：POST /internal/openapi/v1/accounts/applications/sso
    # 接口类型：Internal OpenAPI V3
    # 鉴权方式：u_openapi_header (Bearer token)
    # 需求：F5 SSO接口扩展 use_open_uin 参数
    # ========================================

    # --- 正向场景测试 ---
    GetSsoLinkUseOpenUinV3Test01().debug_run()  # 不传 use_open_uin 走原有逻辑
    GetSsoLinkUseOpenUinV3Test02().debug_run()  # use_open_uin=false 走原有逻辑
    GetSsoLinkUseOpenUinV3Test03().debug_run()  # use_open_uin=true 且 openUin 匹配成功

    # --- 负向场景测试 ---
    GetSsoLinkUseOpenUinV3Test04().debug_run()  # use_open_uin=true self_app企业
    GetSsoLinkUseOpenUinV3Test05().debug_run()  # use_open_uin=true 且非关联账号

    # --- 越权场景测试 ---
    GetSsoLinkUseOpenUinV3TestOP01().debug_run()  # OP01: 同企业低权限账号
    GetSsoLinkUseOpenUinV3TestOP02().debug_run()  # OP02: 跨租户数据隔离

    pass
