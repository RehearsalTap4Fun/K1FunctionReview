# 英雄自选列表统一验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-04）：Unity六入口、真实发奖、普通/景观回归、英俄阿及ESC已核；12断言11通过1失败，混排普通道具白图缺数量，在线未通过；完整文档确认仍缺

## 再次验收先看

最新记录为2026-11-04 Unity版本日实测：12条断言11通过、1失败，混排普通道具白图且缺数量，未通过；仅Unity，正式说明仍无可复核的同版本预检确认标记。下表“待验证/编译受阻”属于11月3日前置历史，已由下方实测记录承接。

documentBaseline：status=needs_review；source=https://alidocs.dingtalk.com/i/nodes/NZQYprEoWoexro6xtXk5NdpyJ1waOeDk；checkedAt=2026-11-03 +08:00；确认版本留空。

|entryId|状态与方法|适用范围、依据及下一步|
|---|---|---|
|hero-selector-real-entry-map|已验证（静态源码）|client90abb924的新窗DeepUI.UICommonOptionalHeroPop；转盘118/119/120/11/49及水晶球40。先读取真实活动列表再由正常入口打开，不以手造ShowPanel代替接入点。|
|hero-selector-original-index|已验证（静态源码）|loopData区分显示下标与OriginalRewardIndex；确认回调返回原始下标。11/49首次选择只存Prefs，须真实抽奖请求及权威返奖才能证明闭环。|
|hero-selector-star-refresh|已验证（静态源码）|herostar修改已有英雄后服务端直接return，不发HeroInfoNtf；须GetHeroListReq或正常重登后核真实星级，GM Ack不能证明客户端已刷新。|
|hero-selector-runtime-pending|待验证|本轮Unity因共享CS0234前置未进入Play；5类转盘、水晶球、混排、普通自选/景观回归、英俄阿新窗和真实ESC均未实测。语言适配依据新布局，不能用源码存在替代截图。|

来源：FunctionPreview/.tmp/k1-600-round-20261103-2128/hero-source.json、ui-cases/runtime-handoff.md、runtime/600-22/plan.json及preparation-checkpoint.md。证据不随Skill分发。未保存本轮账号或环境分配授权。

无已验证的可复用运行脚本，未新建scripts目录。

## 2026-11-04 Unity实际验证与接续方法

版本：正式转换#1322导入client07e959519e79；server1deeaf9332bf/configebdfe05f0774。用户批准仅删除LPlayerPower.cs无效using后编译恢复，未修改业务逻辑。后续dev新增FTE配置/多语言差异与本条显示链路无关，已核差异后复用本环境。

- 六入口118/119/120/11/49/水晶球40均由实际活动或商店入口打开。118/119/120确认真实回包及活动权威映射；11/49首次选择仅存Prefs，继续正常抽奖、核请求原始下标及真实英雄碎片入账后才算闭环。水晶球回传HeroCfg的配置ID，不是英雄ID。
- 幸运转盘11当前路由为商店PrizeWheelPage，水晶球为CrystalBallPage；不能沿用旧独立活动窗。120普通模式不一定有英雄自选，需核正式内容并进入疯狂模式；同类型多个GM活动存在时，先请求目标活动详情再读其缓存，不能把旧实例缓存当本活动状态。
- 新窗排序将满星英雄置末；需同时记录显示下标和OriginalRewardIndex。低卡、够卡可升满、已满三提示已在真实库存下观察。40项滚动首末、普通自选箱及景观预览保留旧窗、真实Escape关闭后正常重进均已核对。
- 英/俄/阿产品语言设置触发正常重启；1080×1920、886×1920及英文1080×1600实际看图。阿语字形、富文本数字、右对齐及翻转均可见。临时GameView尺寸按名称核对再移除；RemoveCustomSize实测接受含内置项的完整列表索引，不是自定义项相对索引，必须回读列表确认。
- 未通过：正式奖励3320202×500在新英雄混排窗显示白块且没有数量；旧普通奖励预览也白图，但仍显示×500。资源代理存在，其SpriteRenderer引用GUID无法解析，当前活动皮肤映射无此项。白图来源不能直接认定为本次排序改动；需修复资源链路及数量显示后复验，不补丁生成配置。
- 在线文字写入不得用空对象跨越图片列：实测range update的空对象会清除该格richText图片而保留空文本值。已恢复本轮图片，改为只写目标单格/连续纯文字列；含图导出确认原12张图片及下拉配置保留，L23实测图可下载且与本地截图同哈希。勿仅靠文字接口空值判断无图。

本阶段报告：FunctionPreview/.tmp/k1-600-round-20261103-2128/runtime/600-22/published-20261104-1109；在线600表第23行已回读未通过并附本次问题图。原语言、GameView和临时调试标记已恢复；个人测试活动、资产及自然进度保留，Unity自身资源变化未擅自回滚。原生Computer Use仅用于真实ESC后立即释放；不保存账号、分配测试服或活动实例为跨会话授权。
