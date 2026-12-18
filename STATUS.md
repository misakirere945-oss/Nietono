# 实现状态

本状态表比宣传描述优先。规范版本：0.1.0-draft.1。

| 项目 | 当前状态 | 证据或边界 |
| --- | --- | --- |
| 当前魔夜版本源码核对 | 已完成本轮静态核对 | audit/baseline.json；仅列已读文件，非全篇再测试 |
| 项目 / IR / 资源 / 验收 Schema | 已实现 | schemas/；JSON Schema 2020-12 |
| KAG 指令清点 | 已实现受限词法扫描 | scan；不展开宏、不执行 TJS |
| 文件摘要、路径、分支、源码位置预检 | 已实现 | validate；受 tests/ 覆盖 |
| IR 主机参考流程执行 | 已实现子集 | simulate；13 类操作，不渲染 |
| 合成示例与两条分支 | 已实现 | examples/minimal；无第三方游戏素材 |
| release 静态契约检查 | 已实现 | 只核对声明、摘要和证据文件，不能验证证据真实性 |
| 任意 KAG/TJS 前端编译器 | 待实现 | 旧 full_compile.py 为魔夜特化，不是本规范前端 |
| 游戏适配器加载与沙箱 | 待实现 | adapters/README.md 是接口提案 |
| 通用 NDS IR 解释器 / emitter | 待实现 | 不能让现有魔夜本体直接读取 project.json / ir.json |
| 数据驱动的通用 UI / 鉴赏 / 书架 | 待重构 | 魔夜已有可工作的特化实现 |
| 通用资源编码与打包 CLI | 待实现 | 旧 NPA4/NMS1 属 legacy 接口 |
| 标准化完整画面参考渲染器 | 待实现 | 合成契约示例不是图形仿真器 |
| NTR / TWL 性能认证 | 未运行 | 配置预算不是实测数据 |
| 第二部 KRKR 游戏的端到端验证 | 未运行 | 是标准转为稳定版前的必要条件 |
| GitHub 远程发布 | 公开仓库已建立，初始文件已上传 | [misakirere945-oss/Nietono](https://github.com/misakirere945-oss/Nietono)；在线 CI 与预发布结果见仓库页面 |

本仓库可作为让其他 AI 立即理解任务边界、提交适配器和验证 IR 的起点；尚不能凭这些文件把任意 KRKR 游戏一键移植完成。
