# 匿名账号登录密码稳定性验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-12-02）：正常版本修复已推送，Unity11项通过；603 Beta8944同owner真实渠道/匿名冷启动回归通过，跨owner硬件缺样本，热切号异常单列（历史 2026-11-02 Android8536 见下文）

featureId：k1-anonymous-login-password。关联：NK-10861。更新/实际验证日期：2026-11-02，Asia/Shanghai。实际版本：Android 1.0.600 / 8536；服务端/配表SHA未知。

## 再次验收先看

历史结果只限下列范围，不代表新一轮已通过。先核对实际设备、匿名userType、账号身份指纹、角色ID与SID，保留数据覆盖安装；不卸载或清档。原单截图报告为iOS，Android实测不能替代iOS。

documentBaseline.status=needs_review。来源：本轮用户提供的NK-10861完整截图，未做三端预检确认；当前图像哈希见私有运行baseline.json。无confirmedVersion或precheckRunId。

|entryId|方法/现象|状态/适用范围|验证日期/来源|下一动作|
|---|---|---|---|---|
|anon-sdk-fingerprint|adb logcat按当前应用PID采集；在SDK的InitAndLoginV3/Platform Anonymous参数行提取实际Password，在本机做完整SHA256；另记录匿名账号身份SHA256。严禁将真实密码或整段认证日志贴到聊天、反馈单或共享经验。|已验证，Android8536调试日志|2026-11-02，R1|核对新版日志格式；仅长度相同不足以证明值相同。|
|anon-lifecycle|force-stop后确认无PID，重新启动取得新PID，重新登录同一角色，比较全值指纹并在设置页核对SID/玩家ID。账号页返回重开、HOME恢复后，可只打开绑定选项触发SDK当前参数重新取样，随后关闭，不执行新绑定。|已验证，Android8536；三轮客户端密码一致|2026-11-02，R1|取样必须晚于操作时间，不可用旧日志充当新取样。|
|anon-evidence-boundary|本次SDK完整匿名客户端密码指纹一致；游戏网关AuthReq日志只含userType/长度，未取得最终请求或服务端密码全文。|已验证的证据限制|2026-11-02，R1|核实渠道q3kxs优先级后的最终AuthReq/服务器指纹，再给网关最终密码结论。|
|anon-auth4|第二轮冷启动出现平台认证失败(4)，客户端密码指纹未变化；界面重新连接后恢复同角色。登录时另见FTEVerGroupCfg版本区间重叠Exception，可忽略继续。|现象已验证，根因待验证；不归因为密码变化|2026-11-02，R1|保留首次失败，查询同期网关/平台认证日志并重测。|
|anon-ui-await|快速批量点击时0.8秒等待不足，导航漂移到战斗页并有误触。改为每步至少2秒且逐页核对后，本轮返回/后台项重新完成；等待秒数只是本次条件，不作未来固定保证。|已验证的自动化注意事项|2026-11-02，R1|按可观察UI完成信号推进；未知页面停止，不能盲点后续坐标。|

## 来源

R1：FunctionPreview/reports/nk10861-android-8536-20261102/summary.html、test-notes.md；FunctionPreview/.tmp/nk10861-device-20261102/保留原图、截图、指纹、计划台账和私有日志。不随Skill分发；其他机器需重新取证。

## 范围和收尾

本轮单台Android定向测试，未进行Unity/iOS或三语界面改动验收，不声称完整验收通过。无GM、部署、改密、清档或付费。安装及游戏自然进度保留；导航误触可能影响站位，前后图留存，不按猜测回滚。反馈未在线写回，原始证据有后续调查和本地校验依赖，继续保留。

## 脚本

本轮取证脚本绑定了设备与运行目录，仅保存在私有运行目录；暂无适合共享的独立无身份模板。复用方法时必须改为当前授权设备及本轮参数。


## R2：2026-11-02 服务端日志补证更正

以用户提供的查询结果7行请求参数为新证据，覆盖约16:00:31至16:12:57（北京时间）。16:00:53.875 AuthorizeAnonymousPOST及16:00:54.296 user=anonymous的AuthorizePOST各1次，二者密码指纹与本机SDK基线一致。三轮冷启动分别在16:07:46.204、16:09:48.458、16:12:57.371使用refresh_token，均没有password。

**anon-lifecycle、anon-sdk-fingerprint的结论仅限客户端缓存密码读值一致；SDK传参打印/AUTH_SUCCESS回调不能证明发起带密码的网络认证。不得再将三轮冷启动描述为三次匿名密码认证。** 反复打开绑定选项只用于本地读值取样，不证明服务端收到密码。

第二轮错误4紧邻令牌认证请求，现有文件不含响应或验证结果，不能断言令牌失效或密码变化。服务端保存的密码稳定性和重新提交密码认证仍未覆盖。补证未再次操作手机、退出/清档或撤销令牌。

entryId：anon-server-token-coverage；状态：服务端请求路径已验证，最终认证/存储密码仍待验证。来源：FunctionPreview/.tmp/nk10861-server-log-20261102/server-reconciliation.json、reports/nk10861-android-8536-20261102-server-reconciled/server-correction.md。原用户文件及凭证只保留私有路径，不随技能分享。


## R3：2026-11-02 三轮真实匿名密码认证及服务端独立确认

entryId：anon-explicit-ui-auth，方法已验证于Android8536。通过设置→账号→切换账户→使用本地账号登录，触发真正的`/tgs/auth2/authorize/anonymous` POST及后续`/authorize`，而非只打开绑定选项或冷启动使用refresh_token。全程同UUID/同K1账号，含中途force-stop，无清档、卸载、改密码或手工撤销令牌。操作前逐页核对，来源R3。

本轮新增三轮，服务端匿名接口与密码Authorize的北京时间分别是16:41:41.054/16:41:41.703、16:55:07.189/16:55:07.735、17:01:17.027/17:01:17.961。用户提供15行服务端记录，新增3次AuthorizeAnonymousPOST和3次带password的AuthorizePOST，六处完整密码指纹与16:00:54初始基线一致。真机HTTP完成与Anonymous PrivateAuthorize success=True也逐轮具备。**Android本轮匿名密码稳定性单项通过；R2所述重复密码认证证据缺口在此范围内已补齐。** 不等于直接查询过数据库存储密码，不覆盖iOS或清档/新账号。

entryId：anon-gateway-after-password-auth。三轮中第一、第三轮匿名平台认证成功后仍发生游戏网关平台认证失败，正常重连未恢复；第二轮进入同角色，身份已回读。整体入场1通过、2失败，不能将密码单项通过扩展成整链通过。收尾另有登录超时与ErrCodePfLoginFail，手机回桌面且账号角色数据保留，未宣称最终在线。根因待验证，下一步对齐失败请求的游戏网关认证/角色认证服务端响应。

来源R3：FunctionPreview/reports/nk10861-android-8536-reauth-20261102/summary.html、test-notes.md、server-new-confirmation.json、password-verdict.json；私有运行证据FunctionPreview/.tmp/nk10861-reauth-20261102-1635/。不保存真实密码、令牌或历史操作授权。与旧批次区分，不把同一账号日志/许可带到下一轮。

## R4：2026-12-02 渠道派生凭据的身份配对调查

本节为代码与 BI 故障调查，不覆盖 R3 的密码稳定性结论，也不代表 beta 或完整功能验收通过。来源 R4：`K1FunctionReview/reports/q3kxs-investigation-20261202/summary.html`、同目录 SQL/脱敏结果和源码重放结果；本机证据，不随 Skill 分发。正式客户端和服务器业务源码未修改。

| entryId | 已验证结论/方法 | 适用范围、证据边界与下次动作 |
|---|---|---|
| anon600-release-gp | 用 Jenkins 最后 checkout 与发布通知交叉冻结正式 GP 599/8475=`154bc4f7f615be70ba6bf88c61a76e5b7566282a`，600/8583=`89d0b03b8c1f626371cf374231f99d08cfcd0b6b`。600 纳入 NK-10861 的匿名用户名映射；固定密码实验不在该 600 母包祖先中。 | 2026-12-02 静态/构建记录验证。不能由发布分支名或当前 dev 推断其他渠道/iOS 实包。 |
| anon600-principal-pair | `ClientLoginPassword_Anonymous_AccountKeys` 保存 SDK UDID→匿名用户名，`ClientLoginPassword_Channel_q3kxs_v2` 保存匿名用户名→q3kxs；600 的 GetPreferredPassword 跟随映射，但 SDKNew.GetSDKAuthInitparameter.Account 仍为本机 Udid。不同平台账号 A/B 时可形成 user(B)+q3(A)。 | 正式 599/600 原始凭据管理代码与初始化方法在隔离 .NET 进程、Android 宏下重放。真实 BI 中 600+ 至少 41 个账号/65 请求所用凭据在另一个 owner 账号匹配；不声称全部失配均已找到 owner。同一账号多个别名不能只凭名字不同判错。 |
| anon600-old-cache-exposure | 600 在验证有无 q3kxs 前写账号映射；回调不含 q3kxs 也能使 599 中此前未被选择的旧 map 值成为首选。再次保存相同渠道凭据，不会修复仍以本机 Udid 发请求的配对。 | 2026-12-02 源码重放验证。“首次错误上送”不能直接当“本次新下发坏值”；修复先统一 Account/Password/owner，再按已认证身份校验迁移旧记录。 |
| anon-q3-bi-owner-join | 通过 Datain 权限内 `v1047.ods_k1d2_anon_login_observation_pf`，在 SQL 内计算 SHA256，按相同凭据摘要关联 q3kxs_match=1 的其他 pf_account_id，再联合 `ods_user_login_pf` 对齐物理 device_id、UDID、登录模式与版本。 | 2026-12-02 已执行。仅输出摘要/长度/聚合，不输出 submitted_password、submitted_q3kxs 或 token。可查视图无 auth 集群字段、计数与平台 f1k/g1k 统计不同，禁止直接替换全量口径。 |
| anon-q3-rejection-denominator | q3kxs 请求失配率、携带 q3kxs 的去重账号、全部匿名观测账号、角色/DAU 和彻底失去登录通道是不同分母。需对齐最后状态、重试、角色归属及同设备渠道登录。 | 当前视图 11/30 最后匿名观测仍失配的 53 个账号中，52 个所在设备当天成功渠道登录；不能据此断言每个匿名账号角色均可找回。原全量集群需按实际启用校验规则重算拒登面。 |
| anon-q3-beta-probe-boundary | 603 beta通过真实UI完成本地匿名账号绑定Google、再次渠道登录取得40位q3、落盘与首选摘要一致；重启后持久化、切回本地后再冷启动Anonymous模式，游戏AuthReq日志密码长度40、AuthAck成功。 | 2026-12-02同owner正向对照，非跨owner故障真机复现。首次无匿名绑定Google回包无q3，绑定后正常渠道回包带q3。Logcat可能截断JWT，应使用完整SDK日志字段脱敏；SDK初始化参数、token/refresh路径与游戏AuthReq上送须分别判定，不能声称取得平台端40位密码验密证据。跨owner及坏账号重渠道恢复仍由源码/BI支撑，不称真机修复通过。 |

SDK 6.9.17 / 6.11.2-1 注册表包完整性校验通过，相关 SDKAuth、SDKAuthImplement、AndroidGlobalLogin、AMLoginProxy、SDKCore、Http2 反编译实现一致；不覆盖线上动态 SDK 热更新产物。R4 不保存用户账号、设备绑定或历史操作授权，不将其带到下一轮。


## R5：2026-12-02 正常版本修复与8944实际入口回归

关联 NK-11234。正常版本在 Client_Clone/dev_NK-8100 提交并推送 1cdafac5c04b；ClientLoginPassword 新增成对接口，SDK 两个入口统一调用；保留原 UDID 映射，不带 IFix.Patch。Unity 2022.3.62f2c1 实际 EditMode 11 项通过。自动导入序列化变动已单独备份清理，不能混进业务提交。工作区已交还用户切分支，后续只用外部证据目录。

热更四分支已有相应修改；#16完成603/602/601双端，600被用户中断，不能当8份全部成功。后续603 Android8944/iOS8945累计产物源码是b7c7cf121163，包含本修复与NK-11233。Android三CDN取回一致，domain.ab中两目标方法与alias key均存在。不得只看版本号宣称补丁加载：本轮旧603/8848真实入口文件日志明确loading Assembly-CSharp hotfix8944和PatchCodeSuccess，无手动装载。

通过的实际链路：OPPO真实Google渠道重新授权取得40位q3，落盘/读取/重启摘要相同；正常UI切回本地时SDK用48位安装密码，实际匿名认证成功；再冷启动为Anonymous，SDK初始化与首选值40位一致，游戏AuthReq日志长度40、AuthAckSuccess，正常UI选服进入2600/10280场景，FastLogin均false。均为同owner对照。SDK初始化、游戏AuthReq、平台后端验密是不同证据层次，不能由前两项代证第三项。

未通过/缺口：热切号DoLogin出现Cannot connect to server；热进程切换还出现修复前8907已观察的UILineUpItemData空引用，后续冷启动成功不抹去这些失败。用户确认无跨设备绑定渠道账号/坏缓存设备，跨owner坏缓存真实恢复仍未覆盖；仅源码夹具通过，不发本Bug完整验收通过通知，不改Gold，iOS/其他母包不扩称真机通过。收尾关闭采集、停止应用并仅移除本轮端口，保留安装与凭据。

来源：K1FunctionReview/reports/q3kxs-investigation-20261202/hotfix-execution/validation-final.json、formal-unity-tests.xml、formal-commit.json、8944-final-load-safe.json及实际场景截图；Jira NK-11234已回填。原始含凭据日志不入Skill，不复用本轮账号/实例的历史授权。
