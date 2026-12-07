# Android 16KB 与废弃 Google Sign-In 插件：验收经验档案

**历史证据范围**（历史批次记录，不是本轮验收结论；档案更新2026-12-07）：8973复现唯一arm64 GNU_RELRO问题；9007删除废弃AAR后AAB/APK静态检查通过。两台4KB手机Google登录/切换成功，本地账号切回认证失败；新增绑定和16KB设备运行未覆盖。

| 字段 | 内容 |
|---|---|
| featureId | k1-android-16kb |
| 名称 / 别名 | Android16KB、GNU_RELRO、libnative-googlesignin、google-signin-support-1.0.4 |
| 关联需求 / 分支 | NK-11277 / dev_NK-11277 |
| 最近实际验证 | 2026-12-07；605/9007；源码ab606da889781cf9fb56f9c6047791c67db592e7 |
| 维护源 | 当前本地档案 |

## 再次验收先看

历史结果不等于新包结论。先重新冻结源码和最终包哈希，保留原始GNU_RELRO复现，再检查AAB与APK，最后走Google原生授权及正常账号入口。已有绑定状态与全新绑定是不同断言。手机4KB运行不能替代16KB运行。设备、账号、SID和权限每轮重核；本档案不继承授权。

## 预检后文档确认标记（documentBaseline）

| 字段 | 内容 |
|---|---|
| status | needs_review |
| source | 用户本聊天提供Google催办截图与后续文字；Jira https://jira.tap4fun.com/browse/NK-11277 |
| confirmedVersion | 未建立正式产品文档版本 |
| confirmedAt / precheckRunId | 无正式对齐确认；本轮是定向修复与打包测试 |
| currentVersion / checkedAt | 2026-12-07用户请求与实包核查 |
| evidence | 私有报告S1；不能声称完整功能需求已确认 |
| reason / nextAction | 新版本沿实际整改清单核对，不从此历史档案推断完整发布验收 |

## 来源与版本

| 来源ID | 日期 / 批次 | 版本 | 定位 | 验证层级 / 可访问情况 |
|---|---|---|---|---|
| S1 | 2026-12-07 / nk11277-android16kb-20261207 | Client ab606da；server/config未部署或冻结 | FunctionReview隔离工作树 reports/nk11277-android16kb-20261207/report.html；本地原始证据不随Skill分发 | 最终包静态+4KB手机运行；接收者不可访问时须复验 |
| S2 | 同日 | 旧8973 / 新9007 | Jenkins K1_Android_Build_FromMac/660；核查job codex_NK11277_Verify_9007/1 | 构建SUCCESS与节点AAB核查；访问需本轮授权 |

## 已验证方法与定位

| entryId | 方法 / 结论 | 状态与适用范围 | 验证日期 / 来源 | 下次动作 |
|---|---|---|---|---|
| elf-baseline | 旧库LOAD align0x10000仍有RELRO末端0x55000、余数0x1000；LOAD对齐通过不能代表RELRO通过 | 已验证；8973旧库 | 2026-12-07 / S1 | 同时检查两个段与尾部可写区域 |
| dependency-path | 旧AAR仅供旧Unity插件；当前TGS SDK Google路径使用CredentialManager / GetSignInWithGoogleOption。源码、AAR/JAR/DLL、DEX引用与最终包一起核查 | 已验证；8973基线与ab606修复范围 | 同上 | SDK或调用变更后重做引用核查，不概括为所有版本都无用 |
| final-artifact | 删除AAR及meta；9007最终AAB/APK共43个SO、21个arm64，旧native与Java bridge消失；43SO哈希相同，zipalign/signature通过 | 已验证；仅9007 | 同上 | 新包重新核对回执、哈希、ELF与ZIP |
| phone-navigation | 成熟角色：头像→右上齿轮→账号→绑定账户/切换账户；新手肉鸽角色可能尚无该入口 | 已验证；605/9007普通ADB玩家点击 | 同上 | 按实时截图定位；不可把直接回调当玩家操作 |
| runtime-boundary | Google原生选择、授权、入场及切换均成功；旧Google绑定状态保留 | 已验证；4KB真机 | 同上 | 新绑定和16KB设备运行单独补测 |
| native-log-boundary | 捕获日志无DllNotFoundException、UnsatisfiedLinkError、SIGSEGV；没有异常只约束捕获窗口 | 已验证；9007捕获窗口 | 同上 | 结合正常回包及截图，不把日志计数当完整业务通过 |

## 历史问题与待验证

| entryId | 现象 | 状态 / 边界 | 下次动作 |
|---|---|---|---|
| local-return-auth | Google切入已有角色成功，切回本地账号出现平台认证失败，普通Launcher冷启动仍失败 | 待验证根因；9007，不能归因旧插件删除；不以其他登录成功覆盖失败 | 同账号环境旧包对照，核查匿名/平台凭据身份配对 |
| diagnostic-start | Feval诊断启动曾认证失败8，重连TCP IOCP空引用；普通冷启动恢复 | 待验证根因；不能当常规冷启动全失败，也不能抹掉异常 | 正常入口与诊断入口分开复现；不向未核实服务写入 |
| uncovered | 现有角色已Google绑定，未进行全新绑定；4KB手机无法覆盖16KB运行 | 待验证 | 提供未绑定测试角色和16KB设备再走业务闭环 |

## 界面与语言

本次仅删除未使用原生AAR及meta，不改UI/文案/布局，因此不机械增加三语检查。中文原有账号界面只是定向业务入口证据。

## 脚本

唯一维护源：[scripts/usage.md](scripts/usage.md)，scriptId k1-android-16kb-archive-check。模板与原始证据分开，脚本无账号/SID绑定。

## 留存与清理

S1保留最终包核查JSON、构建回执与失败截图；含身份凭据的原始日志和Google邮箱截图只留私有运行目录。任务自建AVD已删21个数据文件，空目录自动审批拒绝后未继续目录删除；可复用SDK保留。用户要求手机后未操作其模拟器，原应用数据保留。

## 更新记录

2026-12-07新增上述entryId与只读归档检查脚本；静态通过与运行失败/覆盖缺口分别记录。
