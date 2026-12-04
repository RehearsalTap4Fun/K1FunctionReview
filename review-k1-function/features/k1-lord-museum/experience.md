# 领主的博物馆 / 景观（收藏品）验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-12-01）：604 Unity：百分比格式与四景观属性名中英俄阿通过；槽位遮挡与阿语镜像点击见档案

| 字段 | 内容 |
|---|---|
| featureId | k1-lord-museum |
| 名称 / 别名 | 领主的博物馆、景观、收藏品、Landscape、UILandscapeMain、LandscapeMgr、BuffProperty 属性名 |
| 关联需求 / 分支 | NK-11114（604 百分比预览）、NK-11082（604 升级弹窗属性名）；dev |
| 档案更新时间 | 2026-12-01 +08:00 |
| 最近实际验证 | 2026-12-01 604 版本日 Unity，client 817ece3a / config 5f4c1e17，本人 2610 |
| 维护源 / 在线地址 | 本地文件 |

## 再次验收先看

| entryId | 经验 | 证据边界 |
|---|---|---|
| LM-ENTRY | 入口 `UI.UILandscapeMain.OpenSelf()`（与主城建筑点击同一入口函数）。激活：GM addasset 景观道具（月亮井 21100003、圣狮雕塑 21100004、狩猎神龛 21100006、金叶树 21100007、王城铸币院 21100015）后点待激活礼盒；升级/加进度：详情弹窗 UILandscapeDetailPop 的 ActionBtn，结果弹 UILandscapeLvUpPop/ProgressUpPop。状态读 `LandscapeMgr.GetOwnedInfo(lid)`。 | 604 |
| LM-SLOT-OVERLAP | 激活后模型会遮挡相邻槽位：SlotItem_02 的点击区被金叶树 Icon_05 盖住，rclick SlotItem_02 会打开金叶树。按截图坐标点模型本体（tapxy，月亮井约 266,760；金叶树 266,1080；狩猎神龛 546,900；圣狮雕塑 840,700），阿语 RTL 下 X 镜像（1080-x）。 | 604 |
| LM-KEYBUFF | 四景观（4/5/7/8）Lv4 起关键属性 11007/50019/20502/11500，名称 key 由 NK-11082 补到 BuffProperty string1；Lv4→5 升级弹窗即可见。属性名多语言以 Unity tsv 为准（阿语金叶树 Vip_property_11500 于 12-01 前已修正）。 | 604 |
| LM-FMT | NK-11114：LandscapeMgr.FormatBuffValue 百分比与 K/M 保留 2 位去末尾 0；俄语百分比逗号小数、数值单位点小数为既有差异。 | 604 R1 |
