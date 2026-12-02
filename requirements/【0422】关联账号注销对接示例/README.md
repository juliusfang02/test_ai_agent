# 【0422】关联账号注销对接示例

## 📁 目录结构

```
【0422】关联账号注销对接示例/
├── 关联账号注销对接示例.pdf          # 产品需求文档
├── 腾讯云关联账号注销对接+—+技术设计方案.pdf  # 技术设计方案
├── README.md                               # 本文件（索引）
│
├── 拨测用例/                                # 接口自动化拨测用例（Python）
│   ├── get_account_app_detail_cancel_degrade_v3.py      # 查询应用详情-注销降级场景
│   └── get_shadow_account_sso_link_use_open_uin_v3.py   # 关联账号SSO链接-使用open_uin
│
├── 功能用例/                                # 功能测试用例（待补充）
│   └── （待生成）
│
└── 其他产物/                                # 过程产物和报告
    ├── requirements-analysis.md             # 需求分析报告
    ├── shadow_account_cancel.feature        # Gherkin 测试场景设计
    ├── template-inference-report.md         # 模板推理报告
    ├── debug-errors.md                      # 调试错误记录
    ├── local-debug-sop.md                   # 本地调试 SOP
    └── test-summary.html                    # 📊 测试总结报告（浏览器打开）
```

## 📋 产物说明

### 拨测用例（2个）
接口自动化测试脚本，可直接用于 QTA 拨测执行：
| 文件 | 接口 | 说明 |
|------|------|------|
| `get_account_app_detail_cancel_degrade_v3.py` | 查询应用详情 | 注销降级场景的拨测用例 |
| `get_shadow_account_sso_link_use_open_uin_v3.py` | 关联账号SSO链接 | 使用open_uin获取SSO链接 |

### 功能用例
手工测试用例文档，待后续需求分析后生成。

### 其他产物（6个）
| 文件 | 说明 |
|------|------|
| `requirements-analysis.md` | 需求分析报告，梳理接口和测试点 |
| `shadow_account_cancel.feature` | Gherkin 格式测试场景设计 |
| `template-inference-report.md` | 模板推理过程记录 |
| `debug-errors.md` | 调试过程中的错误记录 |
| `local-debug-sop.md` | 本地调试操作手册 |
| `test-summary.html` | 测试执行总结报告（HTML，浏览器查看） |
