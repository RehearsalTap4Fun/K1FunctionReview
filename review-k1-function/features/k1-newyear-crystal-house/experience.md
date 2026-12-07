# 新年水晶屋（元旦活动）功能验收经验档案

- **Feature ID**：`k1-newyear-crystal-house`
- **关联需求 / 分支**：`NK-11159`（父单 `NK-11154`，服务端 `NK-11160`，UI `NK-11161`）/ `dev_NK-11154`
- **策划案**：《元旦策划—新年水晶屋》（`https://alidocs.dingtalk.com/i/nodes/mExel2BLV549Xda9I7p6ZERgWgk9rpMq`，最新验证 `updateTime: 1796280523000`）
- **在线反馈表**：`验收表-tsy`（`https://alidocs.dingtalk.com/i/nodes/kDnRL6jAJM3LAk6LFAynjK04WyMoPYe1`，工作表 `Sheet1` / `st-2bd548cf-87627`；保留第 2 行参考例不变，本功能反馈位于第 3–7 行）
- **最近更新**：2026-12-07（Unity 路径功能验收闭环；Android 基础包 + DLC 热更真机路径留待后续）

## 1. 架构与环境要点

- **热更新活动架构（`ActivitiesDLC`）**：运行时代码位于 `Assets/k1/ActivitiesDLC/Runtime/NewYearCrystalHouse/`（程序集 `K1.ActivitiesDLC.NewYearCrystalHouse`，严禁引用 `Assembly-CSharp`）；预制体与正式美术切图位于 `Assets/k1/ActivitiesDLC/Res/NewYearCrystalHouse/`。
- **Editor 调试与协议注册**：在 Unity Editor 非 `USE_HOTFIX` 模式下，需开启 `K1.ActivitiesDLC.ActivitiesDlcRuntime.EditorSourceContentEnabled = true` 并在打开前调用 `K1.ActivitiesDLC.Protocol.ActivityProtocol.Register()` 注册 `DlcProto_*` 协议，再经 `CrystalHouseEntry.BindActivity` → `RefreshStateAsync` → `ShowAsync` 进入（直接走 `OpenActivityAsync` 会因 `HotUpdateConfig.bUseHotFix == false` 抛出禁用异常）。
- **专属测试服**：个人服 `2964`（`remote-hesen-gs-2964`），角色 `268270`（`ServerGroups=["2964-2965"]`）；主活动 `111590`（`Type=313`）、配套日常任务 `111591`（`Type=9`）、许愿券 `11159001`、礼包组 `111590`、结算邮件 `11159001`。
- **常用 GM 指令（仅个人测试服测试前置）**：
  - 加许愿券：`UI.UIGM.SendGMReq("addasset", true, "item", "11159001", "<qty>")`
  - 推进活动至下一阶段（触发 `OnEnd` 结束态与补发）：`UI.UIGM.SendGMReq("actv", false, "nextstate", "111590")`

## 2. 常见陷阱与防回归检查点

1. **三张卡片切图语义**：`UI_Activity_newyearsjw_k1.png` 为**蓝色未选态**，`UI_Activity_newyearsjw_k2.png` 为**金色选中填充**，`UI_Activity_newyearsjw_k2_choose.png` 为**金色发光外框**（须叠加在 `k2` 之上，不可混用）。
2. **`MiddleBlueBtn1.prefab` 文本偏移**：项目通用蓝按钮内层文本自带容器/偏移，构建按钮时必须统一重置父容器及 `Text` 的 `anchorMin/Max` 与 `TextAnchor.MiddleCenter`，否则“继续开启”会偏上贴边。
3. **长文案与多语言适配（RU/AR）**：
   - 主界面 `Title`（`BannerTitle`）必须限制宽度（`560px`）并启用 `BestFit` + `HorizontalWrapMode.Wrap`，避免俄语/阿语长标题向右/左遮挡顶部许愿券图标与余额。
   - 换轮弹窗消耗栏与主界面开球消耗条必须使用 `HorizontalLayoutGroup` 居中排布，防止俄语/阿语长文案与图标重叠。
   - 切换阿语测试 RTL 时须确保 `CrystalHousePopup` 完全关闭销毁后再重新打开（模拟游戏真实语言切换重启），避免复用旧语言池化实例导致 `UIFlipToos.Awake()` 未按新语言执行。
4. **许愿券图标与文案解耦**：在 `ItemCfg.11159001` 仍为占位图或 Editor 非热更模式未向全局 `LocalizationMgr` 注册外部词条时，重置消耗为活动许愿券应优先保留预制体正式切图 `UI_Activity_newyearsjw_xyq` 及活动包内 `crystal_tickets` 文案。
5. **通用排行榜桥接**：`IActivitiesDlcHostCtx.BindActivityRankReward` 接入 `ActivityRankRewardUI` 与 `UIActivityHitSnowManRank`，当 `111590` 尚未配置 `DisplayReward` 与 `CActvRankSection` 时自动隐藏，配置后自动展示并打开通用榜单。

## 3. 历史验收批次记录

- **2026-12-07（Unity 功能验收，方案 B）**：
  - 环境：`Unity 2022.3.62f2c1` + `remote-hesen-gs-2964`（`game@926d5149c4` + `dataconfig@1650151f9`），客户端提交 `f1dc5baeec9c` → `4281084418f8` → `ce7d9f42a741`（EditMode 21/21 全通）。
  - 覆盖：首次自动赠 10 券、选心愿/锁定、十球阶梯费（1–25 共 96 券）、倍率替换/累加/归 1、末球心愿禁用继续、免费/付费换轮（换轮不计开球累计）、20/100/250 单次批量领奖、奖励记录、道具获取与礼包跳转、中/英/俄/阿四语与 720×1280/1080×1920/1080×2340/3:4 屏适配、活动结束态禁操作与记录保留。
  - 反馈闭环：`验收表-tsy` 第 3–6 行 4 项客户端缺陷全部自修并实机复验通过（`已完成 / 已通过`）；第 7 行配置联动项（`ItemCfg 11159001` 图标与排行榜配置）已标 `已交策划配置` 并写入策划交接文档。
  - 本轮未覆盖：Android 基础包（`INCLUDE_ACTIVITIES_DLC=false`）与独立活动 DLC 下载真机验收（按用户确认方案 B 留待后续）。
