# 骑士徽章：验收经验档案

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-25）：603 Unity 通过：单升/批量一请求/置灰/上限/切换/连点/999 上限/三语

| 字段 | 内容 |
|---|---|
| featureId | k1-knight-badge |
| 名称 / 别名 | 骑士徽章、勋章、Badge、BadgePop（根 UIBFThood1）、KnightBadgeUpgradeReq、批量升级 |
| 关联需求 | NK-10979（可升 ≥3 次时一键批量升级）/ dev 7af9577d（client）、e188668f（game） |
| 最近实际验证 | 2026-11-25 603 版本日 Unity，2605，通过 |

| entryId | 方法 / 现象 | 状态 | 来源 |
|---|---|---|---|
| KB-ENV | 徽章道具 6000001~6000008 本身即升级材料（每级 1 个，ItemCfg.MaxUse=999，上限 Lv.10000）；等级 0 时用道具「徽章激活」变 Lv.1。GM `addasset <pid> item <id> <n>`。弹窗打开时加道具会即时刷新按钮。 | 已验证 | V603 |
| KB-BATCH | 可升 N≥3 显示 Landscape_ui_txt_2「升级N次」，一次只发一条请求；N 取 min(库存, MaxUse 999, 到上限剩余)；剩 1~2 级显示「升级」单升。用 KnightBadgeUpgradeAck 钩子数回包条数证明「一次一请求」。 | 已验证 | V603 |
| KB-LIST-CLICK | 底部徽章列表项在 ScrollRect 内，单发 pointerClick 不生效，要 pointerDown→Up→Click 全链路并带屏幕坐标。 | 已验证 | V603 |

留存：266846@2605 谦卑徽章 6000001 Lv.10000、诚实徽章 6000002 Lv.1（库存 999）。
