# 召唤阵 / 召唤兽皮肤颜色 验收经验

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-12-01）：604 Unity：行军中改色提示、WndMgr 旧检查吞提示的 A/B 方法、回城改色成功

| 项 | 内容 |
|---|---|
| featureId | k1-summon-altar |
| 别名 | 召唤阵、召唤兽、SummonAltar、SummonPet、行军皮肤颜色、SummonPetSkinColour、3051 有部队在外行军 |
| 关联需求 | NK-11203（604 行军中改色缺少提示） |
| 最近实际验证 | 604 版本日 2026-12-01，Unity，client dev 6a087564，本人 2610：行军中改色提示、A/B 证实修复、回城改色成功 |

## 再次验收先看

| entryId | 经验 | 证据边界 |
|---|---|---|
| SA-ENTRY | door `summonPet <pid> <quality> <lvl>` 给召唤兽；SummonAltarMgr.I.OpenSummonAltarSafely() 打开 UISummonAltar（需主线达 OpenCity 且 isOpen）；左上色块为 SummonAltarItemWidget1，点击发 SummonPetSkinColourReq(Quality,SenceId)。 | 604 |
| SA-MARCH-PRECOND | 造「有部队在外」：大地图空地长按→驻扎（UIMapPopup SendTroop，按钮可能被左侧英雄头像遮挡，直接对按钮发 click）→「出发」；LineupState OutCity/Camp 即服务端 HasOutCityTroop。结束 `callbacktroop <pid>`。 | 604 |
| ERRTIP-WNDMGR-AB | LErrorCodeMgr.AckErrorCodeShowFloatTips 旧逻辑在 `WndMgr.HasUIShowed()` 为 false 时吞提示；本账号常驻 HurtFlyText/GoldFly 使其恒 true，自然无法复现。A/B：临时把 IsShow=true 的项移出 WndMgr.UIs（强制 false）→ 修复版出提示；再从 bypassWndMgrCheckByAck 移除该 Ack 类型 → 无提示；两次后均恢复。其他「提示缺失」类单可复用。 | 604，受控测试，已恢复 |
