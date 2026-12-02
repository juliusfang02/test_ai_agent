---
title: "目标系统 业务术语词典（主索引）"
version: "3.0.0"
last_updated: "2026-03-30"
authors:
  - "目标系统 测试团队"
domain: "目标系统"
language: "zh-CN"
doc_type: "glossary_index"
tags:
  - targetsys
  - 术语词典
  - 业务概念
  - 测试知识库
  - 个人账户
  - 账号体系
  - Token
  - 登录
  - 文档
  - 智能助手
  - 企业注册
  - License
  - 认证源
  - 通讯录
scope:
  - 需求分析
  - 测试用例生成
  - 接口影响范围分析
  - 越权场景识别
  - 术语查询
sub_files:
  - path: "generic-api-test-agent/knowledge/glossary_core_entities.md"
    title: "核心实体与操作术语"
    chapters: [一~五]
    keywords: [个人账户, 账号, 企业, 部门, 角色, 用户组, person_id, account_id, 提炼, 绑定, 换绑, 解绑, 注销, 激活, union_id, open_id]
  - path: "generic-api-test-agent/knowledge/glossary_token_auth.md"
    title: "Token 体系与认证安全术语"
    chapters: [一~四]
    keywords: [access_token, u-token, t-token, a-token, p-token, state_token, JWT, MFA, IDP, LDAP, SAML, SSO, 验证码, 防水墙, OAuth]
  - path: "generic-api-test-agent/knowledge/glossary_interface.md"
    title: "接口体系术语"
    chapters: [一~六]
    keywords: [OpenAPI, CGI, 内部接口, 越权, 接口路径, 北极星, polaris]
  - path: "generic-api-test-agent/knowledge/glossary_enterprise.md"
    title: "企业注册、License、通讯录、部门邀请、企业认证与注销术语"
    chapters: [一~八]
    keywords: [企业注册, 开通应用, registration_code, app_type, License, 通讯录, 隐藏规则, 部门邀请, 审批, 企业认证, certification, 企业注销, dismiss]
  - path: "generic-api-test-agent/knowledge/glossary_test_spec.md"
    title: "测试规范与场景分类术语"
    chapters: [一~七]
    keywords: [测试账号, 测试数据, UI交互, 置灰, 倒计时, 区号, 越权场景, 需求描述, PRD]
  - path: "generic-api-test-agent/knowledge/glossary_login.md"
    title: "登录体系术语"
    chapters: [一~十四]
    keywords: [登录, verificationSessionId, state_token, next.type, handshakeId, credential, reset_token, JWT免登, IDP, 握手, 企业密码]
  - path: "generic-api-test-agent/knowledge/glossary_doc.md"
    title: "文档（Doc）B端/C端体系术语"
    chapters: [一~十六]
    keywords: [文档, DocClient, doc-c, social_type, source_ext_id, client_id, is_client_id_of_c, auth_code, session_token]
  - path: "generic-api-test-agent/knowledge/glossary_assistant_app.md"
    title: "智能助手（YuanBao）体系术语"
    chapters: [一~十六]
    keywords: [智能助手, YuanBaoClient, assistant_app-biz, Team, account_uid, state_token, session_code, dismiss_team, join_team, MFA]
related_files:
  - path: "generic-api-test-agent/knowledge/contents_index.md"
    desc: "知识库目录索引"
  - path: "generic-api-test-agent/skills/analyze-prd/references/project_glossary.md"
    desc: "PRD 分析技能引用的术语副本"
rag_hints:
  chunk_strategy: "本文件为索引入口，RAG 检索时优先路由到对应专题文件"
  routing_rules:
    - query_contains: [个人账户, 账号, 企业, 部门, 提炼, 绑定, 换绑, 解绑, 注销, 激活, person_id, account_id, union_id]
      route_to: "glossary_core_entities.md"
    - query_contains: [Token, a-token, t-token, u-token, p-token, state_token, JWT, OAuth, SSO, IDP, 防水墙, 验证码]
      route_to: "glossary_token_auth.md"
    - query_contains: [接口, OpenAPI, CGI, 北极星, 接口路径, 鉴权, request_domain]
      route_to: "glossary_interface.md"
    - query_contains: [企业注册, 注册码, License, 通讯录, 隐藏规则, 部门邀请, 审批, app_type, 企业认证, certification, 企业注销, dismiss]
      route_to: "glossary_enterprise.md"
    - query_contains: [测试账号, 测试数据, 置灰, 倒计时, 区号, 越权场景, PRD, 需求描述]
      route_to: "glossary_test_spec.md"
    - query_contains: [登录, verificationSessionId, handshakeId, credential, reset_token, JWT免登, 握手, 企业密码]
      route_to: "glossary_login.md"
    - query_contains: [文档, DocClient, doc-c, social_type, source_ext_id, is_client_id_of_c]
      route_to: "glossary_doc.md"
    - query_contains: [智能助手, YuanBaoClient, assistant_app-biz, Team, session_code, dismiss_team, join_team]
      route_to: "glossary_assistant_app.md"
  disambiguation:
    - term: "state_token"
      contexts:
        - domain: "通用/Token体系"
          meaning: "短信验证码验证后的临时令牌"
          file: "glossary_token_auth.md"
        - domain: "登录体系"
          meaning: "登录流程中短信验证码验证后的临时令牌，用于后续选择企业等操作"
          file: "glossary_login.md"
        - domain: "智能助手体系"
          meaning: "授权流程中的临时状态令牌，由 get_team_authorize_uri/get_team_authorize 返回"
          file: "glossary_assistant_app.md"
    - term: "auth_code"
      contexts:
        - domain: "文档体系"
          meaning: "B 端授权码免登场景中生成的一次性授权码"
          file: "glossary_doc.md"
        - domain: "智能助手体系"
          meaning: "智能助手生成的授权码，用于跳转 目标系统 页面触发 MFA 验证"
          file: "glossary_assistant_app.md"
  update_policy: "新增业务模块时，在 sub_files 中添加对应专题文件，并更新 routing_rules"
---

# 目标系统 业务术语词典（主索引）

> **用途**：本文件是 目标系统 术语词典的**主索引**，提供各专题文件的导航入口。
> RAG 检索时，请根据查询内容路由到对应的专题文件获取详细术语定义。
>
> **存放位置**：`generic-api-test-agent/knowledge/project_glossary.md`
>
> **使用规则**：遇到不确定的术语，必须先查阅本词典（或对应专题文件）。

---

## 专题文件导航

| 专题文件 | 覆盖内容 | 核心关键词 |
|---------|---------|----------|
| [核心实体与操作术语](glossary_core_entities.md) | 个人账户、账号、企业、部门、角色、用户组；提炼、绑定、换绑、解绑、注销、激活 | `person_id`, `account_id`, `union_id`, `corp_id` |
| [Token 体系与认证安全术语](glossary_token_auth.md) | a/t/u/p-token、state_token、JWT、OAuth、SSO、IDP、防水墙、短信验证码 | `a-token`, `u-token`, `state_token`, `JWT` |
| [接口体系术语](glossary_interface.md) | 接口类型与鉴权、业务模块映射、常见接口路径、北极星服务名 | `OpenAPI`, `CGI`, `request_domain`, `polaris` |
| [企业注册、License、通讯录、部门邀请、企业认证与注销术语](glossary_enterprise.md) | 企业注册流程、注册码、app_type 枚举、License、应用可见性、通讯录隐藏规则、部门邀请、企业认证、企业注销 | `registration_code`, `app_type`, `License`, `hide_rule`, `certification`, `dismiss` |
| [测试规范与场景分类术语](glossary_test_spec.md) | 测试账号类型、UI 交互术语、测试场景分类（10大类）、需求描述模式 | `get_account`, `置灰`, `倒计时`, `越权` |
| [登录体系术语](glossary_login.md) | 登录方式、verificationSessionId、next.type、握手激活、JWT 免登、IDP、企业密码 | `verificationSessionId`, `handshakeId`, `LOGIN_SUCCESS` |
| [文档（Doc）B端/C端体系术语](glossary_doc.md) | DocClient、client_id 判断、C端/B端登录流程、握手、授权码免登、换绑手机号 | `DocClient`, `doc-c`, `social_type`, `source_ext_id` |
| [智能助手（YuanBao）体系术语](glossary_assistant_app.md) | YuanBaoClient、团队创建/加入/解散、Token 体系、MFA 验证、越权场景 | `YuanBaoClient`, `session_code`, `dismiss_team` |

---

## 跨域同名术语消歧

> ⚠️ 以下术语在不同业务域中含义不同，查询时需结合上下文判断：

### state_token

| 业务域 | 含义 | 详见 |
|--------|------|------|
| 通用/Token体系 | 短信验证码验证后的临时令牌 | [glossary_token_auth.md](glossary_token_auth.md) |
| 登录体系 | 登录流程中短信验证码验证后的临时令牌，用于后续选择企业等操作 | [glossary_login.md](glossary_login.md) |
| 智能助手体系 | 授权流程中的临时状态令牌，由 `get_team_authorize_uri`/`get_team_authorize` 返回 | [glossary_assistant_app.md](glossary_assistant_app.md) |

### auth_code

| 业务域 | 含义 | 详见 |
|--------|------|------|
| 文档体系 | B 端授权码免登场景中生成的一次性授权码 | [glossary_doc.md](glossary_doc.md) |
| 智能助手体系 | 智能助手生成的授权码，用于跳转 目标系统 页面触发 MFA 验证 | [glossary_assistant_app.md](glossary_assistant_app.md) |

---

*最后更新时间：2026-03-30*
