# 工程根目录与读写边界

所有阶段在选择工程、切换分支、部署或写入任何文件前读取。FunctionPreview 指包含本技能的仓库根目录（`review-k1-function/` 的上一级）；预检缓存、临时文件和报告写在它的 `.cache`、`.tmp`、`reports` 下。

## 工程根目录由用户本轮提供

以下工程根目录规则同时适用于 Windows、macOS 和 Linux，Windows 不使用固定盘符路径作为默认值。

每轮开始、读取功能经验或选择工程前，先从用户本轮明确提供的路径取得 K1 工程根目录；用户本轮明确要求沿用此前已确认的路径时才可复用。未取得时询问用户；在收到路径前只推进不依赖本地工程的工作。不得把技能仓库位置、当前工作目录、环境变量、历史报告或功能经验中的路径当成用户提供的工程路径，也不得自行采用系统默认目录。用户提供路径后，核验其下的 `K1Client/k1_client`、`K1Game/game`、`K1Dataconfig/dataconfig` 及所需 Unity 工程目录，并记录解析后的绝对路径；仅将确认的工程根目录作为 `K1_PROJECT_ROOT` 传给本轮脚本进程，不改写用户的持久环境配置。Unity 的 `-projectPath` 取确认的 Client 路径下的 `client` 目录。目标分支不在指定工程目录时，不得擅自改用无关的本地克隆；运行阶段默认在指定原工程中准备目标版本，只有用户明确指定时才使用隔离运行工程，无法准备时继续远端快照可完成的核查，将依赖目标分支 Unity 工程的操作标为待准备。报告列明用户提供的工程根目录、三端路径和实际 Unity `-projectPath`；不一致的运行结果不得记为本轮指定工程的验收证据。引用文档中的旧机器绝对路径仅为示例，不能覆盖本轮用户提供的路径。macOS 的 `.ps1` 脚本由 `pwsh` 执行；见 [macOS 安装与首次配置](macos-setup.md)。

## 各阶段的读写边界

功能预检阶段正式 K1 仓库只读，远端信息只通过 FunctionPreview 隔离缓存取得。运行阶段仍不得修改业务源码或正式配置，但可在用户指定的原验收工程中准备目标分支。**Unity 验收默认复用用户原编辑器，开始验收时按原编辑器无需保留改动处理**；不为保留原编辑器状态而复制工程、创建运行工作树或另开 Unity，也不重复询问是否保留。需要时可停止 Play、重载或重启该编辑器；只有用户明确指定隔离工程或额外实例时才另建。多角色前置与辅助角色操作优先使用服务器 console，Unity 负责实际界面验收；具体操作见 [Unity 路径](runtime-client-modes.md#unity-路径)。

功能预检产生的 Git refs/objects、锁、LFS 对象、临时文件和报告只能写入本技能所在 FunctionPreview 项目根目录的 `.cache`、`.tmp` 或 `reports` 子目录。运行阶段默认在用户指定的原验收工程中 fetch、checkout、switch 和构建，并核对目标提交；不因原编辑器有改动而自动创建隔离副本。原编辑器的未保存场景、Prefab 和运行状态按无需保留处理，不要求验后恢复。先核对 Git 工作区状态，保留与验收无关的已有源文件改动，避免覆盖、整仓 reset、clean 或擅自 stash；这与复用原编辑器是两个边界。额外允许按用户逐项确认结果最小更新指定原策划文档及其变更记录；原文档位于正式 K1 仓库内时仍按文档边界处理。

功能预检禁止在正式 K1 仓库执行 `fetch`、`pull`、`checkout`、`switch`、`reset`、`clean`、`stash`、`add`、`commit`、`merge`、`rebase` 和 Git LFS 命令；也不编译、启动、部署、导表或运行验收。运行阶段不沿用这条切分支禁令；原编辑器状态按上述默认处理，仍不得丢弃与验收无关的源文件改动、擅改业务代码或发布线上热更。独立的版本日验收后修复仅在指定客户端/服务器工种、已核实目标分支与问题范围内允许改业务代码；其余边界见 [修复工作流](version-day-fix-workflow.md)。

运行阶段及独立环境任务的明确例外：可在已获授权的服务器/账号范围内使用 Unity、正常业务请求、现有 GM、故障模拟和测试部署任务；用 `scripts/jenkins_environment_workflow.py` 执行已授权的线上备份 → 钉钉 DownKey → 本人测试服导入重建 → 运行校验；只部署已有 Key/空服时仍可使用 `scripts/jenkins_test_environment.py`。两者读取项目本地连接配置。探针和隔离测试写入 FunctionPreview，禁止借测试任务修改正式业务源码、清理与本轮无关的用户文件或发布线上热更。清档、导入、改时间依照实际已获授权范围分别记录，不从“允许部署”推导清除数据的权限。Unity 自身产生的资源/缓存变化如实披露，不擅自回滚。

功能预检的网络 Git 写入仅由 `scripts/prepare-remote-snapshots.ps1` 在 FunctionPreview 远端缓存中执行；预检的 LFS fetch/smudge 仅由 `scripts/export-git-file.ps1 -MaterializeLfs` 在该缓存中执行。运行阶段的目标分支准备按上面的安全边界执行，不借预检脚本限制而停止必要的切分支。

## 经验档案与过程文件

经验维护的文件写入例外：按 [经验读写规则](feature-experience.md) 更新本 Skill 的 `features/` 索引与档案，及已走通流程所需的 `features/<featureId>/scripts/` 模板和说明；既有公共执行脚本只引用，不因记录经验而自动改写。原始截图、回执、身份绑定执行副本仍保存在 FunctionPreview 的 `.tmp` / `reports`，不随 Skill 分享。此例外适用于静态与运行阶段的经验归档，不授权静态阶段执行运行脚本，也不改变三端正式仓库只读边界。

运行过程文件按[归档与清理规则](runtime-artifact-cleanup.md#按任务收尾)逐文件清理。仅登记并已核实归属的[临时 Unity 工程](runtime-artifact-cleanup.md#unity-临时工程复用与回收)和[专属缓存](runtime-artifact-cleanup.md#unity-临时缓存收尾)可按各自规则整目录回收。复用原编辑器不授予删除其工程、缓存或 Hub 记录的权限。正式证据、用户原件和其他任务文件继续保留。
