# 领主装备红点诊断脚本

## feval-tcp-eval

- 文件：`feval_tcp_eval.py`；SHA256：`1546b8fc140ace00d6f013e7f5aed6015ee992649462c7ed181e34f4885c7601`。
- 用途：当已有 Feval CLI 对当前包出现乱码时，按已核实的项目 `Net.Tcp` 源码执行单条诊断表达式。以 OAEP-SHA1 握手，使用项目四字节小端帧及每包复位的 AES-CTR；不修改客户端源码、不自动重试表达式。
- 依赖：Python 3、`cryptography`；目标包已启动 Feval，且 ADB 已绑定本轮设备并转发一个独占本地端口。目标版本的 `Network/Net/Tcp/Client/TCPClient.cs` 提供默认公钥，只在内存解析，不输出会话密钥。
- 参数：`--host`（默认127.0.0.1）、`--port`（必填，本机转发端口）、`--network-source`（必填，已核实目标版本的 Network 源码绝对路径）、`--expression`（必填，单条表达式）、`--output`（可选，新建JSON证据文件，拒绝覆盖）。端口为TCP端口，无其他单位。
- 先核对设备、实际玩家/SID、包/代码版本和授权；连接后用 `1+1`、玩家ID和SID等只读表达式校验。代码/握手或密钥长度不匹配时停止，不能为连接成功盲改协议参数。
- 表达式会在真实客户端求值；只读表达式仅作观察。GM、字段赋值、业务调用依本轮授权执行，保存前后态，不因超时盲目重发；正常点击验收仍用ADB。
- 每次调用只建立一条连接，执行后自动关闭；移除仅本轮ADB转发。若服务因休眠、SDK原生页或重启暂停，先恢复目标进程并回读，不能把超时当成写操作失败。
- 2026-11-27验证：参数化模板在603 beta已登录的OPPO上执行 `1+1` 返回2；本轮设备绑定执行副本用于玩家/SID、装备/材料、RuneIsOpen和六槽实际UI红点读取。模板本身不构成业务验收通过证据。
- 来源：FunctionPreview `.tmp/nk11144-603-oppo-20261127/evidence/feval-template-check.json`、运行报告 `reports/nk11144-603-oppo-20261127/`；本机证据不随Skill分发。后续版本先核对协议源码；尚未完整定位全局CLI乱码根因。

命令示例（先替换参数，不沿用历史设备、端口、玩家或服务器授权）：

```powershell
python feval_tcp_eval.py --port <LOCAL_PORT> --network-source <VERIFIED_NETWORK_SOURCE> --expression '1+1' --output <NEW_EVIDENCE_JSON>
```
