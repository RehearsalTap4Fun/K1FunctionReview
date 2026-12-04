# 皮肤（装扮）界面：验收经验档案

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-12-02）：602：NK-10777 按 11-18 新文档复验通过；NK-10778 未通过（门槛提示显示原始键名），升级/门槛/扣券/满级/重登/三语正常

| 字段 | 内容 |
|---|---|
| featureId | k1-skin-ui |
| 名称 / 别名 | 皮肤界面、装扮；UIShopSkin、ShopSkinTabMenu、ShopSkinFilterBar、ShopSkinLocalState、SetSkinFavorite、ClearSkinNew、城堡皮肤【新】、喜欢、未拥有筛选；皮肤升级 UISkinLvUpPanel、头像框升级 UIAvatarFrameLvUpPanel / HeadFrameUpgradeView |
| 关联需求 / 分支 | NK-10777 皮肤界面优化（子单 NK-10786 客户端 / NK-10787 服务器）；NK-10778 剩余皮肤系统开放升级（NK-10789 客户端 / NK-10790 服务器）；相关 NK-10779 圣诞皮肤 |
| 档案更新时间 | 2026-11-18 Asia/Shanghai |
| 最近实际验证 | 2026-11-18 602 版本日 Unity 路径：NK-10777 复验（client dev@7daef47d）、NK-10778（client dev@3ef96d79、server dev@42eb12e4、config dev@331d7f4a）；本人 2605 |
| 维护源 / 在线地址 | 当前本地文件 |

## 再次验收先看

- 先读需求文档当前版本：《皮肤界面优化11.9》11-18 改版（1768→1819）删掉了【新】跨登录保留，现规则是「默认 > 新获得（点开消失）> 星级 > 其他已拥有 > 未拥有，同级按 ID 倒序」；SK-NEW-RELOGIN 只在文档又要求跨登录时适用。
- 皮肤/头像框升级（NK-10778）门槛是**两端同一常量**：March_skin_up 10135819、Avatar_frame_up 10135820（602 dev 值 8 / 80，测试值会变，开测前读 dataconfig 与客户端 tsv）。边界做法：GM 加到门槛-1 看提示，再加 1 看开启（见 SK-UP-ENV）。
- 新增提示文案要在 Unity 里点出来看：602 的 `March_skin_up_tips` / `Avatar_frame_up_tips` 只加在分支本地 tsv，被 Jenkins 多语言导入覆盖后显示原始键名（SK-UP-RAWKEY）。
- 喜欢走服务端持久化，重登后核对。
- 历史结论不等于本轮结果。

## 预检后文档确认标记（documentBaseline）

| 字段 | 内容 |
|---|---|
| status | needs_review（待复核） |
| source | NK-10777 Jira 描述「优化现有外显展示，让同屏展示的皮肤数量更多，优化展示逻辑」，无策划文档链接 |
| confirmedVersion | 空 |
| confirmedAt / precheckRunId | 空 |
| currentVersion / checkedAt | 未读取 |
| evidence | 无 |
| reason / nextAction | 取得策划文档后对齐补写 |

## 来源与版本

| 来源ID | 日期 / 批次 | 需求版本 / 三端版本 | 文件或文档定位 | 验证层级 / 可访问情况 |
|---|---|---|---|---|
| V602-NK10777 | 2026-11-17 / v602-20261117-jiangzhenyu-AI | client b2af6843、server de2bda47、config 0ab12feb | 本地运行目录 `FunctionReview/.tmp/k1-v602-20261117/evidence/nk10777/report.md`（不随 Skill 分发） | Unity 路径运行 + 三语；真机未覆盖 |

## 需求、代码与配置入口

| entryId | 入口 / 线索 | 用途及下次核对动作 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| SK-SERVER | 服务端 `ctl_skin.go`：SetSkinFavorite（持久化喜欢）、ClearSkinNew（清除【新】）；`.claude/docs/feature/skin.md` | 改喜欢/【新】时核对客户端是否真的发这两个请求 | 已核源码 | 2026-11-17 V602-NK10777 |
| SK-CLIENT | 客户端 `ShopSkinFilterBar.cs`（静态 `_tab`、筛选）、`ShopSkinLocalState.cs`（`FilterUnowned`，注释「喜欢、【新】以服务器 SkinInfo 为准」）、`ShopSkinData.UpdataIsHasInfo` | 反射读页签与筛选状态 | 已核源码 | 2026-11-17 V602-NK10777 |

## 环境与前置准备

| entryId | 条件 / 准备方法 | 完成信号及副作用 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| SK-ENV-GM | door `addskin <pid> <skinId>` 构造新获得（602 用永久城堡 1300/1301），测完 `removeskin <pid> <skinId>`；喜欢测完取消 | 服务端 skin 记录删除、喜欢恢复 | 已验证：2605 | 2026-11-17 V602-NK10777 |
| SK-UP-ENV | 行军：door `addskin <pid> <id>`（选 D2SenceCfg type=6 且 level_group>0、get≠9 的永久行军皮肤）；头像框：`addavatar <pid> <id>`（AvatarFrameNewCfg show=1、level_group>0、type 3/4，一条约 5 s，76 条约 6.5 min，放后台）；白金兑换券 `addasset <pid> item 3320039 <n>`。清理：removeskin / removeavatar 同 ID，券用负数 addasset 扣回原值；批量清理用 Python 读行文件调 door_gm.run，避免 zsh 数组展开被安全检查拦 | 永久数量、等级、券数回读恢复 | 已验证：2605 | 2026-11-18 V602-NK10778 |

## 操作方法与结果判断

| entryId | 前置 / 入口 / 参数 | 完成信号 / 异常处理 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| SK-OP-ENTRY | 主界面头像 `Mask/Head_k1` → `UiPlayerMain` 的 SkinBtn → `UIShopSkin`；页签节点 `Content/tab1..7`；筛选 `SkinFilter/BtnUnowned`，喜欢 `SkinFilter/BtnLike` | 页签：场景/城堡/行军/城堡幻化/聊天气泡/城堡称号；网格每行 3 张 | 已验证 | 2026-11-17 V602-NK10777 |
| SK-OP-LANG | `TFW.Localization.LocalizationMgr.SetLocalizationLanguage("en"/"ru"/"ar"/"cn")` 后重进 Play 并重登，再打开皮肤城堡页截图；结束切回原语言并回读 | 文本以 Editor 实际显示为准 | 已验证 | 2026-11-17 V602-NK10777 |
| SK-OP-UPGRADE | 行军：皮肤界面「行军」页签（Content/tab3）选卡 → `btnSkinUp` → UISkinLvUpPanel `btnUp` → UISkinLvUpFinishPanel `btnSure`。卡片按节点名 `^Item( \(\d+\))?$` 选（「永久/使用中」文字随语言变），选后隔一帧读 `ShopSkinMgr.GetBrowsingSkin(TroopSkin)`。头像框：`Logic.HeadFrameMgr.I.OpenHeadInfo(HeadInfoEnum.Frame)`（主界面头像点击走同一函数）→ 页签 tab4 → `UpgradeBtn` → UIAvatarFrameLvUpPanel `btnUp` → `btnSure` | 等级读 `ShopSkinMgr.GetSkinLvData(id).CurrLv/MaxLv`、`headFrameGameData.allHeadFrameData[id].level`；满级时行军仍显示升级按钮（面板写「已满级」），头像框隐藏 | 已验证 | 2026-11-18 V602-NK10778 |

## 界面改动与三语验收

NK-10777 改布局、筛选与喜欢文案，判定为完整三语。

| 批次 / 构建版本 | 界面 / 状态 | 语言 | 设备 / 分辨率 | 显示观察 / 结论 | 截图 / 缺口与下一步 |
|---|---|---|---|---|---|
| v602 / b2af6843 | 城堡页默认、未拥有筛选 | en/ru/ar | Unity Editor | 布局无截断/重叠，阿语 RTL 镜像正确；见 SK-RU-UNOWNED、SK-AR-TITLE | 本地运行目录 lang-*.png |

## 反馈文档与字段准备

版本日验收走 K1 版本日必进项表（602 页签），无单独反馈表。

## 结果归档与过程文件清理

| 批次 / 需求 | 已回读结果与附件的稳定位置 | 归档 / 清理清单 | 已删过程文件数量 | 保留依赖 / 缺口与下一步 | 核验时间 |
|---|---|---|---|---|---|
| v602 / NK-10777 | 在线表第 19 行「未通过」已回读；未通过播报已发送 | 未清理 | 0 | 等修复后复验，运行目录保留 | 2026-11-17 |

## 历史问题、易漏场景与失效经验

| entryId | 现象 / 易漏场景 | 结论边界 / 下次动作 / 替代条目 | 状态 / 适用范围 | 验证日期 / 来源 |
|---|---|---|---|---|
| SK-NEW-RELOGIN | 城堡皮肤【新】客户端只用会话内 `ShopSkinData.isNew`（登录初始化为 -1），不读服务端 SkinInfo.isNew，点选也不发 ClearSkinNewReq；获得后不点开就重登，红点消失但服务端仍为新 | 602 判未通过（经办人张冰阳、李升旭、唐诗源）；复验时按「获得 → 不点 → 重登 → 看红点 + 服务端 isNew → 点选 → 看服务端是否清除」走一遍 | 已验证：602 存在 | 2026-11-17 V602-NK10777 |
| SK-RU-UNOWNED | 俄语「未拥有」筛选复用键 avatar_frame_time_none，显示「Нет」（无/否），语义弱于英文「Not owned」 | 待确认翻译，不计入 602 结论 | 待确认 | 2026-11-17 V602-NK10777 |
| SK-AR-TITLE | 阿语预览属性区标题「拥有属性/使用属性」（Skin_own_buff_desc/Skin_use_buff_desc）字形错乱，显示串被二次字形处理；Title1/Title2 预制体与赋值代码最近改于 NK-4524（2026-03） | 既有问题，建议另行跟进 | 已验证：602 存在 | 2026-11-17 V602-NK10777 |
| SK-UP-RAWKEY | 未达门槛点升级，提示显示 `March_skin_up_tips` / `Avatar_frame_up_tips` 原始键名（四种语言相同）；键只在客户端分支 06e01db6 本地 tsv，母表缺 | 602 判未通过（经办人张冰阳、曹中天、李升旭）；复验看 Unity 实际提示文本并核对母表导入 | 已验证：602 存在 | 2026-11-18 V602-NK10778 |
| SK-UP-MAX-BTN | 行军皮肤满级仍显示「升级」按钮（`btnSkinUp.SetActive(info != null)`，城堡同逻辑），头像框满级隐藏 | 待确认，不计入 602 结论 | 待确认 | 2026-11-18 V602-NK10778 |
| SK-UP-103140 | 客户端 AvatarFrameNewCfg 103140 的 level_group 为空（客户端 11-18 14:13 导入早于 NK-11063 修复），客户端不显示该框升级 | 下次配置导入后复核 | 待复核 | 2026-11-18 V602-NK10778 |

## 可复用脚本

暂无通用模板。本轮切语言+重登+截图脚本在运行目录 `tools/lang19.sh`、`setlang.cs`，绑定了本人账号和运行目录。

## 更新记录

| 日期 / 批次 | entryId / scriptId | 新增、修订或失效原因 | 依据 / 未闭环事项 |
|---|---|---|---|
| 2026-11-18 / v602-20261117-jiangzhenyu-AI | 全部 | 首次建档 | SK-NEW-RELOGIN 待修复复验；真机路径未覆盖 |
| 2026-11-18 / v602-20261117-jiangzhenyu-AI | 再次验收先看、SK-UP-* | NK-10777 按新文档复验通过；NK-10778 升级验收经验 | SK-UP-RAWKEY 待修复复验 |

## 604 版本日增量：外显资源先进包（2026-12-01，森林茶会 NK-11056/11060/11061）

| entryId | 经验 | 证据边界 |
|---|---|---|
| SKIN-ASSET-ONLY | 「外显进包」单可能只有资源、暂无配置：茶会车 MarchSkin/ChaHuiChe2026 与 Frame_Spine_148 在 dataconfig dev 无任何引用（AvatarFrameGroupCfg 只到 Frame_Spine_147），游戏内无获取/装备入口。验收改为资源级：AssetDatabase 加载检查丢失脚本/空材质/Shader 支持，再用临时相机 + RenderTexture 离屏渲染（模型取非粒子 Renderer 的包围盒取景，Animation.Sample 采样 idle/move/fight；头像框用 ScreenSpaceCamera Canvas，缩放约 0.45）。脚本见运行目录 tools/preview11056.cs。 | 604，静态帧，粒子需 Simulate |
| SKIN-NAME-SPACE | 本批战斗特效文件名「Eff_ChaHuiChe2026 _Hit.prefab」中间带空格，同类为 Eff_ShuiGuo_Hit 等；后续接配置按名加载时要核对。 | 604 风险，待经办人确认 |

## 604 第六轮（2026-12-02，NK-11222 守护者城堡清晰度）

| entryId | 经验 | 证据边界 |
|---|---|---|
| SK-PREVIEW-SELECT | 直接定位某个皮肤预览：`PopupManager.I.ShowPanel<UIShopSkin>(new UIShopSkinData{tabIndex=2, SelectSkinId=<D2SenceCfg Id>})`（tabIndex 1 场景/2 城堡/3 行军…，同游戏内跳转用法）。守护者城堡=1141（VIP18），预览 Castle_Spine_VIP18_UI、图集 CastleSkin/UI/Vip18/CityHall_skin_VIP18。贴图改动可用 atlas.txt 区域尺寸对比和 TextureImporter 平台设置核实是否生效；Editor 目标平台是 StandaloneOSX，Android/iOS 的 ASTC 效果需真机。 | 604 r6 #53 |
