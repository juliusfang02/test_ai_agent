---
module: contacts
description: 联系人管理
interface_count: 3
generated_at: 2026-12-02
---

# contacts 术语集

| 术语（功能描述） | 接口方法名 | HTTP 方法 | 接口路径 | 来源文件 | 说明 |
|---|---|---|---|---|---|
| 创建联系人 | create_contact_v1 | POST | /api/v1/contacts | contacts/create_contact.py | 正常创建 |
| 查询联系人列表 | list_contacts_v1 | GET | /api/v1/contacts | contacts/list_contacts.py | 分页查询 |
| 删除联系人 | delete_contact_v1 | DELETE | /api/v1/contacts/{contact_id} | contacts/delete_contact.py | 软删除 |
