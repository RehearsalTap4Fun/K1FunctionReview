# 英雄觉醒重置（老英雄）验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-12-02）：604 Unity：激活后 0 级无重置入口、预览与实返一致

| 字段 | 内容 |
|---|---|
| featureId | k1-hero-awaken-reset |
| 名称 / 别名 | 觉醒重置、老英雄觉醒、潜能原晶激活、HeroResetPreview、UIHeroWakenup ReLevel |
| 关联需求 / 分支 | NK-11213（604 老英雄返还预览/入口）；同属英雄等级重置 NK-11015/11035/11036（#6 由另一执行者验收） |
| 档案更新时间 | 2026-12-01 +08:00 |
| 最近实际验证 | 2026-12-01 604 版本日 Unity，client 817ece3a，2610 |
| 维护源 / 在线地址 | 本地文件 |

## 再次验收先看

| entryId | 经验 | 证据边界 |
|---|---|---|
| HAR-OLDHERO | 老英雄 = AwakenCfg.ActivateCost 非空（IsOldHeroAwakenSupport），激活前不显示觉醒按钮。图姆纳斯 428：组 101，激活 潜能原晶 1100127×1，L1/L2 潜能石 1100120×40/60。 | 604 |
| HAR-PRECOND | door `herostar <pid> 428 5 0` 后重登才生效；GM addasset 发 1100127/1100120。激活：背包→背包页→潜能原晶→使用→「激活英雄」选英雄→激活→确认（HeroActiveAwakenReq/Ack）。 | 604 |
| HAR-ENTRY | 英雄页右上「英雄」→英雄页签→点卡片→信息→觉醒（WakenupBtn）→UIHeroWakenup；重置按钮字段 m_ResetBtn（ReLevel），预览 UIHeroResetConfirm，确认后 HeroResetAwakenAck + AssetNtf 返还 潜能石（回收）1100176。英雄列表顺序会随星级变化，按截图重新定位。 | 604 |

## 604 第五轮（2026-12-01，NK-11216）

| entryId | 经验 | 证据边界 |
|---|---|---|
| HAR-RESET-COST | game 1bcac0b6 起觉醒重置先扣 ConstConfig 10135825（道具）×10135826（数量），未配置回 22004 ErrCodeConfigError（日志 `awaken reset cost not configured`）。12-01 dataconfig dev 无这两条常量、Item 无 1100182「英雄重置券」，判未通过。复验先查 ConstConfig 与 Item，再看客户端确认框是否展示消耗；同期 #43 NK-11217（等级重置消耗）可能同类。 | 604 r5 未通过 |

## 604 第六轮（2026-12-02，NK-11215 / NK-11227）

| entryId | 经验 | 证据边界 |
|---|---|---|
| HAR-TICKET-1100182 | dataconfig b260eb93 起道具 1100182「英雄重置券」与 ConstConfig 10135825/10135826=1100182×1 已进 dev；等级重置与觉醒重置确认框都显示券「需要/持有」，不足时确认按钮灰、服务端拒绝并飘「道具不足（券名）」。GM `addasset item 1100182 N` 可发。名称/描述键 item_name_1100182 / item_desc_1100182 不在在线翻译母表（Unity 本次 Play 已加载母表仍显示原始键）→ 判未通过。 | 604 r6 #45 未通过（文案） |
| HAR-LEVEL-RESET-ENTRY | 等级重置入口：英雄页 UIHeroUpgradeOld 主页等级条旁蓝色按钮 `Root/Buttom/MainPage/HeroLevel/Main/BtnResetLevel`（Lv>1 才出现）→ UIHeroResetConfirm Kind.Level → HeroResetLevelReq/Ack（returnCount=回收 EXP 张数），返还丹尼尔卡 104 计入 mCultivateMap。造场：GM 发 EXP 卡 21110101 后升级。 | 604 r6 |
| HAR-LVUP-FORBIDDEN-CARD | NK-11227：服务端 CanHeroLvlUp 拒吃「真实等级≤1 且只有 1 张」的卡（10452）。KVK 链接英雄（KvkLinkedHeroId≠0）的 Level 是共享等级、真实等级看 LinkedHeroOriLevel → 把被链接的原英雄升级即可构造「显示 Lv4、真实 1 级、单张」。客户端 HeroResetPreview.IsForbiddenLevelUpMaterial / RemoveForbiddenLevelUpCost 可直接调用核对；直发旧式请求被拒为 errCode 20（锁定校验先命中）。 | 604 r6 #50 通过 |
