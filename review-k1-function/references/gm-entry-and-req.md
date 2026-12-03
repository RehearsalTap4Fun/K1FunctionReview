# GM 与服务端 console

用于运行验收中准备测试前置、读取 GM 状态或使用已授权的快捷功能。先绑定本轮实际登录角色、SID、客户端/服务器版本与操作权限；历史角色、指令和授权不自动继承。按本轮目标服务端核对命令、参数单位、作用域及副作用。

## 现成入口

| 客户端 | 到达方式 | 可用操作 |
|---|---|---|
| 真机测试包 | 在主界面找用户描述的“盾牌＋叉”GM 按钮，打开 GM 快捷面板；其中“命令行GM”进入指令输入面板 | 输入指令、选择是否带 PlayerID，或使用面板内已列出的快捷功能。按钮是否可见取决于包的环境/GM 开关；看不到时先核对包与开关，不推断该服没有 GM 能力。 |
| Unity Editor | 进入 Play 后打开 `Tools/工具箱` → `调试工具` → `GM输入`；同组的 `GM工具` 提供快捷按钮。运行中的游戏主界面也有上述 GM 面板入口。 | “GM输入”可填命令、切换 `PlayerID`、执行及复用历史；“GM工具”用于实际显示的快捷操作。 |
| 已连接的 Unity 运行时 | 通过可用的 Unity MCP/运行时代码执行入口调用下述 `UI.UIGM.SendGMReq` | 不必为了发送服务端 GM 再打开输入面板；只在本轮账号和测试服的授权范围内发送。 |

[Feval](feval-runtime.md) 也能在已连接的客户端运行时执行表达式；如用它发送 GM 请求，仍按下述参数、权限及回包规则记录，不能把发送成功当业务通过。

定位依据（客户端源码相对 `K1Client/k1_client/client/Assets/k1/`）：`Script/HotfixScripts/UI/Main2/GM/UIMain.GM.cs` 绑定主界面按钮并打开 `UIGmWindow`；`Script/HotfixScripts/K1D1/Code/Game/Data/Dynamic/GM/GMGameData.cs` 的“命令行GM”打开 `UIGM`；`Editor/Tools/ToolSet/ToolboxWindow.cs` 注册 `Tools/工具箱`，`GMInputpanel.cs` 与 `GMPanel.cs` 提供输入和快捷面板。图标外观来自用户当前真机观察，具体包上仍以实际画面为准。

## 直接调用服务端 GM

客户端现有发送函数为 `UI.UIGM.SendGMReq(string cmd, bool needPID, params string[] param)`。在运行时已登录且连接目标服后，可用已核实的命令和参数调用：

```csharp
UI.UIGM.SendGMReq(command, needPlayerId, parameters);
```

它构造 `cspb.GMReq`，按 **命令 → 可选当前角色 PlayerID → 参数** 排列 `args`，再交给 `MessageMgr.Send`。Unity 工具箱的 `GM输入` 在不是本地 GM 时走同一发送函数；`GmToolboxCommands.SendPlayerGmCmd` / `SendSystemGmCmd` 也按带/不带 PlayerID 两种顺序发送。`needPlayerId` 不能凭命令名字猜：核对该命令在目标服务端的注册和权限，避免把系统级命令发成玩家级命令。`Helper.LocalGM.GMMap` 中的本地命令由输入面板本地执行，不能用服务端 `GMReq` 代替。

发送请求只证明尝试了 GM；按回包、日志和前后权威状态确认实际效果。现有 GM 帮助查询代码注明 `GMAck` 没有请求命令标识，避免并发发送后把下一条回包误认作本条结果。服务器级开关、时间、联盟等指令可能影响共享实例，先按 [运行验收的 GM 能力表](runtime-acceptance.md) 记录授权、作用域、副作用及恢复限制；GM 造出的前置不能计为正常玩家业务通过。

## 服务端 console

K1 服务端仓库的 `game/.claude/skills/console-test/SKILL.md` 说明了正式 `cmd/console` 的连接、GM 和真实协议操作。连接现有测试服前核实环境、目标 SID、实际构建和可用账号；仅使用本轮授权的角色。多角色前置优先安排独立辅助角色走 console，避免与 Unity 同角色顶号。客户端 GM 入口不可用时，先查 console 是否能通过已授权的命令或正常协议构造等效前置。

先记录目标状态和基线，执行最小范围的命令或辅助操作，再用实际回包、日志或权威状态回读确认。服务器级和战场级变更按 [设备与测试服隔离](device-server-isolation.md#服务器级-gm-与同服例外) 核对授权与范围。命令只负责准备测试状态，业务结果由被测的正常入口触发。console 的真实协议回包可证明接口及服务端行为；需要界面、输入或显示证据的断言继续在指定客户端实测。用例本身覆盖自然时间或活动切换时，强制写入终态只用于准备或定位，保留实际转换链路的验证。

## 一键变强后重新登录

真机 GM 快捷面板的“一键变强，变的很强”和 Unity 工具箱的“一键变强”均向当前玩家发送 `oneclickstrength`（现有按钮传档位 `3`）。使用任一按钮，或经命令输入、直接 `GMReq`、Feval 发送该命令后，等待本次请求结果，然后**正常退出当前登录会话并重新登录同一账号、同一角色**。回读登录后的 PlayerID、SID 和本轮需要的属性/资源状态，确认仍连接目标测试服；这一步完成前不继续依赖“变强”前置的业务用例，也不把按钮提示或 Req 已发送当作生效证据。重登失败时保留断点，恢复同一身份后再验收，不用切换其他角色或仅关闭重开面板代替。

此重登要求来自用户的操作规则，适用于 Unity 与真机；客户端定位分别为 `Editor/Tools/ToolSet/GMPanel.cs` 和 `Script/HotfixScripts/K1D1/Code/Game/Data/Dynamic/GM/GMGameData.cs`（相对 `K1Client/k1_client/client/Assets/k1/`）。
