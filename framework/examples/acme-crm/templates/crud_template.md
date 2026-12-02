# 代码型场景模板：创建资源（骨架）

```python
# @Time   : {当前时间}
# @Author : {用户名}
# @File   : {文件名}

class {接口名称}Test({base_class}):
    owner = {owner}
    timeout = {timeout}
    priority = {priority}
    status = {status}

    def pre_test(self):
        self.client = {client_class}(group_name={group_name})

    def run_test(self):
        rsp = self.client.{接口方法名}({参数})
        self.assert_equal(rsp["code"], {expected_status}.success)

    def post_test(self):
        pass
```

## 变量替换说明

| 变量 | 来源 | 说明 |
|---|---|---|
| {当前时间} | 运行时 | 生成时间 |
| {用户名} | 运行时 | 当前用户 |
| {文件名} | 运行时 | 脚本文件名 |
| {接口名称} | glossary | 术语名 |
| {接口方法名} | glossary | 方法名 |
| {参数} | interface-catalog | 接口参数 |
| {base_class} | auth-config | 基类名 |
| {client_class} | auth-config | 客户端类名 |
| {group_name} | auth-config | 账号组 |
| {owner}/{timeout}/{priority}/{status} | auth-config | 用例属性 |
| {expected_status} | expected-status | 预期状态码 |
