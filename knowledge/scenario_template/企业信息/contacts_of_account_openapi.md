# 企业联系人 OpenAPI 用例模板

> 本模板基于 `contacts_of_account_rules.md` 规则文档，提供企业联系人 CRUD 操作的标准测试用例模板。

---

## 一、创建企业联系人用例模板

### 1.1 正常场景 - 创建企业联系人

```python
# -*- coding: utf-8 -*-
from libs.function.tools import generate_random_string, get_random_email
from libs.interfaces.api_base import ApiClientBase, ApiTestCaseBase


class CreateAccountAPITest(ApiTestCaseBase):
    """
    创建企业联系人
    """
    owner = "your_name"
    timeout = 300
    priority = ApiTestCaseBase.EnumPriority.BVT
    status = ApiTestCaseBase.EnumStatus.Ready
    account_contact_id = ""
    super_user = None

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        super_acc = self.get_account_new(group_name="permissions", group_index=0, role=1)
        self.super_user = ApiClientBase(
            acc=super_acc,
            app="meeting",
            auth_type=["cgi", "internal", "openapi", "u-openapi"]
        )

    def run_test(self):
        self.start_step("创建企业联系人")
        alias_contact_id = generate_random_string(10)
        params = {
            "account_contacts": [{
                "alias_contact_id": alias_contact_id,
                "name": generate_random_string(10),
                "mobile": "",
                "email": get_random_email()
            }]
        }
        rsp = self.super_user.create_account_api(
            headers=self.super_user.u_openapi_header, **params
        )
        self.log_info(f"创建企业联系人{rsp}")
        data = rsp["content"]["data"]
        if "account_contacts" in data and len(data["account_contacts"]) >= 1:
            self.account_contact_id = data["account_contacts"][0]["account_contact_id"]

        self.start_step("查询企业联系人")
        rsp = self.super_user.get_contacts_by_account_contact_id(
            account_contact_id=self.account_contact_id
        )
        self.log_info(f"查询企业联系人{rsp}")
        account_contacts = rsp["content"]["data"]["account_contacts"]
        has_contact = False
        for contact_info in account_contacts:
            if contact_info["account_contact_id"] == self.account_contact_id:
                has_contact = True
        self.assert_equal(
            f"查询企业联系人, 预期有企业联系人{self.account_contact_id}",
            has_contact is True
        )

    def post_test(self):
        if self.account_contact_id != "":
            self.start_step("删除企业联系人")
            params = {"account_contact_ids": [self.account_contact_id]}
            rsp = self.super_user.delete_account_api(
                headers=self.super_user.u_openapi_header, **params
            )
            self.log_info(f"删除企业联系人{rsp}")
```

### 1.2 异常场景 - 创建相同 alias_id 的联系人

```python
class CreateAccountWithAliasIDAPITest(ApiTestCaseBase):
    """
    创建企业联系人, 创建相同的 alias_id 企业联系人，预期返回 10373
    """
    owner = "your_name"
    timeout = 300
    priority = ApiTestCaseBase.EnumPriority.BVT
    status = ApiTestCaseBase.EnumStatus.Ready
    account_contact_id = ""
    super_user = None

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        super_acc = self.get_account_new(group_name="permissions", group_index=0, role=1)
        self.super_user = ApiClientBase(
            acc=super_acc,
            app="meeting",
            auth_type=["cgi", "internal", "openapi", "u-openapi"]
        )

    def run_test(self):
        self.start_step("创建企业联系人")
        alias_contact_id = generate_random_string(10)
        params = {
            "account_contacts": [{
                "alias_contact_id": alias_contact_id,
                "name": generate_random_string(10),
                "mobile": "",
                "email": get_random_email()
            }]
        }
        rsp = self.super_user.create_account_api(
            headers=self.super_user.u_openapi_header, **params
        )
        self.log_info(f"创建企业联系人{rsp}")
        data = rsp["content"]["data"]
        if "account_contacts" in data and len(data["account_contacts"]) >= 1:
            self.account_contact_id = data["account_contacts"][0]["account_contact_id"]

        self.start_step("创建相同 alias_id 的企业联系人，预期失败")
        params = {
            "account_contacts": [{
                "alias_contact_id": alias_contact_id,  # 相同的 alias_contact_id
                "name": generate_random_string(10),
                "mobile": "",
                "email": get_random_email()
            }]
        }
        rsp = self.super_user.create_account_api(**params, check_code=400)
        self.log_info(f"创建企业联系人{rsp}")
        code = rsp["content"]["code"]
        self.assert_equal(
            f"创建企业联系人, 相同 alias_id，创建失败, 预期 code=10373",
            code == 10373
        )

    def post_test(self):
        if self.account_contact_id != "":
            self.start_step("删除企业联系人")
            params = {"account_contact_ids": [self.account_contact_id]}
            rsp = self.super_user.delete_account_api(
                headers=self.super_user.u_openapi_header, **params
            )
            self.log_info(f"删除企业联系人{rsp}")
```

### 1.3 正常场景 - 创建同名联系人

```python
class CreateAccountWithSameNameAPITest(ApiTestCaseBase):
    """
    创建企业联系人, 创建同名企业联系人，预期创建成功
    """
    owner = "your_name"
    timeout = 300
    priority = ApiTestCaseBase.EnumPriority.BVT
    status = ApiTestCaseBase.EnumStatus.Ready
    account_contact_id = ""
    account_contact_id_with_same_name = ""
    super_user = None

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        super_acc = self.get_account_new(group_name="permissions", group_index=0, role=1)
        self.super_user = ApiClientBase(
            acc=super_acc,
            app="meeting",
            auth_type=["cgi", "internal", "openapi", "u-openapi"]
        )

    def run_test(self):
        contact_name = generate_random_string(10)

        self.start_step("创建企业联系人（第一个）")
        params = {
            "account_contacts": [{
                "alias_contact_id": generate_random_string(10),
                "name": contact_name,
                "mobile": "",
                "email": get_random_email()
            }]
        }
        rsp = self.super_user.create_account_api(
            headers=self.super_user.u_openapi_header, **params
        )
        self.log_info(f"创建企业联系人{rsp}")
        data = rsp["content"]["data"]
        if "account_contacts" in data and len(data["account_contacts"]) >= 1:
            self.account_contact_id = data["account_contacts"][0]["account_contact_id"]

        self.start_step("创建同名企业联系人（第二个），预期成功")
        params = {
            "account_contacts": [{
                "alias_contact_id": generate_random_string(10),  # 不同的 alias_id
                "name": contact_name,  # 相同的 name
                "mobile": "",
                "email": get_random_email()
            }]
        }
        rsp = self.super_user.create_account_api(**params, check_code=200)
        self.log_info(f"创建企业联系人{rsp}")
        data = rsp["content"]["data"]
        if "account_contacts" in data and len(data["account_contacts"]) >= 1:
            self.account_contact_id_with_same_name = data["account_contacts"][0]["account_contact_id"]

        self.start_step("查询同名企业联系人")
        rsp = self.super_user.get_contacts_by_account_contact_id(
            account_contact_id=self.account_contact_id_with_same_name
        )
        self.log_info(f"查询企业联系人{rsp}")
        account_contacts = rsp["content"]["data"]["account_contacts"]
        has_contact = False
        for contact_info in account_contacts:
            if contact_info["account_contact_id"] == self.account_contact_id_with_same_name:
                has_contact = True
        self.assert_equal(
            f"查询企业联系人, 预期有企业联系人{self.account_contact_id_with_same_name}",
            has_contact is True
        )

    def post_test(self):
        for contact_id in [self.account_contact_id, self.account_contact_id_with_same_name]:
            if contact_id != "":
                self.start_step("删除企业联系人")
                params = {"account_contact_ids": [contact_id]}
                rsp = self.super_user.delete_account_api(
                    headers=self.super_user.u_openapi_header, **params
                )
                self.log_info(f"删除企业联系人{rsp}")
```

### 1.4 正常场景 - 创建无手机号和邮箱的联系人

```python
class CreateAccountWithoutPhoneAndEmailAPITest(ApiTestCaseBase):
    """
    创建企业联系人, 企业联系人无手机号和邮箱信息
    """
    owner = "your_name"
    timeout = 300
    priority = ApiTestCaseBase.EnumPriority.BVT
    status = ApiTestCaseBase.EnumStatus.Ready
    account_contact_id = ""
    super_user = None

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        super_acc = self.get_account_new(group_name="permissions", group_index=0, role=1)
        self.super_user = ApiClientBase(
            acc=super_acc,
            app="meeting",
            auth_type=["cgi", "internal", "openapi", "u-openapi"]
        )

    def run_test(self):
        self.start_step("创建企业联系人（无手机号和邮箱）")
        params = {
            "account_contacts": [{
                "alias_contact_id": generate_random_string(10),
                "name": generate_random_string(10),
                "mobile": "",   # 手机号为空
                "email": ""     # 邮箱为空
            }]
        }
        rsp = self.super_user.create_account_api(
            headers=self.super_user.u_openapi_header, **params
        )
        self.log_info(f"创建企业联系人{rsp}")
        data = rsp["content"]["data"]
        if "account_contacts" in data and len(data["account_contacts"]) >= 1:
            self.account_contact_id = data["account_contacts"][0]["account_contact_id"]

        self.start_step("查询企业联系人")
        rsp = self.super_user.get_contacts_by_account_contact_id(
            account_contact_id=self.account_contact_id
        )
        self.log_info(f"查询企业联系人{rsp}")
        account_contacts = rsp["content"]["data"]["account_contacts"]
        has_contact = False
        for contact_info in account_contacts:
            if contact_info["account_contact_id"] == self.account_contact_id:
                has_contact = True
        self.assert_equal(
            f"查询企业联系人, 预期有企业联系人{self.account_contact_id}",
            has_contact is True
        )

    def post_test(self):
        if self.account_contact_id != "":
            self.start_step("删除企业联系人")
            params = {"account_contact_ids": [self.account_contact_id]}
            rsp = self.super_user.delete_account_api(
                headers=self.super_user.u_openapi_header, **params
            )
            self.log_info(f"删除企业联系人{rsp}")
```

---

## 二、修改企业联系人用例模板

### 2.1 正常场景 - 修改企业联系人

```python
# -*- coding: utf-8 -*-
import time

from libs.function.tools import generate_random_string, get_random_email
from libs.interfaces.api_base import ApiClientBase, ApiTestCaseBase


class ModifyAccountAPITest(ApiTestCaseBase):
    """
    修改企业联系人
    """
    owner = "your_name"
    timeout = 300
    priority = ApiTestCaseBase.EnumPriority.BVT
    status = ApiTestCaseBase.EnumStatus.Ready
    account_contact_id = ""
    super_user = None

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        super_acc = self.get_account_new(group_name="permissions", group_index=0, role=1)
        self.super_user = ApiClientBase(
            acc=super_acc,
            app="meeting",
            auth_type=["cgi", "internal", "openapi", "u-openapi"]
        )

    def run_test(self):
        self.start_step("创建企业联系人")
        contact_name = generate_random_string(10)
        params = {
            "account_contacts": [{
                "alias_contact_id": generate_random_string(10),
                "name": contact_name,
                "mobile": "",
                "email": ""
            }]
        }
        rsp = self.super_user.create_account_api(
            headers=self.super_user.u_openapi_header, **params
        )
        self.log_info(f"创建企业联系人{rsp}")
        data = rsp["content"]["data"]
        if "account_contacts" in data and len(data["account_contacts"]) >= 1:
            self.account_contact_id = data["account_contacts"][0]["account_contact_id"]

        self.start_step("修改企业联系人")
        cur_email = get_random_email()
        params = {
            "name": contact_name,
            "mobile": "",
            "email": cur_email
        }
        rsp = self.super_user.modify_account_api(
            account_contact_id=self.account_contact_id, **params
        )
        self.log_info(f"修改企业联系人{rsp}")
        time.sleep(5)  # 等待数据同步

        self.start_step("查询企业联系人，验证修改结果")
        rsp = self.super_user.get_contacts_by_account_contact_id(
            account_contact_id=self.account_contact_id
        )
        self.log_info(f"查询企业联系人{rsp}")
        account_contacts = rsp["content"]["data"]["account_contacts"]
        cur_contact_info = None
        for contact_info in account_contacts:
            if contact_info["account_contact_id"] == self.account_contact_id:
                cur_contact_info = contact_info
        self.assert_equal(
            f"查询企业联系人, 预期有企业联系人{self.account_contact_id}",
            cur_contact_info is not None
        )
        self.assert_equal(
            f"企业联系人邮箱应更新为{cur_email}",
            cur_contact_info["email"] == cur_email
        )
        self.assert_equal(
            "企业联系人手机号应为空",
            cur_contact_info["mobile"] == ""
        )

    def post_test(self):
        if self.account_contact_id != "":
            self.start_step("删除企业联系人")
            params = {"account_contact_ids": [self.account_contact_id]}
            rsp = self.super_user.delete_account_api(
                headers=self.super_user.u_openapi_header, **params
            )
            self.log_info(f"删除企业联系人{rsp}")
```

### 2.2 异常场景 - 修改联系人邮箱为空（邮箱不可清空）

```python
class ModifyAccountWithoutPhoneAndEmailAPITest(ApiTestCaseBase):
    """
    修改企业联系人, 邮箱传空字符串，邮箱字段不会被清空
    """
    owner = "your_name"
    timeout = 300
    priority = ApiTestCaseBase.EnumPriority.BVT
    status = ApiTestCaseBase.EnumStatus.Ready
    account_contact_id = ""
    super_user = None

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        super_acc = self.get_account_new(group_name="permissions", group_index=0, role=1)
        self.super_user = ApiClientBase(
            acc=super_acc,
            app="meeting",
            auth_type=["cgi", "internal", "openapi", "u-openapi"]
        )

    def run_test(self):
        self.start_step("创建企业联系人（含邮箱）")
        contact_name = generate_random_string(10)
        params = {
            "account_contacts": [{
                "alias_contact_id": generate_random_string(10),
                "name": contact_name,
                "mobile": "",
                "email": get_random_email()  # 创建时设置邮箱
            }]
        }
        rsp = self.super_user.create_account_api(
            headers=self.super_user.u_openapi_header, **params
        )
        self.log_info(f"创建企业联系人{rsp}")
        data = rsp["content"]["data"]
        if "account_contacts" in data and len(data["account_contacts"]) >= 1:
            self.account_contact_id = data["account_contacts"][0]["account_contact_id"]

        self.start_step("修改企业联系人，邮箱传空字符串")
        params = {
            "name": contact_name,
            "mobile": "",
            "email": ""  # 传空字符串，邮箱不应被清空
        }
        rsp = self.super_user.modify_account_api(
            account_contact_id=self.account_contact_id, **params
        )
        self.log_info(f"修改企业联系人{rsp}")
        time.sleep(5)  # 等待数据同步

        self.start_step("查询企业联系人，验证邮箱未被清空")
        rsp = self.super_user.get_contacts_by_account_contact_id(
            account_contact_id=self.account_contact_id
        )
        self.log_info(f"查询企业联系人{rsp}")
        account_contacts = rsp["content"]["data"]["account_contacts"]
        cur_contact_info = None
        for contact_info in account_contacts:
            if contact_info["account_contact_id"] == self.account_contact_id:
                cur_contact_info = contact_info
        self.assert_equal(
            f"查询企业联系人, 预期有企业联系人{self.account_contact_id}",
            cur_contact_info is not None
        )
        self.assert_equal(
            "邮箱传空字符串时，邮箱字段不应被清空",
            cur_contact_info["email"] != ""
        )

    def post_test(self):
        if self.account_contact_id != "":
            self.start_step("删除企业联系人")
            params = {"account_contact_ids": [self.account_contact_id]}
            rsp = self.super_user.delete_account_api(
                headers=self.super_user.u_openapi_header, **params
            )
            self.log_info(f"删除企业联系人{rsp}")
```

---

## 三、删除企业联系人用例模板

### 3.1 正常场景 - 删除企业联系人

```python
# -*- coding: utf-8 -*-
from libs.function.tools import generate_random_string, get_random_email
from libs.interfaces.api_base import ApiClientBase, ApiTestCaseBase


class DeleteAccountAPITest(ApiTestCaseBase):
    """
    删除企业联系人
    """
    owner = "your_name"
    timeout = 300
    priority = ApiTestCaseBase.EnumPriority.BVT
    status = ApiTestCaseBase.EnumStatus.Ready
    account_contact_id = ""
    has_contact = True
    super_user = None

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        super_acc = self.get_account_new(group_name="permissions", group_index=0, role=1)
        self.super_user = ApiClientBase(
            acc=super_acc,
            app="meeting",
            auth_type=["cgi", "internal", "openapi", "u-openapi"]
        )

    def run_test(self):
        self.start_step("创建企业联系人")
        params = {
            "account_contacts": [{
                "alias_contact_id": generate_random_string(10),
                "name": generate_random_string(10),
                "mobile": "",
                "email": get_random_email()
            }]
        }
        rsp = self.super_user.create_account_api(
            headers=self.super_user.u_openapi_header, **params
        )
        self.log_info(f"创建企业联系人{rsp}")
        data = rsp["content"]["data"]
        if "account_contacts" in data and len(data["account_contacts"]) >= 1:
            self.account_contact_id = data["account_contacts"][0]["account_contact_id"]

        self.start_step("删除企业联系人")
        params = {"account_contact_ids": [self.account_contact_id]}
        rsp = self.super_user.delete_account_api(
            headers=self.super_user.u_openapi_header, **params
        )
        self.log_info(f"删除企业联系人{rsp}")
        self.has_contact = False

        self.start_step("查询企业联系人，验证已删除")
        rsp = self.super_user.get_contacts_by_account_contact_id(
            account_contact_id=self.account_contact_id
        )
        self.log_info(f"查询企业联系人{rsp}")
        account_contacts = rsp["content"]["data"]["account_contacts"]
        for contact_info in account_contacts:
            if contact_info["account_contact_id"] == self.account_contact_id:
                self.has_contact = True
        self.assert_equal(
            f"查询企业联系人, 预期联系人{self.account_contact_id}已被删除",
            self.has_contact is False
        )

    def post_test(self):
        if self.account_contact_id != "" and self.has_contact is True:
            self.start_step("删除企业联系人（清理）")
            params = {"account_contact_ids": [self.account_contact_id]}
            rsp = self.super_user.delete_account_api(
                headers=self.super_user.u_openapi_header, **params
            )
            self.log_info(f"删除企业联系人{rsp}")
```

### 3.2 异常场景 - 删除已删除的联系人（幂等验证）

```python
class DeleteAccountDeletedAPITest(ApiTestCaseBase):
    """
    删除企业联系人，删除已删除的企业联系人，预期返回成功（幂等）
    """
    owner = "your_name"
    timeout = 300
    priority = ApiTestCaseBase.EnumPriority.BVT
    status = ApiTestCaseBase.EnumStatus.Ready
    account_contact_id = ""
    super_user = None

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        super_acc = self.get_account_new(group_name="permissions", group_index=0, role=1)
        self.super_user = ApiClientBase(
            acc=super_acc,
            app="meeting",
            auth_type=["cgi", "internal", "openapi", "u-openapi"]
        )

    def run_test(self):
        self.start_step("创建企业联系人")
        params = {
            "account_contacts": [{
                "alias_contact_id": generate_random_string(10),
                "name": generate_random_string(10),
                "mobile": "",
                "email": get_random_email()
            }]
        }
        rsp = self.super_user.create_account_api(
            headers=self.super_user.u_openapi_header, **params
        )
        self.log_info(f"创建企业联系人{rsp}")
        data = rsp["content"]["data"]
        if "account_contacts" in data and len(data["account_contacts"]) >= 1:
            self.account_contact_id = data["account_contacts"][0]["account_contact_id"]

        self.start_step("第一次删除企业联系人")
        params = {"account_contact_ids": [self.account_contact_id]}
        rsp = self.super_user.delete_account_api(
            headers=self.super_user.u_openapi_header, **params
        )
        self.log_info(f"删除企业联系人{rsp}")

        self.start_step("第二次删除已删除的企业联系人，预期返回成功")
        rsp = self.super_user.delete_account_api(
            headers=self.super_user.u_openapi_header, **params
        )
        self.log_info(f"再次删除企业联系人{rsp}")
        self.assert_equal(
            "重复删除企业联系人，预期返回成功",
            rsp["content"]["code"] == 0
        )

    def post_test(self):
        pass
```

---

## 四、越权验证用例模板

### 4.1 创建越权 - 无 token

```python
# -*- coding: utf-8 -*-
from libs.function.tools import generate_random_string, get_random_email
from libs.interfaces.api_base import ApiClientBase, ApiTestCaseBase


class CreateAccountContactsOP1Test(ApiTestCaseBase):
    """
    创建企业联系人, 越权验证, header 的 auth 为空，预期返回 401
    """
    owner = "your_name"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"
    super_user = None

    def pre_test(self):
        self.start_step("获取账号并实例化")
        super_acc = self.get_account_new(group_name="permissions", role=1)
        self.super_user = ApiClientBase(
            acc=super_acc,
            auth_type=["cgi", "u-openapi"],
            app="meeting"
        )

    def run_test(self):
        self.start_step("创建企业联系人（无 token），预期返回 401")
        headers = {"Authorization": ""}
        params = {
            "account_contacts": [{
                "alias_contact_id": generate_random_string(10),
                "name": generate_random_string(10),
                "mobile": "",
                "email": get_random_email()
            }]
        }
        rsp = self.super_user.batch_create_account_contact_api(
            headers=headers, check_code=401, **params
        )
        self.log_info(f"创建企业联系人{rsp}")

    def post_test(self):
        pass
```

### 4.2 创建越权 - 替换 token

```python
class CreateAccountContactsOP2Test(ApiTestCaseBase):
    """
    创建企业联系人, 越权验证, 替换 token，使用租户 B 的 token 创建租户 A 的联系人，预期返回 401
    """
    owner = "your_name"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"
    super_user_a = None
    super_user_b = None
    account_contact_id = ""

    def pre_test(self):
        self.start_step("获取租户 A 账号并实例化")
        super_acc_a = self.get_account_new(group_name="doc", role=1)
        self.super_user_a = ApiClientBase(
            acc=super_acc_a,
            auth_type=["cgi", "openapi", "u-openapi"],
            app="doc"
        )

        self.start_step("获取租户 B 账号并实例化")
        super_acc_b = self.get_account_new(group_name="permissions", role=1)
        self.super_user_b = ApiClientBase(
            acc=super_acc_b,
            auth_type=["cgi", "openapi", "u-openapi"],
            app="meeting"
        )

    def run_test(self):
        self.start_step("使用租户 B 的 token 创建租户 A 的联系人，预期返回 401")
        params = {
            "account_contacts": [{
                "alias_contact_id": generate_random_string(10),
                "name": generate_random_string(10),
                "mobile": "",
                "email": get_random_email()
            }]
        }
        rsp = self.super_user_a.batch_create_account_contact_api(
            headers=self.super_user_b.openapi_header,
            check_code=401,
            **params
        )
        self.log_info(f"创建企业联系人{rsp}")

    def post_test(self):
        pass
```

### 4.3 查询越权 - 跨租户查询返回空列表

```python
class GetAccountContactsOP2Test(ApiTestCaseBase):
    """
    查询企业联系人, 越权验证, 使用租户 B 的 token 查询租户 A 的联系人，预期返回空列表
    """
    owner = "your_name"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"
    super_user_a = None
    super_user_b = None
    account_contact_id = ""

    def pre_test(self):
        self.start_step("获取租户 A 账号并实例化")
        super_acc_a = self.get_account_new(group_name="doc", role=1)
        self.super_user_a = ApiClientBase(
            acc=super_acc_a,
            auth_type=["cgi", "openapi", "u-openapi"],
            app="doc"
        )

        self.start_step("获取租户 B 账号并实例化")
        super_acc_b = self.get_account_new(group_name="permissions", role=1)
        self.super_user_b = ApiClientBase(
            acc=super_acc_b,
            auth_type=["cgi", "openapi", "u-openapi"],
            app="meeting"
        )

    def run_test(self):
        self.start_step("租户 A 创建企业联系人")
        params = {
            "account_contacts": [{
                "alias_contact_id": generate_random_string(10),
                "name": generate_random_string(10),
                "mobile": "",
                "email": get_random_email()
            }]
        }
        rsp = self.super_user_a.batch_create_account_contact_api(
            check_code=200, **params
        )
        self.log_info(f"创建企业联系人{rsp}")
        data = rsp["content"]["data"]
        if "account_contacts" in data and len(data["account_contacts"]) != 0:
            self.account_contact_id = data["account_contacts"][0]["account_contact_id"]

        self.start_step("使用租户 B 的 token 查询租户 A 的联系人，预期返回空列表")
        rsp = self.super_user_b.get_account_contacts_api(
            account_contact_id=self.account_contact_id,
            check_code=200
        )
        self.log_info(f"查询企业联系人{rsp}")
        self.assert_equal(
            "跨租户查询企业联系人，预期 code=0",
            rsp["content"]["code"] == 0
        )
        contacts = rsp["content"]["data"]["account_contacts"]
        self.assert_equal(
            "跨租户查询企业联系人，预期返回空列表",
            len(contacts) == 0
        )

    def post_test(self):
        if self.account_contact_id != "":
            self.start_step("删除企业联系人（清理）")
            params = {"account_contact_ids": [self.account_contact_id]}
            rsp = self.super_user_a.delete_account_contact_api(
                check_code=200, **params
            )
            self.log_info(f"删除企业联系人{rsp}")
```

---

## 五、用例说明

### 5.1 用例分类

| 用例类 | 场景 | 优先级 |
|--------|------|--------|
| `CreateAccountAPITest` | 正常创建企业联系人 | BVT |
| `CreateAccountWithAliasIDAPITest` | 重复 alias_id 创建失败 | BVT |
| `CreateAccountWithSameNameAPITest` | 同名联系人创建成功 | BVT |
| `CreateAccountWithoutPhoneAndEmailAPITest` | 无手机号和邮箱创建 | BVT |
| `ModifyAccountAPITest` | 正常修改企业联系人 | BVT |
| `ModifyAccountWithoutPhoneAndEmailAPITest` | 邮箱传空不清空 | BVT |
| `DeleteAccountAPITest` | 正常删除企业联系人 | BVT |
| `DeleteAccountDeletedAPITest` | 重复删除幂等验证 | BVT |
| `CreateAccountContactsOP1Test` | 创建越权-无 token | Normal |
| `CreateAccountContactsOP2Test` | 创建越权-替换 token | Normal |
| `GetAccountContactsOP2Test` | 查询越权-跨租户返回空 | Normal |

### 5.2 关键注意事项

1. **鉴权区分**：创建/修改/删除使用 `u_openapi_header`，查询使用 `openapi_header`
2. **数量上限**：单个租户最多 30 个企业联系人，测试前需确认当前数量
3. **修改后等待**：修改操作后需 `time.sleep(5)` 等待数据同步
4. **post_test 清理**：每个用例必须在 `post_test` 中清理创建的联系人
5. **alias_contact_id 唯一性**：使用 `generate_random_string(10)` 生成随机 alias_id 避免冲突
