![Nietono 游戏库、Ever17、Remember11 与寒蝉两篇的双屏预览](Nietono_Dual_Preview.png)

# Nietono for Nintendo DS

用一个启动器打开 Nietono 和已转换的 NDS PyMO 游戏。选中游戏后，上屏会显示封面、目录和引擎类型。蓝色 PyMO 调用内置 NDS CPyMO，红色 Nietono 使用原生运行时。

[下载启动器与对应源码](https://github.com/misakirere945-oss/Nietono/raw/refs/heads/main/Nietono_Dual.zip) · [查看双屏原图](Nietono_Dual_Preview.png)

## 安装与操作

1. 备份旧启动器和存档，将 `Nietono.nds` 放到卡上，合并 `_nds` 文件夹。源码目录 `Source` 无需复制到卡中。
2. 保留已有游戏目录。Nietono 示例为 `/nietono/remember11/game.ndp`，PyMO 示例为 `/pymo/games/ever17/gameconfig.txt`。请保留整套 NDS 缓存、字体、剧本与影音文件。
3. 上下选择、左右翻页，按 A 或 START 启动。触摸选中后再点一次进入，SELECT 重新扫描。

## 兼容范围

本次在 melonDS 中验证了 Ever17 开场正文与快速存读、寒蝉出题篇和解题篇的章节选择，以及 Remember11 测试场景的菜单、分支和存读操作。完整剧情及全部影音仍需验证。下载包不含游戏数据。

作者 Shana · 标志绘制 PF平凡橙 · 上游 [NDS CPyMO / Blueteemo](https://github.com/Blueteemo/CPyMO-Ports) 和 [CPyMO](https://github.com/Strrationalism/CPyMO)。源码及许可见压缩包内 Source 目录。

## KRKR 移植标准与开发手册

以下 KNDS 草案与主机端工具独立版本化。工具不会自动将任意 KRKR 游戏转换为可运行的数据包。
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

新写的本仓库文档、合成示例和独立主机工具使用 MIT。双引擎压缩包中的源码与美术按各自许可和署名说明分发。继承或修改 CPyMO 引擎时，须保留其 AGPL-3.0-or-later 及第三方许可，不能用本仓库 MIT 文件替换原许可证。见 [NOTICE.md](NOTICE.md)。
