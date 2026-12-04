# 自定义头像与SDK更新验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-04）：Unity系统头像切换、回包、回显、权威回读、恢复及真实ESC共5通过；无本人已有自定义图，原单自定义缓存修复待补，原生上传链本轮范围外

## 再次验收先看

本档案仅记录2026-11-03前置/源码证据，未完成业务运行验收。当前需求只有Jira标题和提交引用，完整规则待确认。

documentBaseline：status=needs_review；source=https://jira.tap4fun.com/browse/NK-10333；checkedAt=2026-11-03 +08:00；未伪造预检确认。

|entryId|状态与方法|适用范围、依据及下一步|
|---|---|---|
|avatar-editor-native-bypass|已验证（静态源码）|ChangeAvatarWidget的UNITY_EDITOR分支使用固定旧头像URL，绕过原生相册/裁剪/上传。Unity可验证托管显示，不能证明SDK缓存更新；原生链需适用设备另验。|
|avatar-sdk-socketio-compile|已验证（实际编译前置）|dev90abb924以及其仅配置生成后继07e959519e79使用SDK6.11.2-1；Unity启动报LPlayerPower.cs:18 CS0234，TGS.SocketIO不存在。该文件唯一SocketIO引用为using。不能将编译阻塞当头像业务失败；删除该引用的本地差异尚待本轮用户确认，未应用/提交。|

来源：FunctionPreview/.tmp/k1-600-round-20261103-2128/ui-cases/runtime-handoff.md、compiler-diagnosis.json、unity.log、compile-fix-proposal.diff。证据不随Skill分发。未保存账号、凭证或测试服分配授权。

无已验证的可复用运行脚本，未新建scripts目录。


## 2026-11-04 13:05 本轮运行新增

# 玩家自定义头像与系统头像回归

2026-11-04，NK-10333，600版本日仅Unity：系统头像真实切换/回包/重进/权威信息回读/恢复/原生ESC共5条断言通过；当前本人无已有自定义URL，回选缺真实前置。原生新图片选择、上传和固定URL文件缓存强刷在本轮Unity限定范围外，原单未判修复通过，在线待验收并明确缺口。没有产品失败证据。

## 可复用入口与成功条件

- 先读取真实PID/SID、AvatarCfgID、UseCustomHeadIcon、CustomPlayerHead及实际开关。主HUD头像打开资料页，实际资料页 Content/Content/Info/Head/Head_k1 控件进入设置；HeadFrameMgr.OpenHeadInfo等待GetAllAvatarFrameAck后开窗。不能无数据直接ShowPanel该窗。
- UIChangePlayerInfoPop.avatarWidget的_sysHeads与_headItems是实际候选；按真实未锁节点选择，底部预览只代表候选。Buttom/OKBtn触发真实ChangeAvatarReq，必须保存ChangeAvatarAck.errCode/avatarCfgID；成功事件本身不足。正常强制TargetPlayerBaseReq(forceUpdate:true,isPreUseCache:false)的PlayerTargetPlayerBase回包与LPlayer/UI分别核对。
- 重新打开后Check是佩戴，HighLight是候选。当前实验用两个解锁系统头像切换并正常恢复原值，均有真实Ack及最新本人信息回包，视觉截图已看。原始菜单、语言、画面尺寸及观察器清理独立核实。
- 有真实已有本人自定义URL时，仅点_headItems[MaxDisplaySysAcatarCount]的已有自定义候选并确认；ChangeCustomHeadAck成功后再核UI与缓存。没有URL不填示例或他人图片。
- 不点Unity编辑器上传入口：ChangeAvatarWidget中UNITY_EDITOR保存他人硬编码历史customHeadIcon URL，绕过实际选图与固定/avatar下载修复；此原有分支不能用作上传验收夹具。
- DataTransferMgr按入口环境精确匹配固定/avatar路径，匹配才调DownloadAvatarWithRefresh，是否本人按URL中的真实PID比较；query/trailing slash/旧customHeadIcon不命中。字段分流和纹理尺寸不是新图缓存已刷新的证据。
- 无文案/布局变更时定向检查头像、按钮、遮罩与返回，无需机械三语。ESC用短时Computer Use：观察窗口，点Game视图空白取得实际焦点，真实Escape，刷新后立即reset；MCP继续核弹窗栈与重进。停止Computer Use只暂停原生输入，其他独立验收继续。

本轮证据：FunctionPreview/.tmp/k1-600-round-20261103-2128/runtime/600-24/published-20261104-1305。身份绑定脚本及账号/实例授权不随经验跨轮复用。
