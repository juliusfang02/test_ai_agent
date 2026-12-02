# 上传用户场景用例模板

## 模板说明

本模板基于 `UploadUsersByExcel01Test` 场景用例，适用于需要上传用户Excel文件的接口测试场景。

## 适用场景

- 上传用户Excel文件相关接口的测试
- 需要完整的用户上传流程（创建用户 → 下载Excel → 上传Excel → 查询状态）
- 涉及COS token和文件上传的场景
- 越权测试（租户越权、角色越权、无COS上传鉴权）

## 模板结构

### 基础类 UploadUsersBase

```python
class UploadUsersBase(ApiTestCaseBase):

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
```

### 场景用例类模板

```python
class {{InterfaceName}}UploadUsers01Test(UploadUsersBase):
    """
    {{接口功能描述}} - 正常场景
    """

    owner = "guoli"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.High
    status = ApiTestCaseBase.EnumStatus.Ready
    tags = "overpermission"

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""

    parent_id = ""
    file_path = ""
    new_mobile = ""
    new_user_name = ""
    new_union_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.new_mobile = rand_phone_num_for_doc()

        self.start_step("获取租户根部门")
        rsp = self.super_user.get_root_unit_id_api()
        self.parent_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取租户{self.account_id}的根部门{self.parent_id}")

        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        self.start_step("在新部门下创建用户")
        params = {
            "name": self.new_user_name,
            "mobile": f"+86 {self.new_mobile}",
            "unitIds": [self.parent_id],
            "aliasId": alias_id
        }
        rsp = self.super_user.create_user_v2(**params, check_code=200)
        self.new_union_id = rsp["content"]["unionId"]
        self.sleep(5)

    def run_test(self):
        self.start_step("获取cos token")
        rsp = self.super_user.get_cos_token()
        set_cookie = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"cos token: {set_cookie}")

        cur_cookie = self.super_user.cookie
        cur_cookie_str_list = cur_cookie.split(";", -1)
        session_token = ""
        for cookie_item in cur_cookie_str_list:
            if 'session_token' in cookie_item:
                session_token = cookie_item
                break

        self.logger_info(f"session_token: {session_token}")
        new_cookie = f"{session_token};{set_cookie}"

        self.start_step("下载用户excel")
        params = {
            "union_ids": [self.new_union_id]
        }
        rsp = self.super_user.download_users_v2(cookie=new_cookie, **params)
        self.logger_info(f"download users: {rsp}")
        download_url = rsp["content"]["download_url"]
        self.start_step("获取下载文件内容")
        rsp = self.super_user.go_redirect_url(redirect_url=download_url, check_code=200)
        self.logger_info(f"下载内容: {rsp}")
        content = rsp["content"]
        file_name = f"template_for_uploading_users_{time.strftime('%Y%m%d_%H%M%S')}.xlsx"
        self.write_binary_to_excel(binary_data=content, filename=file_name)
        time.sleep(5)

        self.start_step("上传用户")
        new_cookie = f"{session_token};{set_cookie}"
        current_file_path = os.path.abspath(__file__)
        dir_path = os.path.dirname(current_file_path)
        self.file_path = f"{dir_path}/{file_name}"
        self.logger_info(f"文件路径: {self.file_path}")
        rsp = self.super_user.upload_users_by_excel(cookie=new_cookie, file_path=self.file_path)
        self.logger_info(f"上传用户: {rsp}")
        task_id = rsp["content"]["task_id"]
        self.logger_info(f"task_id: {task_id}")

        self.start_step("查询上传状态")
        rsp = self.super_user.get_status_of_uploading_task(task_id=task_id)
        self.logger_info(f"upload status: {rsp}")
        status = rsp["content"]["status"]
        self.logger_info(f"status: {status}")
        retry_count = 0
        while status != "succeed" and retry_count < 3:
            retry_count += 1
            rsp = self.super_user.get_status_of_uploading_task(task_id=task_id)
            self.logger_info(f"upload status: {rsp}")
            status = rsp["content"]["status"]
            self.logger_info(f"status: {status}")
            time.sleep(3)
        
        # TODO, 接口调用

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_v2(union_id=self.new_union_id)
            self.log_info(f"删除用户{self.new_union_id}结果{rsp}")
        self.delete_file_if_exists(file_path=self.file_path)
        pass
```

### 租户越权测试用例模板

```python
class {{InterfaceName}}UploadUsers02Test(UploadUsersBase):
    """
    {{接口功能描述}} - 租户越权
    """

    owner = "guoli"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.High
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""

    other_super_acc, other_super_user = [None] * 2
    other_account_id = ""
    other_admin_user_id = ""

    parent_id = ""
    file_path = ""
    new_user_name = ""
    new_union_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取超管账号并实例化")
        self.other_super_acc = self.get_account_new(group_name="tenant_b", role=1)
        self.other_super_user = ApiClientBase(acc=self.other_super_acc, app="doc", auth_type=cur_auth_type)
        self.other_account_id = self.other_super_acc[2]
        self.other_admin_user_id = self.other_super_acc[3]

        self.start_step("获取租户根部门")
        rsp = self.super_user.get_root_unit_id_api()
        self.parent_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取租户{self.account_id}的根部门{self.parent_id}")

        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        self.start_step("在新部门下创建用户")
        params = {
            "name": self.new_user_name,
            "username": self.new_user_name,
            "unitIds": [self.parent_id],
            "aliasId": alias_id
        }
        rsp = self.super_user.create_user_v2(**params, check_code=200)
        self.new_union_id = rsp["content"]["unionId"]
        self.sleep(5)

    def run_test(self):
        self.start_step("获取cos token")
        rsp = self.other_super_user.get_cos_token()
        set_cookie = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"cos token: {set_cookie}")

        cur_cookie = self.other_super_user.cookie
        cur_cookie_str_list = cur_cookie.split(";", -1)
        session_token = ""
        for cookie_item in cur_cookie_str_list:
            if 'session_token' in cookie_item:
                session_token = cookie_item
                break

        self.logger_info(f"session_token: {session_token}")
        new_cookie = f"{session_token};{set_cookie}"

        self.start_step("下载用户excel")
        params = {
            "union_ids": [self.new_union_id]
        }
        rsp = self.super_user.download_users_v2(cookie=new_cookie, **params)
        self.logger_info(f"download users: {rsp}")
        download_url = rsp["content"]["download_url"]
        self.start_step("获取下载文件内容")
        rsp = self.super_user.go_redirect_url(redirect_url=download_url, check_code=200)
        self.logger_info(f"下载内容: {rsp}")
        content = rsp["content"]
        file_name = f"template_for_uploading_users_{time.strftime('%Y%m%d_%H%M%S')}.xlsx"
        self.write_binary_to_excel(binary_data=content, filename=file_name)
        time.sleep(5)

        self.start_step("上传用户")
        new_cookie = f"{session_token};{set_cookie}"
        current_file_path = os.path.abspath(__file__)
        dir_path = os.path.dirname(current_file_path)
        self.file_path = f"{dir_path}/{file_name}"
        self.logger_info(f"文件路径: {self.file_path}")
        rsp = self.other_super_user.upload_users_by_excel(cookie=new_cookie, file_path=self.file_path)
        self.logger_info(f"上传用户: {rsp}")
        task_id = rsp["content"]["task_id"]
        self.logger_info(f"task_id: {task_id}")

        self.start_step("查询上传状态")
        rsp = self.super_user.get_status_of_uploading_task(task_id=task_id)
        self.logger_info(f"upload status: {rsp}")
        status = rsp["content"]["status"]
        self.logger_info(f"status: {status}")
        retry_count = 0
        while status != "succeed" and retry_count < 3:
            retry_count += 1
            rsp = self.super_user.get_status_of_uploading_task(task_id=task_id)
            self.logger_info(f"upload status: {rsp}")
            status = rsp["content"]["status"]
            self.logger_info(f"status: {status}")
            time.sleep(3)

        # TODO, 接口调用

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_v2(union_id=self.new_union_id)
            self.log_info(f"删除用户{self.new_union_id}结果{rsp}")
        self.delete_file_if_exists(file_path=self.file_path)
        pass
```

### 角色越权测试用例模板

```python
class {{InterfaceName}}UploadUsers03Test(UploadUsersBase):
    """
    {{接口功能描述}} - 角色越权
    """

    owner = "guoli"
    timeout = 10
    priority = ApiTestCaseBase.EnumPriority.High
    status = ApiTestCaseBase.EnumStatus.Ready

    super_acc, super_user = [None] * 2
    account_id = ""
    admin_user_id = ""

    other_super_acc, other_super_user = [None] * 2
    other_account_id = ""
    other_admin_user_id = ""

    parent_id = ""
    file_path = ""
    new_user_name = ""
    new_union_id = ""

    def pre_test(self):
        self.start_step("获取超管账号并实例化")
        self.super_acc = self.get_account_new(group_name="doc", role=1)
        cur_auth_type = ["cgi", "openapi", "u-openapi"]
        self.super_user = ApiClientBase(acc=self.super_acc, app="doc", auth_type=cur_auth_type)
        self.account_id = self.super_acc[2]
        self.admin_user_id = self.super_acc[3]

        self.start_step("获取超管账号并实例化")
        self.other_super_acc = self.get_account_new(group_name="doc", role=0)
        self.other_super_user = ApiClientBase(acc=self.other_super_acc, app="doc", auth_type=cur_auth_type)
        self.other_account_id = self.other_super_acc[2]
        self.other_admin_user_id = self.other_super_acc[3]

        self.start_step("获取租户根部门")
        rsp = self.super_user.get_root_unit_id_api()
        self.parent_id = rsp["content"]["data"]["department"]["department_id"]
        self.log_info(f"获取租户{self.account_id}的根部门{self.parent_id}")

        self.new_user_name = f"{self.__class__.__name__}_{generate_random_string(5)}"
        alias_id = generate_random_string(10)
        self.start_step("在新部门下创建用户")
        params = {
            "name": self.new_user_name,
            "username": self.new_user_name,
            "unitIds": [self.parent_id],
            "aliasId": alias_id
        }
        rsp = self.super_user.create_user_v2(**params, check_code=200)
        self.new_union_id = rsp["content"]["unionId"]
        self.sleep(5)

    def run_test(self):
        self.start_step("获取cos token")
        rsp = self.super_user.get_cos_token()
        set_cookie = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"cos token: {set_cookie}")

        cur_cookie = self.super_user.cookie
        cur_cookie_str_list = cur_cookie.split(";", -1)
        session_token = ""
        for cookie_item in cur_cookie_str_list:
            if 'session_token' in cookie_item:
                session_token = cookie_item
                break

        self.logger_info(f"session_token: {session_token}")
        new_cookie = f"{session_token};{set_cookie}"

        self.start_step("下载用户excel")
        params = {
            "union_ids": [self.new_union_id]
        }
        rsp = self.super_user.download_users_v2(cookie=new_cookie, **params)
        self.logger_info(f"download users: {rsp}")
        download_url = rsp["content"]["download_url"]
        self.start_step("获取下载文件内容")
        rsp = self.super_user.go_redirect_url(redirect_url=download_url, check_code=200)
        self.logger_info(f"下载内容: {rsp}")
        content = rsp["content"]
        file_name = f"template_for_uploading_users_{time.strftime('%Y%m%d_%H%M%S')}.xlsx"
        self.write_binary_to_excel(binary_data=content, filename=file_name)
        time.sleep(5)

        self.start_step("获取cos token")
        rsp = self.other_super_user.get_cos_token()
        other_set_cookie = rsp["headers"]["Set-Cookie"]
        self.logger_info(f"cos token: {other_set_cookie}")

        cur_other_cookie = self.other_super_user.cookie
        cur_other_cookie_str_list = cur_other_cookie.split(";", -1)
        other_session_token = ""
        for cookie_item in cur_other_cookie_str_list:
            if 'session_token' in cookie_item:
                other_session_token = cookie_item
                break

        self.logger_info(f"other_session_token: {other_session_token}")
        other_new_cookie = f"{other_session_token};{other_set_cookie}"

        self.start_step("上传用户")
        current_file_path = os.path.abspath(__file__)
        dir_path = os.path.dirname(current_file_path)
        self.file_path = f"{dir_path}/{file_name}"
        self.logger_info(f"文件路径: {self.file_path}")
        rsp = self.other_super_user.upload_users_by_excel(cookie=other_new_cookie, file_path=self.file_path)
        self.logger_info(f"上传用户: {rsp}")
        task_id = rsp["content"]["task_id"]
        self.logger_info(f"task_id: {task_id}")

        self.start_step("查询上传状态")
        rsp = self.super_user.get_status_of_uploading_task(task_id=task_id)
        self.logger_info(f"upload status: {rsp}")
        status = rsp["content"]["status"]
        self.logger_info(f"status: {status}")
        retry_count = 0
        while status != "succeed" and retry_count < 3:
            retry_count += 1
            rsp = self.super_user.get_status_of_uploading_task(task_id=task_id)
            self.logger_info(f"upload status: {rsp}")
            status = rsp["content"]["status"]
            self.logger_info(f"status: {status}")
            time.sleep(3)

        # TODO, 接口调用

    def post_test(self):
        if self.new_union_id != "":
            self.start_step(f"删除用户{self.new_union_id}")
            rsp = self.super_user.delete_user_v2(union_id=self.new_union_id)
            self.log_info(f"删除用户{self.new_union_id}结果{rsp}")
        self.delete_file_if_exists(file_path=self.file_path)
        pass
```

## 关键要点

### 1. 基础类功能
- `write_binary_to_excel`: 将二进制数据写入Excel文件
- `delete_file_if_exists`: 清理测试产生的文件

### 2. 用例结构
- **pre_test**: 准备测试数据（创建用户、获取根部门等）
- **run_test**: 执行测试流程（获取cos token → 下载Excel → 上传Excel → 查询状态 → **# TODO, 接口调用**）
- **post_test**: 清理测试数据（删除用户、删除文件）

### 3. 越权测试场景
- **Test01**: 正常场景（超管正常操作）
- **Test02**: 租户越权（tenant_b租户访问doc租户的数据）
- **Test03**: 角色越权（普通成员执行管理员操作）

### 4. 认证方式
- 使用CGI + OpenAPI + U-OpenAPI多重认证
- 需要COS token进行文件上传鉴权

### 5. 关键步骤
1. 获取COS token
2. 从cookie中提取session_token
3. 下载用户Excel模板
4. 将二进制内容写入本地Excel文件
5. 上传Excel文件
6. 轮询查询上传任务状态
7. **在 `# TODO, 接口调用` 处添加具体的接口测试逻辑**

### 6. 注意事项
- 文件名包含时间戳，避免冲突
- 上传和查询使用不同的用户，测试越权场景
- post_test必须清理文件，避免垃圾文件堆积
- Excel文件保存在测试用例同目录下
- 支持retry机制，最多重试3次

## 使用示例

```python
# 导入必需的模块
import os
import time
from libs.function.tools import generate_random_string, rand_phone_num_for_doc
from libs.interfaces.api_base import ApiClientBase
from libs.interfaces.api_base import ApiTestCaseBase

# 继承UploadUsersBase基类
class YourInterfaceUploadUsers01Test(UploadUsersBase):
    """
    你的接口功能描述 - 正常场景
    """
    # ... 实现具体逻辑
    
    def run_test(self):
        # ... 上传用户流程
        
        # TODO, 接口调用
        # 在这里添加你的具体接口调用逻辑
        self.start_step("调用具体接口")
        rsp = self.super_user.your_interface_method(...)
        self.logger_info(f"接口响应: {rsp}")
```
