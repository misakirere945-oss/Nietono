# Nietono

KRKR → NDS 移植标准与开发手册

**Nietono · 基于 NDS CPyMO 的 KRKR → NDS 通用移植引擎计划。**

当前发布：KNDS 0.1.0-draft.1 标准草案与主机端参考工具。KNDS 是本版协议和命令行工具的内部标识。

名称由项目作者取自夏娜的刀名。Nietono 的直接上游是 [NDS CPyMO（CPyMO for Nintendo DS）](https://github.com/Blueteemo/CPyMO)，由千岚之夏（Blueteemo）维护。

目标是把已经在《魔法使之夜》移植中积累的经验，整理成其他人和 AI 能复用的移植契约：同一套运行时、明确的游戏适配器、统一资源与可核验的验收记录。

当前交付有规范、JSON Schema、源码扫描器、项目校验器、IR 流程参考执行器和合成示例。**本仓库不含通用 NDS 可执行本体，也没有实现任意 KRKR 游戏自动转换。** 魔夜现有专用版保持原样，不受本草案影响。

## 先读什么

| 入口 | 用途 |
| --- | --- |
| [AGENTS.md](AGENTS.md) | AI 接手约束、阅读顺序与真实可执行命令 |
| [docs/01-current-audit.md](docs/01-current-audit.md) | 现有源码的能力、写死项与升级优先级 |
| [docs/02-specification.md](docs/02-specification.md) | 项目、坐标、资源、版本与兼容性标准 |
| [docs/03-importer-and-ir.md](docs/03-importer-and-ir.md) | KAG/TJS 边界、适配器和 IR 语义 |
| [docs/04-rendering.md](docs/04-rendering.md) | 合成、缩放、色彩、轨道与降级策略 |
| [docs/05-runtime.md](docs/05-runtime.md) | 双屏、菜单、存档、历史、声音契约 |
| [docs/06-ai-porting-manual.md](docs/06-ai-porting-manual.md) | 从接入一部新游戏到验收的操作手册 |
| [docs/07-testing.md](docs/07-testing.md) | 验收证据与性能检查要求 |
| [docs/08-roadmap.md](docs/08-roadmap.md) | 将魔夜专用代码提炼成通用引擎的实施顺序 |
| [docs/09-publishing.md](docs/09-publishing.md) | GitHub 仓库与预发布操作 |
| [docs/10-legacy-formats.md](docs/10-legacy-formats.md) | 已有 NPA4/NMS1 接口记录与迁移边界 |
| [docs/11-sources.md](docs/11-sources.md) | 原始资料和源码核对依据 |
| [STATUS.md](STATUS.md) | 已实现、待实现与不可宣称事项 |

## 五分钟运行参考工具

要求 Python 3.11+。在仓库根目录执行：

```sh
python -m pip install -r requirements.txt
python tools/knds.py doctor
python tools/knds.py scan examples/minimal/source --out reports/inventory.json
python tools/knds.py validate examples/minimal/project.json --out reports/preflight.json
python tools/knds.py simulate examples/minimal/project.json --choices 0 --out reports/left.json
python tools/knds.py simulate examples/minimal/project.json --choices 1 --out reports/right.json
python -m unittest discover -s tests -v
```

示例的两条路线必须分别得到 `route=left` 和 `route=right`，并解锁 `demo.completed`。参考执行器不画图、不发声、不测 NDS 帧率。

下面的命令**应当失败**，因为示例尚未接入 NDS 后端，设备验收也没有运行：

```sh
python tools/knds.py validate examples/minimal/project.json --release
```

预期退出码为 `4`。主机校验成功不等于可以发布为“通用引擎完成版”。

## 总体架构

```mermaid
flowchart TD
  A[可读 KAG 与资源] --> B[指令清点与游戏适配器]
  B --> C[带源码位置的统一 IR]
  C --> D[能力检查与资源编译]
  D --> E[通用 NDS 运行时]
  C --> F[参考执行与对照检查]
  E --> G[模拟器与真机验收]
  F --> G
```

常见功能进入通用层；作品特有宏、插件和自定义 UI 进入适配器或皮肤。遇到不能表达的指令，应报告并阻止相关发行，不能静默删除。

## 范围与署名

发起与项目移植：Shanaᴱᵛᵉʳ¹⁷；测试与问题反馈：黑漆漆的炸弹魔。
直接上游：NDS CPyMO（千岚之夏／Blueteemo）。上游继续基于 CPyMO 与 PyMO，保留原作者和贡献者署名。

完整来源、基线和许可范围见 [UPSTREAM.md](UPSTREAM.md)。

新写的本仓库文档、合成示例和独立主机工具使用 MIT。未捆绑现有引擎源码、SDK、模拟器、游戏素材、DLL 或用户存档。继承或修改 CPyMO 引擎时，须保留其 AGPL-3.0-or-later 及第三方许可，不能用本仓库 MIT 文件替换原许可证。见 [NOTICE.md](NOTICE.md)。
