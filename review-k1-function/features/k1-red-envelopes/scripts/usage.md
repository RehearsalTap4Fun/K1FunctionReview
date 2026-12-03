# 红包真实拒绝的被动瞬态采样

scriptId：`redpacket-passive-rejection-observer`；脚本：`passive-rejection-observer.cs.txt`。

## 验证身份与适用范围

本模板从私有运行批次 `FunctionPreview/.tmp/k1-600-redpacket-claims-20261103/observe-and-click151-{en,ru,ar}.cs.txt` 提取已走通的真实回包监听、延时采样和帧末截图核心，**移除了真实点击，并移除了角色/编辑器进程/工程/UID/输出目录/固定key绑定，增加生命周期记录与守卫**。因此模板是派生版本，尚未逐字编译或执行；本轮实际执行副本的成功不能迁移为本模板已运行通过。

模板SHA256：`d4a200b37d2d43da134e383f5805f1f5c30eb7424234b4c1a35f1b7c4d96f42e`。

| 本轮root确认实际执行副本 | SHA256 |
|---|---|
| en | `1fdd23293107b60639236b1bf4be3f7d77a1a176f172e19c8c996fef0efc6f56` |
| ru | `69a445d1b465a89c7d658761327428fa65e6b4c23263be1dae343ce00d7bd13e` |
| ar | `d34d2d035872cd0396db40c45426840bbe0cc0153391d484af04f9beb69616e4` |

实际副本的证据是同批次 `ui/rejection-{en,ru,ar}/real-ack.json`、三组200/500/1000ms的scheduled/frame/PNG及 `unity-play-cleanup.json`。真实回包239309/Rewards空，末尾三组监听done并注销；这只证明实际执行副本。原始副本和身份仍留私有目录，不随Skill共享。模板与三份副本哈希不同，下轮须重新编译/绑定复核。

适用源码版本：客户端a686615f026f20f7afdbc87a23ea7cf1d03fd470；服务端ba9bb5246755912eaa70ed1e714c287d0acfce10。版本并非可继承的运行授权。

## 必填绑定与宿主

在本轮已授权、独占的Unity工程通过Unity MCP `execute_code`方法体执行。先复制到本轮私有临时目录再绑定以下参数，绝不改Skill模板或用旧身份：

- `expectedPlayerPid`：本轮角色PID，十进制long。
- `expectedEditorPid`：本轮独占Editor进程PID，int。
- `expectedUid`：正常业务已产生且本轮目标已核实的真实红包UID。
- `expectedProjectPath`：本轮明确指定并已核实的Unity工程绝对根目录，与Application.dataPath的父目录比较。
- `output`：本轮全新的绝对输出目录；模板拒绝已存在目录，避免覆盖证据。
- `runKey`：本轮唯一AppDomain key，各语言/尝试使用不同key，不沿用旧批次key。

采样误差和超时单位为秒：默认Ack后0.2/0.5/1.0秒采样、40秒超时；错误码默认业务239309。参数都按当前来源重核。

依赖：Play状态、已认证的指定角色、Common.MessageMgr的ReceiveRedPacketAck订阅接口、UI.FloatTips.m_UIInstance与UIFloatTips.mCurSingleTip反射字段、UISingleFloatTips.GetMsg、UnityEditor更新回调、Newtonsoft.Json、UnityEngine.UI、MCPForUnity.Runtime.Helpers.ScreenshotCapturer.Begin(1,callback)。包版本、可见类型/字段及截图helper清理方式需在本轮重新读取/编译确认；接口不符时停止这一采样，不伪造提示或改业务源码迁就模板。

## 行为与证据边界

模板只监听并过滤本轮指定玩家/UID/错误码的真实回包，立即序列化Ack，再观察已存在的FloatTips实例。它不发请求、不点击、不调用PopTips/FloatMsg，不更改游戏状态、语言、时钟或Prefs，也不访问可能创建UI的FloatTips.UIInstance getter。它只注册自己的订阅/更新回调，调用帧末截图helper并销毁自己收到的Texture2D；helper自己的临时隐藏对象清理由该包负责，禁止按名称批量销毁场景对象。

观察器armed后，由root按当轮授权另行完成正常业务操作。模板不会主动触发该动作。匹配Ack出现后，`real-ack.json`只证明正常收到的真实错误；scheduled JSON记录请求采样时刻，frame JSON与PNG记录真正截图时刻。不要把0.5秒目标延时冒充精确0.500秒，使用elapsedFromAck；必须实际看PNG，inactive文本或过期提示不作可见性证据。一次已打开的异步Popup可能未刷新data，先正常关/重开并等实际expectedUID Ack，再采样截图。

## 正常、超时与手工清理

正常采样完且pendingCaptures=0后自动注销；超时、退出Play或玩家改变也会注销。`observer-cleanup.json`和AppDomain `<runKey>:status`记录messageUnregistered、updateDetached、pendingCaptures与settled。不得只因done=true便称截图helper完全结束：若超时前已有异步截图，pending可大于0；回调释放Texture并降为0后写`observer-settled.json`。如果helper不回调或编辑器停止导致未settled，记录缺口，按已核helper生命周期检查，不声称清理完成。

手工清理只调用本次保存的Action（将变量替换为本轮实际runKey）：

```csharp
var stop = System.AppDomain.CurrentDomain.GetData(runKey + ":cleanup") as System.Action;
stop?.Invoke();
return System.AppDomain.CurrentDomain.GetData(runKey + ":status");
```

此片段需单独绑定同一个runKey，不依赖上一execute_code的局部变量。调用幂等，不能发第二笔业务请求来“验证清理”。回读确认messageUnregistered=true、updateDetached=true、pendingCaptures=0、settled=true，并查`<runKey>:writeError`是否有证据文件写入失败。模板自身异常/挂起/编译失败是工具故障，不当作业务拒绝成功/失败。

## 分享与权限

模板没有账号、SID、服务器地址、个人工程路径、真实UID、旧许可或自动登录/GM/发奖行为。每轮重新获得范围、绑定身份和核对版本；不随Skill分享实际执行副本、登录信息、原始角色快照、PNG或凭证。此模板只保存方法，不增加或删改测试用例。
