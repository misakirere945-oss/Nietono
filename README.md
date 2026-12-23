<p align="center">
  <img src="Nietono_Logo_Star.webp" alt="Nietono · Nietono no Shana" width="640">
</p>

# Nietono

[Windows 电脑版](#windows)　·　[Android 手机版](#android)　·　[Nintendo DS 掌机版](#nintendo-ds)

Nietono 用来整理和启动视觉小说。电脑和手机可以直接导入多种引擎的游戏目录。用 DS 掌机玩，需准备已移植的游戏数据。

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

## Android

**Nietono Engine 0.2.8**　arm64-v8a · 预发布版

[**下载 APK**](https://github.com/misakirere945-oss/Nietono/releases/download/v0.2.8/Nietono-Engine-0.2.8.apk) · [版本说明](https://github.com/misakirere945-oss/Nietono/releases/tag/v0.2.8) · [源码补丁](https://github.com/misakirere945-oss/Nietono/releases/download/v0.2.8/Nietono-Engine-0.2.8-source-patch.zip)

在手机书架里导入游戏目录。ONS、KRKR 和原版 Android PyMO 资源都无需转换成 NDS 格式。

| 运行器 | 支持范围 |
| --- | --- |
| ONScripter Yuri 0.7.7beta | ONS 游戏目录，横屏显示，操作键在屏幕两侧 |
| Kirikiroid2 1.3.9 | KRKR 游戏目录及 XP3 资源 |
| melonDS 1.1 | NDS ROM 和已移植的游戏，上下双屏显示 |
| PyMO Android 1.2.0 | 原版 Android PyMO 资源，实验性支持 |

0.2.8 更新了桌面图标和首页头像。此前 ONS、KRKR 和 NDS 已有 Android 16 arm64 设备的实机通过反馈。PyMO 仍待实机验证。Android 版暂未接入 Nietono 原生运行核心。更新或卸载前请备份存档。

## Nintendo DS

**Nietono 双引擎版**　DS / DS Lite / DSi

[**下载掌机版及源码**](https://github.com/misakirere945-oss/Nietono/raw/refs/heads/main/Nietono_Dual.zip) · [安装方法、按键与兼容记录](platforms/nds/)

把 `Nietono.nds` 放到存储卡上，合并 `_nds` 目录，再按游戏类型放入已移植的资源。

| 引擎 | 存储卡目录示例 | 适配作品举例 |
| --- | --- | --- |
| Nietono | `/nietono/remember11/game.ndp` | Remember11 |
| NDS CPyMO | `/pymo/games/ever17/gameconfig.txt` | Ever17、寒蝉鸣泣之时出题篇和解题篇 |

NDS CPyMO 需要保留移植包里的 `nds-cache`、字体和影音文件。掌机版暂不支持直接运行原版 ONS、KRKR 脚本或未经转换的手机、电脑 PyMO 资源。

![Nintendo DS 游戏库、标题与章节选择画面，使用 melonDS 截取](Nietono_Dual_Preview.png)

## 作者与上游

- 开发与移植　Shanaᴱᵛᵉʳ¹⁷
- 美术与界面设计　PF平凡橙
- 测试与反馈　黑漆漆的炸弹魔
- 掌机版上游　[NDS CPyMO](https://github.com/Blueteemo/CPyMO)，由千岚之夏（Blueteemo）维护

感谢 PyMO、[CPyMO](https://github.com/Strrationalism/CPyMO)、ONScripter Yuri、Kirikiri Z、Kirikiroid2、melonDS 及各位上游贡献者。

仓库许可范围见 [NOTICE.md](NOTICE.md) 和 [UPSTREAM.md](UPSTREAM.md)。第三方引擎遵循各自的许可。Android 源码补丁未包含全部原生库的对应源码，无法单独构建完整应用。项目不提供未经授权的游戏资源。
