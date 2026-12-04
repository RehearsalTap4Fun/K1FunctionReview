# 客户端编译与SDK依赖：验收经验档案

**历史证据范围**（历史批次的范围记录，不是本轮验收结论；档案更新 2026-11-04）：正式合入及Config/I18N#1336后Unity真实脚本编译/程序集加载1断言通过；需求文档确认标记待复核，资源及游戏业务另验

|字段|内容|
|---|---|
|featureId|k1-client-compilation|
|关联需求|NK-10906，600-31；dev无效TGS.SocketIO引用|
|更新时间/实际验证|2026-11-04，Asia/Shanghai；S1 Unity编译断言1/1通过，需求文档标记仍needs_review，不宣称完整双路径验收|

## 文档基线与来源

documentBaseline.status=needs_review；NK-10906存在明确自定义复现/预期字段，不能因description为空误标jira_title。来源为本轮保存的全部字段及编译报告，未倒填预检确认标记。

S1：FunctionPreview/.tmp/k1-600-resume-20261104-2155/runtime/600-31/published-20261104-compile/{summary.html,runtime-result.json}，actual-compile-proof.json及server-cases/60031/requirements-source.json。证据留使用者本机，不随Skill分发。正式客户端8cf23be8182586bb14ecfbf34efbc60384d8fa13，源91c7f8ad，Config/I18N #1336，tgs.basic6.11.2-1；原工程分支和既有改动保留，使用同仓detached工作树。

## 稳定经验

|entryId|结论/方法|状态、适用条件和边界|验证日期/来源/下次动作|
|---|---|---|---|
|CC-REQ-01|Jira description为空时仍须读*all及字段名称映射，核customfield_12000/10206/10207和关联来源|已验证：10906有明确编译预期；不能从当前实现倒推产品规则|2026-11-04/S1；复验先核原字段版本|
|CC-COMPILE-01|正式合入已删除LPlayerPower无效using；在6.11.2-1下真实脚本编译64.003737秒、随后全部程序集加载，CS编译错误0|已验证：Unity编辑器脚本编译，不以静态删除/旧Editor快照或普通Asset导入成功代替；资源初始导入和其它业务另验|2026-11-04/S1；核新目标源码、真实编译日志、程序集文件及实际实例|
|CC-ENV-01|启动子进程缺Windows标准ALLUSERSPROFILE时，新Editor UPM返回path argument undefined；只为子进程按Windows CommonApplicationData补齐后，实际包解析及编译继续|已验证：本机本轮启动环境；不改系统持久环境、不扩大为所有UPM错误的根因|2026-11-04/S1 environment-recovery-notes.md；遇同症先查日志和环境存在性|
|CC-ENV-02|复制Library的ProjectCache保存原工程绝对路径，首次失败后可能停在Corrupted Library提示；改新自有Library并以batchmode观察启动/编译，保留诊断|已验证：恢复方法与本轮现象；全新Library仍曾复现UPM错误，所以不能单归因缓存，更不能修正式业务源码规避|2026-11-04/S1；副本缓存可重建，原工程/用户数据不清理|

## 脚本与清理

暂无需要新增共享运行模板；使用本技能和Unity MCP现有版本/编译读取方法。身份绑定的启动、取证副本留S1，不迁入共享Skill。编译项无业务/GM/账号/语言写入，无采样器或网络拦截；自有Unity和资源缓存继续供本轮其他项使用，未宣称整轮收尾。经验写入不提交或推送Git。
