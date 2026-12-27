<p align="center">
  <img src="website/hero-nietono-hd.png" alt="Nietono 首页插画" width="100%">
</p>

<p align="center">
  <img src="Nietono_Logo_Star.webp" alt="Nietono · Nietono no Shana" width="640">
</p>

# Nietono

[Windows 电脑版](#windows)　·　[Mac 版](#mac)　·　[Android 手机版](#android)　·　[Nintendo DS 掌机版](#nintendo-ds)　·　[Symbian 塞班版](#symbian--塞班)

Nietono 用来整理和启动视觉小说。电脑和手机可以直接导入多种引擎的游戏目录。DS 掌机版支持原生 Nietono、NDS PyMO 和部分 ONS 游戏，也支持塞班 PyMO S60v3 原包直读（试验性）。独立 Symbian S60 版支持 S60v3 按键机与 S60v5 触屏机，可运行 PyMO 和 ONS。

## Windows

**Nietono PC 0.1.5**　Windows 10 / 11 x64 · 预发布版

[**下载安装版**（EXE，28.5 MB）](https://github.com/misakirere945-oss/Nietono/releases/download/pc-v0.1.5/Nietono-PC-0.1.5-Setup-x64.exe)　·　[**下载免安装版**（ZIP，39 MB）](https://github.com/misakirere945-oss/Nietono/releases/download/pc-v0.1.5/Nietono-PC-0.1.5-win64-offline.zip)

两个版本内置相同的运行器，选一个即可。安装版会在桌面和开始菜单创建快捷方式。免安装版请完整解压后打开 `Nietono.exe`，保留同目录的 `engines` 文件夹和 `WebView2Loader.dll`。

![Nietono PC 0.1.5 游戏库。左侧按引擎筛选，中间显示游戏卡片，右侧查看详情和游玩时长](Nietono-PC-0.1.5-preview.png)

点「添加游戏」选择文件夹或主程序。单击卡片查看详情，双击启动。游戏库会记录每款游戏的游玩时长。

| 游戏类型 | 运行器 | 添加时选什么 |
| --- | --- | --- |
| Windows 游戏 | 游戏自带的程序 | 直接选游戏主程序 `.exe`，避开安装器和更新器 |
| KRKR | Kirikiri Z 1.4.0r2 | 主 `.xp3` 文件或 `startup.tjs`。依赖特定插件的作品可选原版 EXE |
| ONS | ONScripter Yuri 0.7.7beta | 含 `0.txt`、`00.txt` 或 `nscript.dat` 的目录 |
| PyMO | CPyMO 1.1.9 | 含 `gameconfig.txt` 的 PC、Android、S60v3 或 S60v5 游戏目录。APK、SIS 和 SISX 需先解包 |
| NDS | melonDS 1.1 | 单个 `.nds` 文件，或已移植的 Nietono、NDS PyMO 游戏目录 |

添加 **NDS 移植包**时，选含 `game.ndp` 的文件夹，或同时含 `gameconfig.txt` 和 `nds-cache` 的文件夹。首次运行会为这款游戏创建独立虚拟卡。存档保存在卡里，移动游戏目录前请先备份 `card.img`。

安装程序尚未签名。自定义标题栏使用系统 WebView2 运行时。电脑版源码请下载下方的独立源码包。

[版本说明](https://github.com/misakirere945-oss/Nietono/releases/tag/pc-v0.1.5) · [电脑版源码](https://github.com/misakirere945-oss/Nietono/releases/download/pc-v0.1.5/Nietono-PC-0.1.5-source.zip) · [SHA-256 校验值](https://github.com/misakirere945-oss/Nietono/releases/download/pc-v0.1.5/Nietono-PC-0.1.5-SHA256.txt)

## Mac

**Nietono Mac 0.1.1**　macOS 13 及以上 · Apple Silicon 和 Intel · 预发布版

[**下载 Mac 通用版（ZIP）**](https://github.com/misakirere945-oss/Nietono/releases/download/mac-v0.1.1/Nietono-Mac-0.1.1-Universal.zip) · [版本说明](https://github.com/misakirere945-oss/Nietono/releases/tag/mac-v0.1.1) · [源码包](https://github.com/misakirere945-oss/Nietono/releases/download/mac-v0.1.1/Nietono-Mac-0.1.1-source.zip)

解压后将 `Nietono.app` 拖进「应用程序」。点「添加游戏」选择文件夹或 Mac 游戏应用，双击卡片启动。书架会记录游玩时长，也可以按引擎筛选、收藏游戏或更换壁纸。

内置 Kirikiri SDL2、ONScripter-insani、CPyMO 和 melonDS。NDS 移植目录首次启动时自动建卡。[查看 Mac 版游戏目录、兼容范围和存档位置](platforms/mac/README.md)

此版使用本地自签名，未经 Apple 公证，尚未在 Mac 真机验证。系统可能阻止首次启动。

## Android

**Nietono Engine 0.3.0**　arm64-v8a · 预发布版

[**下载 APK**](https://github.com/misakirere945-oss/Nietono/releases/download/v0.3.0/Nietono-Engine-0.3.0-nds.apk) · [版本说明](https://github.com/misakirere945-oss/Nietono/releases/tag/v0.3.0) · [源码补丁](https://github.com/misakirere945-oss/Nietono/releases/download/v0.3.0/Nietono-Engine-0.3.0-patch.zip)

在手机书架里导入游戏目录。ONS、KRKR 和原版 Android PyMO 资源都无需转换成 NDS 格式。

| 运行器 | 支持范围 |
| --- | --- |
| ONScripter Yuri 0.7.7beta | ONS 游戏目录，横屏显示，操作键在屏幕两侧 |
| Kirikiroid2 1.3.9 | KRKR 游戏目录及 XP3 资源 |
| melonDS 1.1 | NDS ROM 和已移植的游戏，上下双屏显示 |
| PyMO Android 1.2.0 | 原版 Android PyMO 资源，实验性支持 |

0.3.0 新增每款游戏的累计游玩时长，切到后台暂停计时。修复了 NDS 虚拟卡同步时可能丢档的问题，并降低《Remember11》读档时的内存占用。剧情中按 START 选档保存，SELECT 选档读取，X 打开菜单。

更新前请备份存档，使用同签名 APK 覆盖安装。不要卸载旧版或清空应用数据。

## Nintendo DS

**预览版 15**　DS / DS Lite / DSi

[**下载 15 完整包**（ZIP，9.19 MB）](https://github.com/misakirere945-oss/Nietono/releases/download/nds-preview15/Nietono-NDS-15.zip) · [发布说明](https://github.com/misakirere945-oss/Nietono/releases/tag/nds-preview15)

**把 ZIP 里的全部内容直接解压到存储卡根目录。** 升级前先备份存档，合并同名文件夹，保留原有的 `_nds` 和游戏。打开卡就能看到 `Nietono.nds`，启动它即可。不要再套一层 `TF` 或 `Nietono-NDS-15`。

![08 红色书架、Ever17 标题和开场中文对白（melonDS 截图）](website/Nietono-NDS-08.png)

15 版沿用 14 版 ONS 解释器，修复立绘和标题图透明度、左右拼接遮罩、原生 Alpha PNG、JPG/BMP 色键及精灵多帧。11 项像素测试及 melonDS 自制素材回归通过；完整《寒蝉》与真机仍待验证。

### 游戏放在哪

每款游戏单独放一个文件夹，保留原有子目录。打开游戏文件夹就能看到下表里的入口文件。

| 引擎或版本 | 卡根目录下的路径 | 需要保留的文件 |
| --- | --- | --- |
| 原生 Nietono | `/nietono/游戏名/` | `game.ndp` 和移植包资源 |
| NDS PyMO | `/pymo/游戏名/` | `gameconfig.txt`、`nds-cache` 和配套资源 |
| 塞班 PyMO S60v3（试验性） | `/python/游戏名/` | 原版 `gameconfig.txt`、`script` 和素材目录，无需预先转换 |
| ONS | `/ons/游戏名/` | `0.txt`、`00.txt`、`0.utf` 或 `nscript.dat` 及完整资源分卷 |

例如，ONS 版《Ever17》的脚本放在 `/ons/Ever17/nscript.dat`。注意 `/nietono/ons/` 存放公共字库和码表，请保留。旧版的 `/pymo/games/` 和 `/nietono/games/` 仍可用。

书架上按 **X** 查看目录帮助，按 **SELECT** 重新扫描，按 **A** 或 **START** 启动游戏。

[安装方法、按键与兼容记录](platforms/nds/) · [旧版双引擎包](https://github.com/misakirere945-oss/Nietono/raw/refs/heads/main/Nietono_Dual.zip)

## Symbian / 塞班

**Nietono S60 0.1.4**　S60v3 按键机 / S60v5 触屏机 · 预发布版

[**下载完整安装包**（ZIP，8.57 MB）](https://github.com/misakirere945-oss/Nietono/releases/download/s60-v0.1.4/Nietono-S60-0.1.4-Native-TEST.zip)　·　[**下载升级 SIS**（179 KB）](https://github.com/misakirere945-oss/Nietono/releases/download/s60-v0.1.4/Nietono-S60-0.1.4-Native-TEST.sis)　·　[版本说明](https://github.com/misakirere945-oss/Nietono/releases/tag/s60-v0.1.4)

0.1.4 改用原生书架列表，支持方向键、中键和触屏选择，启动 PyMO 与 ONS 游戏。已通过用户实机测试。

首次安装请解压完整包，按照安装说明依次安装所需组件；已安装依赖及 0.1.3 的设备备份存档后可直接覆盖安装新 SIS。完整包内含源码与构建工具。

| 引擎 | 存储卡目录 |
| --- | --- |
| PyMO 1.2.0 | `E:/Python/游戏名/`，含 `gameconfig.txt` |
| 中文 ONS | `E:/ONS/游戏名/`，含 `0.txt` 或 `nscript.dat` |

ONS 旧版固定目录由书架临时适配并恢复。原运行器内部按键映射未改动，部分设备可能存在按键冲突。

## 作者与上游

- 开发与移植　Shanaᴱᵛᵉʳ¹⁷
- 美术与界面设计　PF平凡橙
- 测试与反馈　黑漆漆的炸弹魔
- 掌机版上游　[NDS CPyMO](https://github.com/Blueteemo/CPyMO)，由千岚之夏（Blueteemo）维护

感谢 PyMO、[CPyMO](https://github.com/Strrationalism/CPyMO)、ONScripter Yuri、Kirikiri Z、Kirikiroid2、melonDS 及各位上游贡献者。

仓库许可范围见 [NOTICE.md](NOTICE.md) 和 [UPSTREAM.md](UPSTREAM.md)。第三方引擎遵循各自的许可。Android 源码补丁未包含全部原生库的对应源码，无法单独构建完整应用。项目不提供未经授权的游戏资源。
