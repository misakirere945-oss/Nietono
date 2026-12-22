# Nietono for Nintendo DS

[返回平台列表](../../README.md) · [下载 NDS 双引擎版及源码](https://github.com/misakirere945-oss/Nietono/raw/refs/heads/main/Nietono_Dual.zip) · [校验值](../../SHA256SUMS.txt)

适用于 Nintendo DS、DS Lite 和 DSi。下载包内含启动器、TWiLight Menu++ 封面和对应源码。游戏需另行准备。

## 安装

1. 备份旧启动器和存档。把 `Nietono.nds` 放到存储卡，使用 TWiLight Menu++ 时将 `_nds` 合并至卡根目录，保留其他文件。
2. 按下表放置完整游戏文件夹。已有 NDS 版 PyMO 游戏可留在原位置，保留字体、缓存、剧本和影音文件。
3. 打开 Nietono，选中游戏。上屏红色标记代表 Nietono，蓝色代表 PyMO。

| 游戏 | 卡上的入口文件示例 |
| --- | --- |
| Remember11 | `/nietono/remember11/game.ndp` |
| Ever17 | `/pymo/games/ever17/gameconfig.txt` |
| 寒蝉鸣泣之时·出题篇 | `/pymo/games/higurashi_question/gameconfig.txt` |
| 寒蝉鸣泣之时·解题篇 | `/pymo/games/higurashikai/gameconfig.txt` |

## 游戏库操作

上下选择，左右翻页，A 或 START 启动，SELECT 重新扫描，B 查看关于。触摸时点一次选中，再点一次启动。

![双屏运行截图](../../Nietono_Dual_Preview.png)

## 兼容记录

在 melonDS 的 DS 模式下，Ever17 已验证开场正文与快速存读，寒蝉两篇已验证标题至章节选择，Remember11 测试场景已验证菜单、分支、存读档和返回游戏库。测试范围未覆盖全篇或所有设备。

如提示缓存无效，请检查是否使用转换好的 NDS 包，并确认目录没有多套一层。当前版本不直接读取手机 PyMO 包或 ONS 脚本。

## 源码

配置 devkitPro 的 NDS 工具链及 DEVKITPRO 环境变量后，在解压目录执行 `python3 Source/runtime/build.py`，输出为 `Source/runtime/Nietono.nds`。
