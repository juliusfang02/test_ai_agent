#!/usr/bin/env python3
"""校验业务内容包 adapter.yaml 是否符合框架契约。

用法:
    python3 validate_adapter.py --adapter <adapter.yaml 路径>

校验项:
    1. adapter.yaml 可解析且 schema_version 受支持
    2. 声明引用的规则文件（inference/expected-status/auth/env/quality-gates）存在
    3. glossary 模块清单中的术语表文件存在，且列名符合契约
    4. 推理规则引用的模板文件存在
    5. credentials_required 每一项都有 key 与 description
    6. extensions / hooks 声明的实现文件存在
"""

import argparse
import os
import sys

try:
    import yaml
except ImportError:
    print("缺少 PyYAML，请先执行: pip install pyyaml")
    sys.exit(2)


GLOSSARY_COLUMNS = [
    "术语（功能描述）",
    "接口方法名",
    "HTTP 方法",
    "接口路径",
    "来源文件",
    "说明",
]

SUPPORTED_SCHEMA = ["1.0"]

_errors = []
_warnings = []


def _err(msg):
    _errors.append(msg)


def _warn(msg):
    _warnings.append(msg)


def _resolve(base_dir, rel):
    if not rel:
        return None
    p = os.path.join(base_dir, rel)
    return p if os.path.exists(p) else None


def check_glossary_header(base_dir, module):
    f = _resolve(base_dir, f"glossary/{module}.md")
    if f is None:
        _err(f"术语表缺失: glossary/{module}.md")
        return
    with open(f, encoding="utf-8") as fh:
        content = fh.read()
    missing = [c for c in GLOSSARY_COLUMNS if c not in content]
    if missing:
        _err(f"术语表 {module}.md 缺少列: {', '.join(missing)}")
    else:
        print(f"  [ok] 术语表 glossary/{module}.md 列名合规")


def validate(adapter_path):
    base_dir = os.path.dirname(os.path.abspath(adapter_path))
    print(f"校验内容包: {base_dir}")

    if not os.path.exists(adapter_path):
        print(f"错误: 找不到 {adapter_path}")
        return 2

    with open(adapter_path, encoding="utf-8") as fh:
        data = yaml.safe_load(fh)

    if not isinstance(data, dict):
        _err("adapter.yaml 顶层必须是映射")
        _finish()
        return 1

    sv = data.get("schema_version")
    if sv not in SUPPORTED_SCHEMA:
        _err(f"不支持的 schema_version: {sv}（支持 {SUPPORTED_SCHEMA}）")
    else:
        print(f"  [ok] schema_version={sv}")

    adapter = data.get("adapter") or {}
    if not adapter.get("name"):
        _err("adapter.name 缺失")
    else:
        print(f"  [ok] adapter.name={adapter['name']}")

    assets = data.get("assets") or {}
    rules = data.get("rules") or {}

    # 规则文件存在性
    for key in ("inference_rules", "expected_status", "auth_config",
                "env_config", "quality_gates"):
        rel = rules.get(key)
        if rel and _resolve(base_dir, rel) is None:
            _err(f"规则文件缺失: {rel}")
        elif rel:
            print(f"  [ok] 规则文件 {rel} 存在")

    # 术语表
    for module in data.get("glossary", {}).get("modules", []):
        check_glossary_header(base_dir, module)

    # 推理规则引用模板存在性
    inf_rel = rules.get("inference_rules")
    if inf_rel:
        inf_path = _resolve(base_dir, inf_rel)
        if inf_path:
            with open(inf_path, encoding="utf-8") as fh:
                inf = yaml.safe_load(fh)
            for r in (inf or {}).get("rules", []):
                tpl = r.get("template")
                if tpl and _resolve(base_dir, tpl) is None:
                    _err(f"推理规则 {r.get('rule_id')} 引用模板缺失: {tpl}")
            print("  [ok] 推理规则模板引用检查完成")

    # 凭据声明
    creds = data.get("credentials_required", [])
    for c in creds:
        if not isinstance(c, dict) or not c.get("key") or not c.get("description"):
            _err(f"凭据项格式错误: {c}")
    if creds:
        print(f"  [ok] 凭据声明 {len(creds)} 项")

    # 扩展点/钩子实现文件存在性
    for section in ("extensions", "hooks"):
        for name, impl in (data.get(section) or {}).items():
            if _resolve(base_dir, impl) is None:
                _err(f"{section}.{name} 实现文件缺失: {impl}")

    _finish()
    return 1 if _errors else 0


def _finish():
    print("-" * 50)
    if _errors:
        print(f"失败: {len(_errors)} 个错误")
        for e in _errors:
            print(f"  [x] {e}")
    if _warnings:
        for w in _warnings:
            print(f"  [!] {w}")
    if not _errors:
        print("校验通过 ✓")
    elif not _errors:
        print("校验通过 ✓")


def main():
    p = argparse.ArgumentParser(description="校验业务内容包 adapter.yaml")
    p.add_argument("--adapter", required=True, help="adapter.yaml 路径")
    args = p.parse_args()
    sys.exit(validate(args.adapter))


if __name__ == "__main__":
    main()
