#!/usr/bin/env python3
"""一键生成新的业务内容包骨架。

用法:
    python3 scaffold_adapter.py --name <business-name> --output <目标父目录>

产物: <目标父目录>/<business-name>/ 下的完整内容包骨架（含 adapter.yaml 与空资产目录）。
"""

import argparse
import os

TEMPLATE = '''\
schema_version: "1.0"

adapter:
  name: {name}
  version: 1.0.0
  framework_version: ">=1.0"
  description: {name} 系统接口自动化测试内容包

assets:
  glossary_dir: glossary/
  templates_dir: templates/
  interface_catalog_dir: interface-catalog/
  prompts_dir: prompts/
  docs_dir: docs/
  extensions_dir: extensions/

glossary:
  modules: []

rules:
  inference_rules: inference-rules.yaml
  expected_status: expected-status.yaml
  auth_config: auth-config.yaml
  env_config: env-config.yaml
  quality_gates: quality-gates.yaml

credentials_required: []

extensions: {{}}

hooks: {{}}
'''

EXPECTED_STATUS = '''\
expected_status:
  success: 200
  unauthenticated: 401
  invalid_token: 401
  cross_tenant: [400, 403]
  insufficient_role: 403
  unauthorized_client: [400, 403]
'''

INFERENCE_RULES = '''\
rules:
  - rule_id: R_FALLBACK
    match:
    template: templates/default_template.md
'''

AUTH_CONFIG = '''\
auth:
  base_class: TestCaseBase
  owner: tester
  timeout: 60
  priority: P0
  status: Ready
  clients: []
  accounts: []
  token_types: []
'''

ENV_CONFIG = '''\
env:
  python: .venv/bin/python3
  python_version: "3.7"
  test_framework: behave
  dependencies: []
  index_urls: []
  command_template: "{python} -u {script} --workers {workers}"
  workers: 8
'''

QUALITY_GATES = '''\
quality_gates:
  functional_coverage:
    pass: 90
    soft_warn: 70
    hard_stop: 70
    p0_required: true
    hard_stop_message: "功能覆盖率低于 70%，停止执行"
  automation_coverage:
    pass: 95
    soft_warn: 80
    hard_stop: 80
  pass_rate:
    pass: 95
    soft_warn: 85
    hard_stop: 85
'''


def main():
    p = argparse.ArgumentParser(description="生成业务内容包骨架")
    p.add_argument("--name", required=True, help="业务系统英文名")
    p.add_argument("--output", required=True, help="目标父目录")
    args = p.parse_args()

    root = os.path.join(args.output, args.name)
    os.makedirs(root, exist_ok=True)

    dirs = ["glossary", "templates", "interface-catalog", "prompts", "docs", "extensions"]
    for d in dirs:
        os.makedirs(os.path.join(root, d), exist_ok=True)

    files = {
        "adapter.yaml": TEMPLATE.format(name=args.name),
        "inference-rules.yaml": INFERENCE_RULES,
        "expected-status.yaml": EXPECTED_STATUS,
        "auth-config.yaml": AUTH_CONFIG,
        "env-config.yaml": ENV_CONFIG,
        "quality-gates.yaml": QUALITY_GATES,
        "templates/default_template.md": "# 默认模板骨架\n\n（按 framework/docs/03-内容契约.md 填写）\n",
    }
    for rel, content in files.items():
        path = os.path.join(root, rel)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content)
        print(f"  写入 {rel}")

    print(f"\n内容包骨架已生成: {root}")
    print("下一步: 按 framework/docs/04-接入规范.md 填充内容，然后运行 validate_adapter.py 校验。")


if __name__ == "__main__":
    main()
