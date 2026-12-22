<p align="center">
  <img src="Nietono_Logo_Star.webp" alt="Nietono · Nietono no Shana" width="640">
</p>

# Nietono

面向视觉小说的跨平台项目。目前有两个独立版本：Android 版用于在手机上集中运行不同引擎的游戏；Nintendo DS 版面向掌机原生运行和游戏移植。

[Android 版](#android) · [Nintendo DS 版](#nintendo-ds)

## Android

**Nietono Engine 0.2.7**

Android 版是多引擎游戏库，导入游戏资源后由相应的运行核心启动。不需要将 ONS、KRKR 或 Android PyMO 游戏转换成 NDS 格式。

**下载：** [APK（arm64-v8a）](https://github.com/misakirere945-oss/Nietono/releases/download/v0.2.7/Nietono-Engine-0.2.7-rc2.apk) · [版本说明](https://github.com/misakirere945-oss/Nietono/releases/tag/v0.2.7) · [源码补丁](https://github.com/misakirere945-oss/Nietono/releases/download/v0.2.7/Nietono-Engine-0.2.7-rc2-source-patch.zip)

### 支持的引擎

| 引擎 | 游戏资源与运行方式 |
| --- | --- |
| ONScripter Yuri 0.7.7beta | ONS 游戏目录，支持横屏及两侧操作键 |
| Kirikiroid2 1.3.9 | KRKR 游戏目录及 XP3 资源 |
| melonDS 1.1 | NDS ROM，上下双屏，支持已移植至 NDS 的游戏 |
| PyMO Android 1.2.0 | 原版 Android PyMO 游戏资源，无需 NDS 转换（实验性） |

Nietono 原生 Android 运行核心尚未接入，现已预留接口。

0.2.7 为预发布版。ONS、KRKR、NDS 已在 Android 16 的 arm64 设备上收到实机通过反馈；PyMO 尚待实机验证。源码补丁不是完整可独立构建的 Android 工程。更新或卸载前请备份存档。

## Nintendo DS

**Nietono 双引擎版 · DS / DS Lite / DSi**

NDS 版用于在掌机上运行已适配的视觉小说，以原生 Nietono 数据包和 NDS CPyMO 游戏为主要支持对象。它并不是 Android 多引擎启动器的移植版。

**下载：** [NDS 双引擎版（启动器与对应源码）](https://github.com/misakirere945-oss/Nietono/raw/refs/heads/main/Nietono_Dual.zip) · [安装、按键与兼容说明](platforms/nds/)

### 支持的引擎

| 引擎 | 当前支持范围 |
| --- | --- |
| Nietono | 原生适配的数据包，如 Remember11 |
| NDS CPyMO | 已转换的 PyMO 游戏，如 Ever17、寒蝉鸣泣之时出题篇和解题篇 |
| ONS / KRKR | 尚不能直接运行原版游戏资源；需要相应的移植与适配 |

![Nintendo DS 游戏库、标题与章节选择画面](Nietono_Dual_Preview.png)

截图来自 melonDS，展示 NDS 版游戏库与上下双屏运行画面。

## 作者与上游

- 项目开发与移植：Shanaᴱᵛᵉʳ¹⁷
- 美术与界面设计：PF平凡橙
- 测试与反馈：黑漆漆的炸弹魔
- NDS 直接上游：[NDS CPyMO](https://github.com/Blueteemo/CPyMO)，千岚之夏（Blueteemo）维护

感谢 PyMO、[CPyMO](https://github.com/Strrationalism/CPyMO)、ONScripter Yuri、Kirikiroid2、melonDS 及各位上游贡献者。

本仓库的许可范围见 [NOTICE.md](NOTICE.md) 和 [UPSTREAM.md](UPSTREAM.md)。第三方引擎适用各自的上游许可；Android 源码补丁尚未包含全部原生库的完整对应源码。项目不提供未授权的游戏资源。
