# Nietono Mac

**Nietono Mac 0.1.1**　macOS 13 及以上 · Apple Silicon 和 Intel · 预发布版

[**下载 Mac 通用版（ZIP）**](https://github.com/misakirere945-oss/Nietono/releases/download/mac-v0.1.1/Nietono-Mac-0.1.1-Universal.zip) · [版本说明](https://github.com/misakirere945-oss/Nietono/releases/tag/mac-v0.1.1) · [源码包](https://github.com/misakirere945-oss/Nietono/releases/download/mac-v0.1.1/Nietono-Mac-0.1.1-source.zip)

解压后将 `Nietono.app` 拖进「应用程序」。点「添加游戏」选择文件夹或 Mac 游戏应用，双击卡片启动。书架会记录游玩时长，也可以按引擎筛选、收藏游戏或更换壁纸。

## 添加游戏

| 类型 | 选择的文件或目录 |
| --- | --- |
| KRKR · Kirikiri SDL2 | 选主 `.xp3`，或包含 `data.xp3`、`startup.tjs`、`data/startup.tjs`、`content-data/startup.tjs` 的文件夹。多个封包并存时优先选 `data.xp3` |
| ONS · ONScripter-insani | 含 `0.txt`、`00.txt` 或 `nscript.dat` 的目录，保留原游戏字体 |
| PyMO · CPyMO 1.1.9 | 选择含 `gameconfig.txt` 的 PC、Android、S60v3 或 S60v5 游戏目录，安装包需先解包 |
| NDS · melonDS 1.1 | 选择 `.nds` 文件，或已移植的游戏目录。Nietono 移植包需有 `game.ndp`，NDS PyMO 需有 `gameconfig.txt` 和 `nds-cache` |
| macOS | 直接选择游戏的 `.app`，不支持直接运行 Windows `.exe` |

四个运行器均已内置。依赖 Windows 插件或专用启动器的 KRKR 作品、部分中文 ONS 脚本可能无法正常运行。请只导入可信的游戏。

## 备份与更新

玩游戏时保持书架打开。更换版本或移动游戏前，先退出游戏和模拟器，备份原游戏目录以及 `~/Library/Application Support/Nietono Mac/`。

- KRKR 按入口路径分开保存进度。移动文件夹前备份 `KRKR/`。
- NDS 移植目录首次启动时会自动创建虚拟卡。请保留 `cards/` 下对应游戏的 `portable/card.img`。

此版使用本地自签名，未经 Apple 公证，尚未在 Mac 真机验证。系统可能阻止首次启动。

## 构建与许可

源码包内的 `BUILD.txt` 列出了构建步骤和运行器来源。内置 NDS 启动器的对应源码见 [0.3.0 补丁中的 Source 目录](https://github.com/misakirere945-oss/Nietono/releases/download/v0.3.0/Nietono-Engine-0.3.0-patch.zip)。第三方组件的许可见应用包内 `Contents/Resources/licenses`。

[返回项目主页](../../README.md)
