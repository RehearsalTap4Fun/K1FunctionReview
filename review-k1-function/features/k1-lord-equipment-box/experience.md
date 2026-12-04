# 领主装备自选箱、BP与礼包：验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-12）：601 Unity三语说明裁切、俄语标题重叠；正常一箱兑换/重登、BP两轨箱2/5到账及礼包箱20预览已核，轨0负例/测试订单履约及生命周期仍有缺口

| 字段 | 内容 |
|---|---|
| featureId | k1-lord-equipment-box |
| 名称 / 别名 | 领主装备自选箱、LordEquipment、3320276、BP109550 |
| 关联需求 / 分支 | NK-10650 / dev；NK-10646为礼包关联线索 |
| 更新时间 | 2026-11-12，Asia/Shanghai |
| 最近实际验证 | 601 Unity/dev，三语说明裁切及俄语标题重叠；正常一箱兑换/重登、BP两轨箱2/5到账、礼包箱20预览已核，独立缺口仍保留 |
| 维护源 | 本地本文件；私有反馈文档地址仅存本轮台账 |

## 再次验收先看

历史失败和部分覆盖不能沿用为新一轮结论。正常奖励预览无需拥有箱：`UIBubbleTip.OnInfoClick` 的自选道具分支进入 `BagMgr.OpenOptionalChestPop(item, heroSelectable, true)`，最后一个参数为 `rewardReview`。核实际弹窗 `panelData.rewardReview=true`、箱ID、候选数及使用按钮隐藏；此路径只证明预览，不证明库存、BP投放、礼包购买或开箱到账。

## documentBaseline

| 字段 | 内容 |
|---|---|
| status | needs_review |
| source | https://jira.tap4fun.com/browse/NK-10650 |
| currentVersion | 67e21ce889bd40a7d546ee9152fffdebe20a0245689cd291f76fa72b56b096cd |
| checkedAt | 2026-11-11T21:15:05+08:00 |
| reason / nextAction | 原文“包含新材料”未明确材料身份，邮件失败恢复规则亦未确认；向需求方确认，不能从当前实现倒推期望 |
| evidence | 私有601批次 jira-full.json、runtime/601-6/baseline.json；无预检确认标记 |

## 来源与版本

2026-11-11/601：客户端 `534ebaa4bc9e218459a5ed22b887a62922376ae0`；服务端 `343e9994b9854e5777a2e7ac08ec4f2576d60ab5`；正式配置 `7fdd86cb6fd7133b9c7a33ab02140060a96c50e0`。Config/I18N正式转换成功，Unity实际版本奖励18。证据在私有批次 `bp-runtime-formal-options-consistency-01.json`、各语言UI快照和Captures中，不随Skill分发。

## 需求、代码与配置入口

- 正式源：Item.xlsx、ActivityOnline.xlsx、BPNewReward.xlsx、Gift.xlsx、VersionRewardSource.xlsx；先核精确目标版本与分支覆盖，禁止手改客户端导出配置。
- `3320276` 的五项候选在本批次实际预览为：21123102×1、21123001×200、21123101×5、21123002×15、21123003×1，与正式源一致。21123103是否属需求的“新材料”未确认，不据此直接判缺失。
- BP109550使用新版147，旧 `actvbtpspro/actvbtpsunlock` 不应当作新版命令。`newActv <pid> 109550` 虽带PID，实际是服务器级创建新实例并落历史，不具幂等去重保证，结果未知不能重发。
- 玩家资产前置可用已核 `addasset <pid> item 3320276 1`，必须按当轮数据范围授权；给予箱不等于BP投放通过。
- 礼包数据从 `GameData.I.GiftData` 已收字典核真实CfgID、有效期与奖励。281061未收到不等于所有相关礼包都没有；本批次实际收到282061、282301及91250012–18等含箱礼包。按正式Gift表、版本奖励、跨服筛选和当前UI资格选样，不固定历史示例ID。
- 正常商城入口 `TaskUtils.JumpShop` 会先检查 `GuideMgr.IsGuideDone`。本批次实际guideDone=false时返回，未出现商城；不得新建GiftItemData或强弹详情冒充正常商城可达。

## 操作方法与结果判断

查看列表顶部和底部，确保整张卡片可见后再判断说明裁切；外层滚动未到底不能单独证明条目文本被截。Unity UI preferredHeight只能作线索，必须结合实际截图、可见字符及受裁切区域取证。预览、正常使用、取消、UseItemAck、资产增减、重登持久化分别取证，不能相互替代。

## 界面改动与三语验收

新增投放自选箱涉及候选名称和说明，完整检查英、俄、阿。601实际Unity 1080×1920：英文Gear Blueprint说明末行不可见；俄语五项说明均在固定高度区域被截，整卡滚到底后仍不完整，已判失败并保留原图。阿语顶部/底部和RTL已查看，但第五项高度线索及BP/礼包页面仍待补验，不写完整通过。测试前保存原语言与LOCALIZATION_LANGUAGE_PLAYER_SETTING；使用正常设置/重启链切语，本批次已恢复原cn并回读持久偏好。

## 反馈、经验与归档

601失败反馈已写对应需求行，英俄两张真实图片均通过在线附件下载、实际打开及字节核对。在线反馈地址和负责人映射仅在私有台账，不写入共享档案。需求失败已即时播报；前置受阻不作为业务失败，不发送逐项阻塞消息。未同步、补验或机器校验仍引用的证据继续保留；本阶段未删除证据、未提交或推送中间产物。

## 可复用脚本

暂无共享执行模板。当前探针绑定批次身份，保留在私有运行目录；复用时重新绑定工程、PID/SID、当前语言及实际实例，不能从历史参数推导授权。

## 更新记录

2026-11-11：新增正常只读奖励预览、正式选项对照、英俄裁切证据边界及礼包实际候选核查方法；开箱、BP履约、生命周期和需求“新材料”仍未闭环。

## 2026-11-12 同轮补验增量

- **来源**：同一冻结三端版本、601 Unity续验；新数据范围由用户本轮明确允许玩家最小GM和一期BP。历史授权不自动适用于下轮。真实收敛证据在该用户私有批次，不随Skill分享。
- **正常入口与前置**：既有 `Helper.LocalGM.SetGuideDone({"1"})` 会走实际FTE快照与Finish协议。分别核SetFTEProgressAck/FinishFTEAck成功、dirty/inflight=false、MainFinished=true，再正常重登核服务端带回完成态。仅本地_isGuideDone=true不算完成。正常 `TaskUtils.JumpShop` 在本版另要求ADshopOpen=60，按当轮实际门槛准备最小进度；stage有礼包、活动等联动，不从旧门槛推导新轮许可。
- **一箱实际开箱已核**：正常背包数量1→使用→未选取消（不扣）→重开选择符石图纸→确认一次。真实Req为CfgID3320276/count1/customCtx selected=21123102/newVersion=1，Ack成功，箱-1/图纸+1/其余四项0；清理观察器后正常重登保持，无重复发奖。普通箱弹层确认用panelData.item.Count整批数量，必须先在背包核1，不能假定弹层默认只吃1。
- **BP实例盘点**：`actv list` 在本版对109550覆盖同owner实时容器所有状态，文本以`<P>ActvID:`串联，不能只按行首分割；核条目数与CfgID数相符。`actv his`来自独立历史容器，不能把历史ID存在当当前实例。`actv listServerActivInfo`是日历，不能用作当前实例清单。创建前后均核唯一同CfgID，未知结果禁止重发newActv。
- **BP正常领取已核**：初始Lv1/Exp0，首档无需补经验。先只GM解锁index0，正常Lv1行付费0按钮领箱2；再解锁index1并正常点该轨领箱5，合计7。观察到原免费箱10和高轨附加物30，均与正式源对应；重登保留两轨Lv1已领和箱7，已领后正常UI重试不增加。轨0未解锁反例本次因执行顺序错过当前样本，未用源码或已解锁样本补称通过，后续仍需合法未解锁样本。
- **协议实际路由**：`LordEquipmentBPItemWidgetUI`正常奖励行会调用RequestAllRewardWithTask，先TaskReq(cfgId0)再AllReq，不等任务回包；任务可领时可能涨级并改变实际发奖范围，必须先读真实任务/等级。应采BPNewRewardAllAck的rewards及已领映射，不能只等BPNewRewardAck。领奖不保证另发RewardDataNtf，缺这个非必发通知不单独判失败。顶部低/高档入口为购买弹窗，不能当正常领取按钮。
- **当前礼包变体**：本轮正常入口用已收到、可购买的282061，实际GiftDetailUI._giftData绑定该ID；正式Gift.xlsx行873与VersionRewardSource.xlsx行3416（Id282061，Content箱20、View五项）匹配，实际展示箱20。GiftDetailUI既有显示过滤会隐藏充值经验，不把五项协议数据与四个可见图标数机械相等。初开异步绑定前可能短暂空奖励，以实际数据绑定和稳定画面判定。
- **真正箱信息入口已核**：现成RewardItemUI._tipButton是Unity Button；正常pointer事件后，DeepUI.UIBubbleTipNew的Root/centre_other/Info进入rewardReview预览。读取实际_data.id/value、IsNeedTips和两个回调存在性，未绑数据或handler返回不能单独证明完成。礼包及已领BP图标均已从该实际入口进入预览，不需要直接构造ItemData/强开面板冒充原入口。
- **三语新结果**：英、俄、阿BP与礼包实际页面已补查，正常RTL和投放数量保留截图。阿语装备图纸也存在裁切：完整卡片滚到底、未被外层视口遮挡，Truncate/2行，visibleChars76而textLength82；其余四项字数相等。另俄语箱物品提示标题末尾与信息按钮重叠。两张反馈共四图在线回读/逐图下载打开与字节校验完成；原两图保留，新增失败已播报。原cn和持久偏好已恢复。历史只说阿语高度可疑的条目已被本次实际渲染证据补足。
- **履约边界仍独立**：GM解锁轨不是实际支付；礼包展示不是订单履约。开发购买GM可能触发全盟礼物、邀请码关联通知和付费邀请等副作用，先核当轮实际联盟/邀请关联/门槛；不能把RegisterPlayerCmd等同绝对仅改个人资产。未排除共享影响前不执行购买GM，不用addasset替代礼包履约。

## 2026-11-12 礼包测试履约补验

- **授权与边界**：核实际联盟为0、城堡低于付费邀请门槛、服务端邀请关联UseCode确为空后，使用现成`buyGiftTest`的唯一合成订单测试正常paid-callback/SendGift核心。Channel为Test，不经过外部SDK或真实支付网关。该GM绕过自然下单资格/限购拒绝，不把测试核心通过扩大成真实支付链通过。可选isOAP参数只要存在就为true，不能用字符串false表示关闭，应省略该参数。
- **实际结果**：正式条件变体282061履约箱+20，购买记录0→1；有意重放同一订单一次，服务端has-notify防重早退，有效观察窗内奖励通知仍仅1次、资产和进度不增。正常重登保留；达到BuyLimit后CanPurchase=false，正常OpenByGiftIds不再展示该礼包。不要因GM返回空成功消息就宣称到账，必须同时核Ntf、库存及持久化。
- **进度星语义**：View中的1100144是“超值礼包购买进度”，不是背包道具漏发。Type28走BuyNewValuePackGift，AddAssets后按Param1增加NewValuePackMgr.Cnt并发NewGreatValueGiftCntNtf。本次实际正常登录回包计数0→履约通知1，同单重放和重登保持1；不应按GetItemCountByID为0报缺奖。
- **购买回执与领奖邮件分开**：直接到账仍会发送cfg18000004购买展示回执。本次实际仅1封；展示奖励位于`content.items[].reward`（IsDisplay=true、4条/4种），根`attachment=null`、可领取附件0。构造器只复制非展示奖励到根附件；不能错误期待根attachment.isdisplay=true，也不能硬定总邮件数0。pendingmail为赛季延迟奖表，不作为购买回执队列的证据。未取购买前邮件快照时不编造新增差值，使用精确本人和实际履约时间窗。
- **透明样例校准**：原示例281061与实际282061正式整行只有ID、对应Reward引用和相反的is_cross条件不同，Type28/Group11/Param1/BuyLimit与奖励全文相同。可保留原计划及哈希后显式记录样例映射；邮件口径按回执/可领附件分别校准，所有独立断言、observable及生命周期边界保留，不能以校准删除未验义务。
- **只读数据库最小化**：先由实际服务配置与精确容器映射核数据库、SID及Mongo实例，再查本人指定字段。连接凭据只在受控进程内使用，不输出URI或整档。Mongo聚合工具若schema标字符串数组但服务要求对象数组，应依据返回错误更正调用，保留错误与成功回执，不用默认客户端值补证。实际内容模块里的null reward应排除，不将其记作额外奖励模块。
- **补验留存**：本次已清箱/FTE/BP/Gift观察器并恢复原cn及持久偏好；按授权保留一期BP和个人测试进度。说明裁切/标题覆盖仍未修复，新材料身份及自然期末/下一期仍未闭环，不将履约通过当整项通过。
