# Android 16KB 静态检查脚本

- scriptId: k1-android-16kb-archive-check
- 路径：check_android_16kb.py
- SHA256：b3aafad326f7435bf7da0539acbb923097f2a024a1f1600c3ac02e887b10d093
- 宿主：Python 3 标准库，无第三方依赖；输入 APK 或 AAB ZIP。
- 必填参数：archive 文件路径；--output JSON 文件路径。单位：字节，页大小固定16384。
- 使用：python check_android_16kb.py <archive> --output <result.json>
- 开始状态：已确认来源、完整下载或节点留存的最终产物；先复制脚本到本轮临时目录，再绑定路径。
- 输出：文件 SHA256、SO 的 LOAD/RELRO、旧 Google native/DEX bridge 是否残留；失败退出1，通过退出0。
- 边界：只把64位库纳入16KB失败列表；RELRO非16KB边界但所在LOAD没有后续可写数据时单独视为无尾部冲突。不是Google官方扫描器；不覆盖设备运行、账号业务或 APK ZIP 页对齐，须另外执行官方 zipalign 和签名校验。
- 副作用：只读输入，创建/覆盖用户指定输出 JSON；不发送请求，不修改包，不消耗游戏资产。停止可中断进程；失败先检查结果和输入身份再重跑，输出按本轮证据策略保留。
- 实际验证：2026-12-07，逐字相同脚本对8973旧AAB复现唯一GNU_RELRO失败，对9007最终APK和Mac节点AAB无64位失败；两包43个SO哈希逐项一致。原始来源为私有20261207批次，脚本本身没有账号/凭据绑定。
