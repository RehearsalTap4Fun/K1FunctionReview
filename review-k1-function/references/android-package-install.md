# Mac 出包通知、APK 下载与 Android 真机安装

用于[封包后 Gold 常规测试](gold-package-smoke.md)时，只复用目标 Gold 构建与通知核验、下载校验、保留数据覆盖安装和登录核对步骤。按授权的实际区服核验角色，不套用版本日缺包补建、专属测试服部署或自动刷表规则。

适用于两个运行验收阶段的 Android 真机路径。按 [验收节点与客户端路径](runtime-client-modes.md) 遵守 `自动刷新配置` 与 `自动部署服务器` 参数；关闭时核对现有配置产物或服务器，不自行转换或部署。用户示例通知仅说明消息格式，不自动成为本轮要构建或安装的分支、APK 或设备。每轮先明确客户端分支、配置来源、渠道/Entrance、开发者模式、目标设备序列号和专属服务器。

## 1. 构建与钉钉通知

**版本日提交前先查包。** 按[版本日选包顺序](runtime-client-modes.md#版本日选包顺序)执行。先用已登录的 DWS 只读检索已确认的客户端打包通知群，从本次版本基线可能出包的时间查到当前时间，覆盖本人启动技能之前的消息。例如用 `dws chat message search-advanced --conversation-ids "<打包群ID>" --query "打包完成" --start "<起始时间>" --end "<查询时间>" --limit 30 --cursor 0 --format json`，按 `nextCursor` 翻页。等包时增量查询，时间窗略有重叠，按消息 ID 去重。结合 Jenkins 记录按构建号或 APK 名补查，不能把群里暂时没有消息当成无人打包。

从打包群通知读“客户端分支”，从 Jenkins 队列项或构建的 `actions[].parameters[]` 按名称读参数。Mac 安卓打包任务 `K1_Android_Build_FromMac` 用 `Branch`，配置转换任务用 `Client_Branch`。`Config_Branch` 只表示配置分支，其他任务先核对其参数定义。

例如目标客户端为 `dev`，正在打包的任务为 `Branch=dev_NK-11509`、`Config_Branch=dev`，直接跳过。若队列里已有输入匹配的 `Branch=dev`，跟踪该队列 ID。若无匹配成品或在途任务，按选包流程提交 `dev`，由 Jenkins 排队。

1. 优先核对适用的 Mac 打包任务，例如 `K1_Android_Build_FromMac`；检查当前参数、队列、构建结果、实际分支和产物。出包任务的 `Config=false` / `I18N=false` 表示该构建不负责转换，须另有本节点同输入的成功转换回执，并核对打包确实读取转换后的客户端资源。`Config_Branch` 参数默认值或通知中的“使用客户端配置”不能单独证明转换已进入包。
2. 对复用、等待或新建的包，都要确认 Jenkins 终态成功，用 DWS 按该构建的时间窗及 APK 文件名或构建号核对打包通知。核对消息时间、机器人/群、客户端分支、配置来源、Entrance、开发者模式、包名和下载 URL 与选定构建一致。示例消息中的 `Mac打包机_<数字>` 是客户端构建号，须与 APK 文件名和日志对应。它不等于 Jenkins 任务自身的 build number。
3. 通知中的“打包完成”与错误/警告总数需结合 Jenkins 结果和日志判断。保留构建 URL/编号、通知消息 ID、原文、错误和警告的核查结论；仅有通知、Jenkins SUCCESS 或同名 APK 都不足以证明功能验收通过。通知未到或与构建无法唯一关联时，不猜测最新链接。

## 2. 下载与校验

仅使用已核实属于本轮通知的下载 URL。先只读检查 HTTP 状态、Content-Type、Content-Length 和本地可用空间；下载至私有运行目录，记录实际文件大小与 SHA-256。若 Jenkins 提供可信校验值则比较；没有校验值时至少用 Android SDK 的 `aapt dump badging` 检查 package、versionCode、versionName，并用 `apksigner verify --print-certs` 检查签名。包名、版本、渠道或签名与预期不符时停止安装。下载地址可访问、文件名相似或手机已有同版本包，都不能单独证明下载文件与本轮构建是同一二进制。

## 3. 安装与登录

先用 `adb devices -l` 确认目标手机序列号和 `device` 状态；多设备时必须显式指定序列号。核对当前包与需要保留的用户数据，再对已核验的本轮 APK 执行 `adb -s <serial> install -r <apk绝对路径>`。签名冲突、降级或安装失败时保留错误并停止，不自行卸载、清档或覆盖其他设备。安装后用 `adb -s <serial> shell dumpsys package <package>` 回读 package、versionCode/versionName 和更新时间，启动应用并在实际游戏界面/权威状态核对登录的玩家、SID、专属服务器及配置/多语言版本。只有 Jenkins 构建、钉钉通知、下载文件、ADB 安装、实际登录五段均与本轮对应，才标记真机环境可验收；业务结论仍按运行验收断言记录。

本流程未规定必须重新安装用户提供的示例包；检查历史通知和设备现状属于只读核验，实际安装仅针对用户指定的本轮设备和构建。
