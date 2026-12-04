# 皇室宝箱（十分支）：验收经验档案

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-25）：603 Unity（2962）通过：页签切换后入口动画持续播放；十分支建服/建号方法

| 字段 | 内容 |
|---|---|
| featureId | k1-royal-treasure-chest |
| 名称 / 别名 | 皇室宝箱、RoyalTreasureChest、UIMain.RolayTreasureChest、十分支、TABLE_CONFIG_10 |
| 关联需求 | NK-11123（切底部页签后入口动画停止）/ dev 2096c77a |
| 最近实际验证 | 2026-11-25 603 版本日 Unity，本人十分支空服 2962，通过 |

| entryId | 方法 / 现象 | 状态 | 来源 |
|---|---|---|---|
| RC-ENV | 只在十分支服（MRoguelikeTowerMgr.IsTenBranchFeature）出现；选 ServerGroupCfg 组 10 且端口后三位未被主机容器占用的 SID（603 用 2962，2960 已归他人）。新部署空服需用户授权。 | 已验证 | V603 |
| RC-ROLE | 编辑器快速登录只能登已有角色；可用 game 仓库 cmd/console（brew 装 Go 后 `go build -mod=vendor` 输出到运行目录）建号，再快速登录该 pid。新号处于新手引导，door `stage <pid> 6` 让塔防通关数 ≥ RoyalChestOpenLevel(5) 即解锁，初始 chestBag 有宝箱、可开箱 → 入口动画播放。 | 已验证 | V603 |
| RC-CHECK | 入口只在底部「关卡(Train)」页签显示；读 RoyalTreasureChest/ImageIcon 的 Animation.isPlaying 与 time 两次采样判断在推进。 | 已验证 | V603 |

留存：2962 空服与角色 267753（stage 6）。
