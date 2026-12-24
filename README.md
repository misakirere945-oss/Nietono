<p align="center">
  <img src="Nietono_Logo_Star.webp" alt="Nietono · Nietono no Shana" width="640">
</p>

# Nietono

[Windows 电脑版](#windows)　·　[Mac 版](#mac)　·　[Android 手机版](#android)　·　[Nintendo DS 掌机版](#nintendo-ds)

Nietono 用来整理和启动视觉小说。电脑和手机可以直接导入多种引擎的游戏目录。DS 掌机版可运行 Nietono 和 NDS PyMO 移植包，06 预览版还可以直接读取部分 ONS 游戏。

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

**ONS 直读预览版 06**　DS / DS Lite / DSi

[**06 完整包**（含字库、源码）](https://github.com/misakirere945-oss/Nietono/releases/download/nds-ons-preview06/Nietono-NDS-ONS-preview06.zip) · [仅下载启动器（.nds）](https://github.com/misakirere945-oss/Nietono/releases/download/nds-ons-preview06/Nietono-ONS06.nds) · [06 版更新与测试说明](https://github.com/misakirere945-oss/Nietono/releases/tag/nds-ons-preview06)

先备份存储卡。首次安装请解压完整包，把 `TF` **里面的内容**合并到卡根目录，启动 `/Nietono-ONS06.nds`。已装 05 且字库齐全时可只下载启动器。

### 游戏放在哪

| 游戏类型 | 卡根目录下的路径示例 | 放置方法 |
| --- | --- | --- |
| ONS | `/ons/Ever17/nscript.dat` | 解压后保留整款游戏，包括脚本、资源包和子目录。入口也可以是 `0.txt`、`00.txt` 或 `0.utf` |
| NDS PyMO | `/pymo/Ever17/gameconfig.txt` | 使用已转换的掌机包，保留同级的 `nds-cache`、字体和影音资源 |
| 原生 Nietono | `/nietono/Remember11/game.ndp` | 将移植包里的游戏文件夹整个复制过来 |

每款游戏单独放一个文件夹，打开这一层就能看到入口文件。`/nietono/ons/` 是字库目录，请保留。旧的 `/pymo/games/` 和 `/nietono/games/` 仍可用。

《Ever17》的两个例子分别对应 ONS 原版和 PyMO 移植版，按手里的游戏版本选择即可。掌机版暂不直接运行 KRKR 和未经转换的手机、电脑 PyMO 资源。

在书架按 SELECT 重新扫描。阅读 ONS 时，按 A 或轻触下屏翻页，X 打开菜单，按住 R 快进。06 已加入 MIDI 合成和部分转场，视频仍需 .nvm 缓存。兼容性仅经 melonDS 部分路线测试。

[安装方法、按键与兼容记录](platforms/nds/) · [旧版双引擎包](https://github.com/misakirere945-oss/Nietono/raw/refs/heads/main/Nietono_Dual.zip)

![Nintendo DS 游戏库、标题与章节选择画面，使用 melonDS 截取](Nietono_Dual_Preview.png)

## 作者与上游

- 开发与移植　Shanaᴱᵛᵉʳ¹⁷
- 美术与界面设计　PF平凡橙
- 测试与反馈　黑漆漆的炸弹魔
- 掌机版上游　[NDS CPyMO](https://github.com/Blueteemo/CPyMO)，由千岚之夏（Blueteemo）维护

感谢 PyMO、[CPyMO](https://github.com/Strrationalism/CPyMO)、ONScripter Yuri、Kirikiri Z、Kirikiroid2、melonDS 及各位上游贡献者。

仓库许可范围见 [NOTICE.md](NOTICE.md) 和 [UPSTREAM.md](UPSTREAM.md)。第三方引擎遵循各自的许可。Android 源码补丁未包含全部原生库的对应源码，无法单独构建完整应用。项目不提供未经授权的游戏资源。
