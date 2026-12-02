# 部门上传场景用例模板

## 模板说明

本模板用于生成部门上传场景的测试用例，参考 ImportDepartmentsOP01Test 测试用例结构。包含完整的部门上传流程：获取COS token、下载部门Excel模板、上传部门Excel文件、查询上传状态等。

## 用例生成模板

```python
# -*- coding: utf-8 -*-
# @Time    : {current_time}
# @Author  : {user_name}
# @File    : {test_case_name}.py
import os
import time

from libs.function.tools import timestamp
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase


class {test_case_name}Base(ApiTestCaseBase):
    """
    部门上传测试用例基类
    """

    def write_binary_to_excel(self, binary_data: bytes, filename: str = None) -> str:
        """
        将二进制数据写入Excel文件，保存到当前用例执行目录下

        Args:
            binary_data: Excel文件的二进制数据（bytes类型）
            filename: 文件名，默认为None时自动生成带时间戳的文件名

        Returns:
            str: 生成的文件完整路径
        """
        try:
            # 获取当前文件所在目录
            current_file_path = os.path.abspath(__file__)
            dir_path = os.path.dirname(current_file_path)

            # 生成文件名
            if filename is None:
                timestamp = time.strftime("%Y%m%d_%H%M%S", time.localtime())
                filename = f"excel_from_binary_{timestamp}.xlsx"

            # 确保文件名以.xlsx结尾
            if not filename.endswith('.xlsx'):
                filename = f"{filename}.xlsx"

            # 生成完整文件路径
            file_path = os.path.join(dir_path, filename)

            # 写入二进制数据到文件
            with open(file_path, 'wb') as f:
                f.write(binary_data)

            self.logger_info(f"二进制数据已成功写入Excel文件: {file_path}")
            self.logger_info(f"文件大小: {len(binary_data)} 字节")

            # 验证文件是否成功创建
            if os.path.exists(file_path):
                actual_size = os.path.getsize(file_path)
                self.logger_info(f"文件验证成功，实际大小: {actual_size} 字节")
                return file_path
            else:
                self.logger_warning("文件创建失败")
                return None

        except Exception as e:  # NOCA:broad-except(设计如此)
            self.logger_warning(f"写入二进制数据到Excel文件失败: {str(e)}")
            raise

    def delete_file_if_exists(self, file_path: str) -> bool:
        """
        判断文件是否存在，如果存在则删除文件

        Args:
            file_path: 文件的完整路径

        Returns:
            bool: True表示文件已删除或不存在，False表示删除失败
        """
        try:
            # 判断文件是否存在
            if os.path.exists(file_path):
                self.logger_info(f"文件存在，准备删除: {file_path}")
                # 删除文件
                os.remove(file_path)
                self.logger_info(f"文件已成功删除: {file_path}")
                return True
            else:
                self.logger_info(f"文件不存在，无需删除: {file_path}")
                return True

        except PermissionError:
            self.logger_warning(f"删除文件失败，权限不足: {file_path}")
            return False
        except Exception as e:  # NOCA:broad-except(设计如此)
            self.logger_warning(f"删除文件失败: {file_path}, 错误信息: {str(e)}")
            return False


class {test_case_name}01Test({test_case_name}Base):
    """
    上传部门，包含根部门
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready

    account_id = ""
    parent_id = ""
    department_id = ""
    department_info = {{}}
    sleep_time = 5

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        super_acc = self.get_account_new(group_name="meeting", role=1)
        self.super_user = ApiClientBase(acc=super_acc, app="meeting",
                                          auth_type=["cgi", "openapi", "u-openapi", "internal"])
        self.account_id = super_acc[2]

        self.start_step("获取租户根部门")
        rsp = self.super_user.get_root_unit_id_api()
        self.parent_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取租户{self.account_id}的根部门{self.parent_id}")

        early_ctime = timestamp("MS")
        department_name = f"{{self.__class__.__name__}}_{{early_ctime}}"
        params = {{
            "department_name": department_name,
            "parent_id": self.parent_id,
            "order": "1"
        }}
        self.start_step("创建部门")
        rsp = self.super_user.create_department_api(headers=self.super_user.u_openapi_header, **params)
        self.log_info(f"批量查询部门信息{{rsp}}")
        self.department_id = rsp["content"]["data"]["department"]["department_id"]
        time.sleep(self.sleep_time)

        self.start_step(f"查询创建部门{{self.department_id}}的信息")
        rsp = self.super_user.get_departments_info_api(self.department_id)
        self.department_info = rsp["content"]["data"]["department"]
        cur_dept_id = self.department_info["department_id"]
        self.assert_equal(f"查询创建部门{{self.department_id}}的信息，预期部门ID={{cur_dept_id}}",
                          cur_dept_id == self.department_id)

    def run_test(self):
        self.start_step("获取cos token")
        rsp = self.super_user.get_cos_token()
        set_cookie = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"cos token: {{set_cookie}}")

        cur_cookie = self.super_user.cookie
        cur_cookie_str_list = cur_cookie.split(";", -1)
        session_token = ""
        for cookie_item in cur_cookie_str_list:
            if 'session_token' in cookie_item:
                session_token = cookie_item
                break

        self.logger_info(f"session_token: {{session_token}}")
        new_cookie = f"{{session_token}};{{set_cookie}}"

        self.start_step("下载部门excel")
        department_ids = [self.department_id]
        rsp = self.super_user.export_departments_v2(headers={{"Cookie": new_cookie}}, department_ids=department_ids)
        self.log_info(f"下载部门excel: {{rsp}}")
        task_id = rsp["content"]["task_id"]

        self.start_step("获取下载文件路径")
        rsp = self.super_user.get_results_v2(task_id=task_id, check_code=200)
        self.logger_info(f"获取下载文件路径: {{rsp}}")
        download_url = rsp["content"]["download_url"]
        status = rsp["content"]["status"]
        retry_count = 0
        while status != 1 and retry_count < 3:
            retry_count += 1
            rsp = self.super_user.get_results_v2(task_id=task_id, check_code=200)
            self.logger_info(f"获取下载文件路径: {{rsp}}")
            download_url = rsp["content"]["download_url"]
            status = rsp["content"]["status"]
            time.sleep(3)

        self.start_step("获取下载文件内容")
        rsp = self.super_user.go_redirect_url(redirect_url=download_url, check_code=200)
        self.logger_info(f"下载内容: {{rsp}}")
        content = rsp["content"]
        file_name = f"template_for_uploading_departments_{{time.strftime('%Y%m%d_%H%M%S')}}.xlsx"
        self.write_binary_to_excel(binary_data=content, filename=file_name)
        time.sleep(5)

        self.start_step("上传部门")
        new_cookie = f"{{session_token}};{{set_cookie}}"
        current_file_path = os.path.abspath(__file__)
        dir_path = os.path.dirname(current_file_path)
        self.file_path = f"{{dir_path}}/{{file_name}}"
        self.logger_info(f"文件路径: {{self.file_path}}")
        # TODO，接口调用
        # 调用部门上传接口
        rsp = self.super_user.import_departments_by_excel(
            cookie=new_cookie, 
            file_path=self.file_path,
            check_code=200
        )
        self.logger_info(f"部门上传接口响应: {{rsp}}")
        task_id = rsp["content"]["task_id"]
        self.logger_info(f"上传任务ID: {{task_id}}")

        self.start_step("查询上传状态")
        rsp = self.super_user.get_status_of_importing_task(task_id=task_id)
        self.logger_info(f"上传状态查询: {{rsp}}")
        status = rsp["content"]["status"]
        self.logger_info(f"当前状态: {{status}}")
        retry_count = 0
        while status != 1 and retry_count < 3:
            retry_count += 1
            rsp = self.super_user.get_status_of_importing_task(task_id=task_id)
            self.logger_info(f"上传状态查询: {{rsp}}")
            status = rsp["content"]["status"]
            self.logger_info(f"当前状态: {{status}}")
            time.sleep(3)

    def post_test(self):
        if self.department_id != "":
            self.start_step(f"删除部门部门{{self.department_id}}")
            rsp = self.super_user.delete_department_api(headers=self.super_user.u_openapi_header,
                                                        department_id=self.department_id)
            self.log_info(f"删除部门部门{{self.department_id}}【{{rsp}}】")
        self.delete_file_if_exists(file_path=self.file_path)


class {test_case_name}02Test({test_case_name}Base):
    """
    上传部门
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready

    account_id = ""
    parent_id = ""
    department_id = ""
    department_info = {{}}
    sleep_time = 5

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        super_acc = self.get_account_new(group_name="meeting", role=1)
        self.super_user = ApiClientBase(acc=super_acc, app="meeting",
                                          auth_type=["cgi", "openapi", "u-openapi", "internal"])
        self.account_id = super_acc[2]

        self.start_step("获取租户根部门")
        rsp = self.super_user.get_root_unit_id_api()
        self.parent_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取租户{self.account_id}的根部门{self.parent_id}")

        early_ctime = timestamp("MS")
        department_name = f"{{self.__class__.__name__}}_{{early_ctime}}"
        params = {{
            "department_name": department_name,
            "parent_id": self.parent_id,
            "order": "1"
        }}
        self.start_step("创建部门")
        rsp = self.super_user.create_department_api(headers=self.super_user.u_openapi_header, **params)
        self.log_info(f"批量查询部门信息{{rsp}}")
        self.department_id = rsp["content"]["data"]["department"]["department_id"]
        time.sleep(self.sleep_time)

        self.start_step(f"查询创建部门{{self.department_id}}的信息")
        rsp = self.super_user.get_departments_info_api(self.department_id)
        self.department_info = rsp["content"]["data"]["department"]
        cur_dept_id = self.department_info["department_id"]
        self.assert_equal(f"查询创建部门{{self.department_id}}的信息，预期部门ID={{cur_dept_id}}",
                          cur_dept_id == self.department_id)

    def run_test(self):
        self.start_step("获取cos token")
        rsp = self.super_user.get_cos_token()
        set_cookie = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"cos token: {{set_cookie}}")

        cur_cookie = self.super_user.cookie
        cur_cookie_str_list = cur_cookie.split(";", -1)
        session_token = ""
        for cookie_item in cur_cookie_str_list:
            if 'session_token' in cookie_item:
                session_token = cookie_item
                break

        self.logger_info(f"session_token: {{session_token}}")
        new_cookie = f"{{session_token}};{{set_cookie}}"

        self.start_step("下载部门excel")
        department_ids = [self.parent_id, self.department_id]
        rsp = self.super_user.export_departments_v2(headers={{"Cookie": new_cookie}}, department_ids=department_ids)
        self.log_info(f"下载部门excel: {{rsp}}")
        task_id = rsp["content"]["task_id"]

        self.start_step("获取下载文件路径")
        rsp = self.super_user.get_results_v2(task_id=task_id, check_code=200)
        self.logger_info(f"获取下载文件路径: {{rsp}}")
        download_url = rsp["content"]["download_url"]
        status = rsp["content"]["status"]
        retry_count = 0
        while status != 1 and retry_count < 3:
            retry_count += 1
            rsp = self.super_user.get_results_v2(task_id=task_id, check_code=200)
            self.logger_info(f"获取下载文件路径: {{rsp}}")
            download_url = rsp["content"]["download_url"]
            status = rsp["content"]["status"]
            time.sleep(3)

        self.start_step("获取下载文件内容")
        rsp = self.super_user.go_redirect_url(redirect_url=download_url, check_code=200)
        self.logger_info(f"下载内容: {{rsp}}")
        content = rsp["content"]
        file_name = f"template_for_uploading_departments_{{time.strftime('%Y%m%d_%H%M%S')}}.xlsx"
        self.write_binary_to_excel(binary_data=content, filename=file_name)
        time.sleep(5)

        self.start_step("上传部门")
        new_cookie = f"{{session_token}};{{set_cookie}}"
        current_file_path = os.path.abspath(__file__)
        dir_path = os.path.dirname(current_file_path)
        self.file_path = f"{{dir_path}}/{{file_name}}"
        self.logger_info(f"文件路径: {{self.file_path}}")
        # TODO，接口调用
        # 调用部门上传接口
        rsp = self.super_user.import_departments_by_excel(
            cookie=new_cookie, 
            file_path=self.file_path,
            check_code=200
        )
        self.logger_info(f"部门上传接口响应: {{rsp}}")
        task_id = rsp["content"]["task_id"]
        self.logger_info(f"上传任务ID: {{task_id}}")

        self.start_step("查询上传状态")
        rsp = self.super_user.get_status_of_importing_task(task_id=task_id)
        self.logger_info(f"上传状态查询: {{rsp}}")
        status = rsp["content"]["status"]
        self.logger_info(f"当前状态: {{status}}")
        retry_count = 0
        while status != 1 and retry_count < 3:
            retry_count += 1
            rsp = self.super_user.get_status_of_importing_task(task_id=task_id)
            self.logger_info(f"上传状态查询: {{rsp}}")
            status = rsp["content"]["status"]
            self.logger_info(f"当前状态: {{status}}")
            time.sleep(3)

    def post_test(self):
        if self.department_id != "":
            self.start_step(f"删除部门部门{{self.department_id}}")
            rsp = self.super_user.delete_department_api(headers=self.super_user.u_openapi_header,
                                                        department_id=self.department_id)
            self.log_info(f"删除部门部门{{self.department_id}}【{{rsp}}】")
        self.delete_file_if_exists(file_path=self.file_path)


class {test_case_name}03Test({test_case_name}Base):
    """
    上传部门，角色越权
    """

    owner = "{test_owner}"
    timeout = 5
    priority = ApiTestCaseBase.EnumPriority.Normal
    status = ApiTestCaseBase.EnumStatus.Ready

    account_id = ""
    parent_id = ""
    department_id = ""
    department_info = {{}}
    sleep_time = 5

    other_acc, other_user = [None] * 2
    other_account_id = ""
    other_user_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        cur_auth_type = ["cgi", "openapi", "u-openapi", "internal"]
        super_acc = self.get_account_new(group_name="tenant_b", role=1)
        self.super_user = ApiClientBase(acc=super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = super_acc[2]

        self.start_step("获取其他租户账号并实例化")
        self.other_acc = self.get_account_new(group_name="tenant_b", role=0)
        self.other_user = ApiClientBase(acc=self.other_acc, app="doc", auth_type=cur_auth_type)
        self.other_account_id = self.other_acc[2]
        self.other_user_id = self.other_acc[3]

        self.start_step("获取租户根部门")
        rsp = self.super_user.get_root_unit_id_api()
        self.parent_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取租户{self.account_id}的根部门{self.parent_id}")

        early_ctime = timestamp("MS")
        department_name = f"{{self.__class__.__name__}}_{{early_ctime}}"
        params = {{
            "department_name": department_name,
            "parent_id": self.parent_id,
            "order": "1"
        }}
        self.start_step("创建部门")
        rsp = self.super_user.create_department_api(headers=self.super_user.u_openapi_header, **params)
        self.log_info(f"批量查询部门信息{{rsp}}")
        self.department_id = rsp["content"]["data"]["department"]["department_id"]
        time.sleep(self.sleep_time)

        self.start_step(f"查询创建部门{{self.department_id}}的信息")
        rsp = self.super_user.get_departments_info_api(self.department_id)
        self.department_info = rsp["content"]["data"]["department"]
        cur_dept_id = self.department_info["department_id"]
        self.assert_equal(f"查询创建部门{{self.department_id}}的信息，预期部门ID={{cur_dept_id}}",
                          cur_dept_id == self.department_id)

    def run_test(self):
        self.start_step("获取cos token")
        rsp = self.super_user.get_cos_token()
        set_cookie = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"cos token: {{set_cookie}}")

        cur_cookie = self.super_user.cookie
        cur_cookie_str_list = cur_cookie.split(";", -1)
        session_token = ""
        for cookie_item in cur_cookie_str_list:
            if 'session_token' in cookie_item:
                session_token = cookie_item
                break

        self.logger_info(f"session_token: {{session_token}}")
        new_cookie = f"{{session_token}};{{set_cookie}}"

        self.start_step("下载部门excel")
        department_ids = [self.department_id]
        rsp = self.super_user.export_departments_v2(headers={{"Cookie": new_cookie}}, department_ids=department_ids)
        self.log_info(f"下载部门excel: {{rsp}}")
        task_id = rsp["content"]["task_id"]

        self.start_step("获取下载文件路径")
        rsp = self.super_user.get_results_v2(task_id=task_id, check_code=200)
        self.logger_info(f"获取下载文件路径: {{rsp}}")
        download_url = rsp["content"]["download_url"]
        status = rsp["content"]["status"]
        retry_count = 0
        while status != 1 and retry_count < 3:
            retry_count += 1
            rsp = self.super_user.get_results_v2(task_id=task_id, check_code=200)
            self.logger_info(f"获取下载文件路径: {{rsp}}")
            download_url = rsp["content"]["download_url"]
            status = rsp["content"]["status"]
            time.sleep(3)

        self.start_step("获取下载文件内容")
        rsp = self.super_user.go_redirect_url(redirect_url=download_url, check_code=200)
        self.logger_info(f"下载内容: {{rsp}}")
        content = rsp["content"]
        file_name = f"template_for_uploading_departments_{{time.strftime('%Y%m%d_%H%M%S')}}.xlsx"
        self.write_binary_to_excel(binary_data=content, filename=file_name)
        time.sleep(5)

        self.start_step("上传部门")
        new_cookie = f"{{session_token}};{{set_cookie}}"
        current_file_path = os.path.abspath(__file__)
        dir_path = os.path.dirname(current_file_path)
        self.file_path = f"{{dir_path}}/{{file_name}}"
        self.logger_info(f"文件路径: {{self.file_path}}")
        # TODO，接口调用
        # 调用部门上传接口 - 超管正常上传
        rsp = self.super_user.import_departments_by_excel(
            cookie=new_cookie, 
            file_path=self.file_path,
            check_code=200
        )
        self.logger_info(f"超管部门上传接口响应: {{rsp}}")
        task_id = rsp["content"]["task_id"]
        self.logger_info(f"上传任务ID: {{task_id}}")

        self.start_step("查询上传状态")
        rsp = self.super_user.get_status_of_importing_task(task_id=task_id)
        self.logger_info(f"上传状态查询: {{rsp}}")
        status = rsp["content"]["status"]
        self.logger_info(f"当前状态: {{status}}")
        retry_count = 0
        while status != 1 and retry_count < 3:
            retry_count += 1
            rsp = self.super_user.get_status_of_importing_task(task_id=task_id)
            self.logger_info(f"上传状态查询: {{rsp}}")
            status = rsp["content"]["status"]
            self.logger_info(f"当前状态: {{status}}")
            time.sleep(3)

        self.logger_info(f"文件路径: {{self.file_path}}")
        # TODO，接口调用 - 角色越权测试
        # 普通用户尝试上传部门，预期返回403权限不足
        rsp = self.other_user.import_departments_by_excel(
            cookie=new_cookie, 
            file_path=self.file_path, 
            check_code=403
        )
        self.logger_info(f"普通用户部门上传接口响应: {{rsp}}")
        self.assert_equal("普通用户尝试上传部门应返回403权限不足", 
                         rsp["status_code"] == 403)

    def post_test(self):
        if self.department_id != "":
            self.start_step(f"删除部门部门{{self.department_id}}")
            rsp = self.super_user.delete_department_api(headers=self.super_user.u_openapi_header,
                                                        department_id=self.department_id)
            self.log_info(f"删除部门部门{{self.department_id}}【{{rsp}}】")

        self.delete_file_if_exists(file_path=self.file_path)


if __name__ == '__main__':
    {test_case_name}01Test().debug_run()
    {test_case_name}02Test().debug_run()
    {test_case_name}03Test().debug_run()
    pass
```

## 模板变量说明

- `{current_time}`: 当前时间，格式为 YYYY-MM-DD HH:MM:SS
- `{user_name}`: 用户名称
- `{test_case_name}`: 测试用例名称
- `{test_owner}`: 测试用例负责人
- `{desc_case}`: 测试用例描述

## 接口调用说明

在模板中的 `# TODO，接口调用` 位置，已经添加了具体的接口调用逻辑：

1. **Test01**: 正常场景，上传包含根部门的部门数据
   - 调用 `import_departments_by_excel` 接口上传部门Excel文件
   - 调用 `get_status_of_importing_task` 接口查询上传状态

2. **Test02**: 上传部门数据
   - 调用 `import_departments_by_excel` 接口上传部门Excel文件
   - 调用 `get_status_of_importing_task` 接口查询上传状态

3. **Test03**: 角色越权测试，验证普通用户无法执行部门上传操作
   - 超管正常调用 `import_departments_by_excel` 接口上传部门
   - 普通用户尝试调用 `import_departments_by_excel` 接口，预期返回403权限不足

## 使用说明

1. 复制此模板内容
2. 替换模板变量为实际值
3. 在 `# TODO，接口调用` 位置已经添加了具体的接口调用逻辑
4. 保存为对应的测试用例文件
5. 执行测试用例验证功能

## 部门上传场景用例调用说明

当需要生成部门上传场景用例时，调用此模板：

```python
# 在测试用例生成脚本中调用此模板
from skills.interface-op-skills.assets import import_departments_template

# 使用模板生成部门上传用例
test_case_content = import_departments_template.generate_test_case(
    test_case_name="ImportDepartmentsOP",
    test_owner="测试工程师",
    current_time="2024-01-01 10:00:00",
    user_name="developer"
)

# 保存生成的用例文件
with open("ImportDepartmentsOP01Test.py", "w") as f:
    f.write(test_case_content)
```

此模板提供了完整的部门上传流程测试，包括正常场景和越权测试场景。