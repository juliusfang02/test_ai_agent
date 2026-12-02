---
module: deals
description: 商机管理
interface_count: 2
generated_at: 2026-12-02
---

# deals 术语集

| 术语（功能描述） | 接口方法名 | HTTP 方法 | 接口路径 | 来源文件 | 说明 |
|---|---|---|---|---|---|
| 创建商机 | create_deal_v1 | POST | /api/v1/deals | deals/create_deal.py | 正常创建 |
| 更新商机阶段 | update_deal_stage_v1 | PATCH | /api/v1/deals/{deal_id} | deals/update_deal_stage.py | 变更销售阶段 |
