# language: zh-CN
Feature: 腾讯云关联账号注销对接
  作为 目标系统 系统
  我需要在腾讯云关联账号注销后完成 目标系统 侧的注销后处理
  以便保持数据一致性并通知下游应用

  # ============================================================
  # F5：openapi-v2 SSO 接口扩展（use_open_uin 参数）
  # ============================================================

  @auto @F5 @positive
  Scenario: SSO接口-不传use_open_uin走原有逻辑
    Given 企业已通过关联账号开通应用
    And 调用 GetAppSso 接口不传 use_open_uin 参数
    When 发起 SSO 免登请求
    Then 接口返回使用企业 uin 的免登 URL
    And 返回码为 200

  @auto @F5 @positive
  Scenario: SSO接口-use_open_uin为false走原有逻辑
    Given 企业已通过关联账号开通应用
    And 调用 GetAppSso 接口传入 use_open_uin=false
    When 发起 SSO 免登请求
    Then 接口返回使用企业 uin 的免登 URL
    And 返回码为 200

  @auto @F5 @positive
  Scenario: SSO接口-use_open_uin为true且openUin匹配成功
    Given 企业已通过关联账号开通应用
    And 应用开通时的 openUin 是 targetsys 关联账号
    And openUin 与企业 uin 一致
    And 调用 GetAppSso 接口传入 use_open_uin=true
    When 发起 SSO 免登请求
    Then 免登成功，返回免登 URL
    And 返回码为 200

  @auto @F5 @negative
  Scenario: SSO接口-use_open_uin为true且openUin不匹配
    Given 企业已通过关联账号开通应用
    And 应用开通时的 openUin 与企业 uin 不一致
    And 调用 GetAppSso 接口传入 use_open_uin=true
    When 发起 SSO 免登请求
    Then 接口返回错误码

  @auto @F5 @negative
  Scenario: SSO接口-use_open_uin为true且当前应用uin非关联账号
    Given 应用开通时的 uin 不是 targetsys 关联账号
    And 调用 GetAppSso 接口传入 use_open_uin=true
    When 发起 SSO 免登请求
    Then 接口返回空

  @auto @F5 @negative
  Scenario: SSO接口-use_open_uin为true且查询openUin失败
    Given 查询 openUin 服务异常
    And 调用 GetAppSso 接口传入 use_open_uin=true
    When 发起 SSO 免登请求
    Then 接口返回服务错误

  # ============================================================
  # F5 越权测试
  # ============================================================

  @auto @F5 @OP01
  Scenario: SSO接口-越权OP01-使用同企业低权限账号调用
    Given 使用同企业低管理权限账号
    And 调用 GetAppSso 接口传入 use_open_uin=true
    When 发起 SSO 免登请求
    Then 越权校验通过或返回正确权限错误码

  @auto @F5 @OP02
  Scenario: SSO接口-越权OP02-跨租户调用
    Given 使用其他租户账号
    And 调用 GetAppSso 接口传入 use_open_uin=true
    When 发起 SSO 免登请求
    Then 返回租户越权错误码

  # ============================================================
  # F6：admin 已注销关联账号免登跳转降级
  # ============================================================

  @auto @F6 @positive
  Scenario: admin免登降级-uin不为空走正常逻辑
    Given 企业关联账号未注销（uin 不为空）
    When 调用 GetAccountAppDetail 接口
    Then 走正常免登逻辑，不做额外处理
    And 返回码为 200

  @auto @F6 @positive
  Scenario: admin免登降级-uin为空且有注销标记返回降级信息
    Given 企业关联账号已注销（uin 为空，tag 表有注销标记）
    When 调用 GetAccountAppDetail 接口
    Then 返回降级 URL 跳转到腾讯云账号页
    And 提示文案为"该腾讯云账号已注销，跳转后请使用其他账号登录"

  @auto @F6 @positive
  Scenario: admin免登降级-uin为空且无注销标记正常返回
    Given 企业 uin 为空但 tag 表无注销标记（非注销场景）
    When 调用 GetAccountAppDetail 接口
    Then 正常返回，不触发降级

  @auto @F6 @negative
  Scenario: admin免登降级-tag表查询失败不中断
    Given 企业 uin 为空
    And tag 表查询服务异常
    When 调用 GetAccountAppDetail 接口
    Then 只打日志不中断，不影响主流程
    And defer+recover 捕获异常

  @auto @F6 @negative
  Scenario: admin免登降级-AdminSettings为nil安全初始化
    Given AdminSettings 或 AdminConfig 为 nil
    When 调用 GetAccountAppDetail 接口
    Then 安全初始化，不 panic

  # ============================================================
  # F6 越权测试
  # ============================================================

  @auto @F6 @OP01
  Scenario: admin免登降级-越权OP01-使用同企业低权限账号调用
    Given 使用同企业低管理权限账号
    When 调用 GetAccountAppDetail 接口
    Then 越权校验通过或返回正确权限错误码

  @auto @F6 @OP02
  Scenario: admin免登降级-越权OP02-跨租户调用
    Given 使用其他租户账号
    When 调用 GetAccountAppDetail 接口
    Then 返回租户越权错误码

  # ============================================================
  # F1-F3：注销编排核心流程（内部 RPC，标记为 manual）
  # ============================================================

  @manual @F1
  Scenario: MQ消费-正常消费注销事件
    Given 腾讯云发送注销 MQ 消息
    When account-logic 消费消息
    Then 消息解析成功，提取 uin 字段正确

  @manual @F1
  Scenario: MQ消费-L1幂等去重
    Given 同一注销消息已处理过
    When 收到重复消息
    Then Redis SetNX 命中，跳过处理

  @manual @F1
  Scenario: MQ消费-L2数据兜底
    Given L1 Redis 过期后收到重复消息
    When BatchGetAccountByUinId 查询返回空
    Then 标记完成，不重复执行

  @manual @F2
  Scenario: 聚合事务-UnregisterAccountUin执行成功
    Given 查到关联企业
    When 执行 UnregisterAccountUin
    Then 删索引+置空uin+写tag标记全部成功

  @manual @F2
  Scenario: 聚合事务-事务失败回滚重试
    Given 执行 UnregisterAccountUin 过程中异常
    When 事务执行失败
    Then ROLLBACK → MQ 重试

  @manual @F3
  Scenario: IOA应用清理-正常清理
    Given 企业通过关联账号开通了IOA应用
    When 执行 CleanupAppInstanceByType
    Then IOA 应用被删除

  @manual @F3
  Scenario: IOA应用清理-企业无IOA应用
    Given 企业未通过关联账号开通IOA应用
    When 执行 CleanupAppInstanceByType
    Then 直接跳过，不报错

  @manual @F3
  Scenario: IOA应用清理-部分删除失败
    Given 企业有多个IOA应用
    When 部分应用删除失败
    Then 跳过失败的继续处理，不回滚第一段事务

  # ============================================================
  # F4：事件通知（内部 RPC，标记为 manual）
  # ============================================================

  @manual @F4
  Scenario: 事件通知-通知发送成功
    Given 聚合事务和应用清理完成
    When 调用 mcenter SaveAsyncNotify
    Then 下游应用收到注销事件通知

  @manual @F4
  Scenario: 事件通知-通知发送失败不阻塞
    Given 聚合事务和应用清理完成
    When SaveAsyncNotify 执行失败
    Then 只打日志，不阻塞主流程
