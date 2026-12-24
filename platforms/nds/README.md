# Nietono for Nintendo DS

[返回平台列表](../../README.md) · [旧版双引擎包](https://github.com/misakirere945-oss/Nietono/raw/refs/heads/main/Nietono_Dual.zip) · [旧版校验值](../../SHA256SUMS.txt)

## 预览版 08

适用于 DS、DS Lite 和 DSi。烧录卡需支持 DLDI。使用 melonDS 时，请挂载自制软件 SD 卡。

[**下载 08 完整包**（ZIP，9.09 MB）](https://github.com/misakirere945-oss/Nietono/releases/download/nds-preview08/Nietono-NDS-08.zip) · [发布说明](https://github.com/misakirere945-oss/Nietono/releases/tag/nds-preview08)

**把 ZIP 里的全部内容直接解压到存储卡根目录。** 升级前先备份存档，合并同名文件夹，保留原有的 `_nds` 和游戏。打开卡就能看到 `Nietono.nds`，启动它即可。不要再套一层 `TF` 或 `Nietono-NDS-08`。

![08 红色书架、Ever17 标题和开场中文对白（melonDS 截图）](../../website/Nietono-NDS-08.png)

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

TWiLight Menu++ 的上屏封面位于 `/_nds/TWiLightMenu/boxart/Nietono.nds.png`。请开启封面显示并保留启动器原名。书架中的游戏图标也可使用游戏目录下的 `icon.png`、`system/icon.png` 或 `cover.png`。

S60v3 直读面向配置中标明 `platform,s60v3` 的 PyMO 游戏目录。请先解压游戏，不能直接运行 SIS、SISX、安卓安装包或 Python 程序。掌机版尚不支持 KRKR。

## ONS 阅读与存档

A 或轻触下屏翻页，X 打开阅读菜单，按住 R 快进，遇到选项会停下。菜单内左右切换三个存档位，按 A 确认。存档写在游戏目录里。请勿用旧版读取 06 在脚本循环内保存的新档。

ONS 支持 MIDI 合成、部分转场和震屏。视频仍需用源码压缩包内的 Tools 生成同名 .nvm 缓存。部分脚本命令、素材格式和特效尚未支持，可参考源码包内的 ONS-06.txt。

## 游戏库操作

上下选择，左右翻页，A 或 START 启动，SELECT 重新扫描，B 查看关于。触摸时点一次选中，再点一次启动。

## 兼容记录

08 在 melonDS 中验证了《Ever17》ONS 版的标题菜单和开场中文对白。S60v3 用短脚本测试了 JPG 散图和 bg.pak 封包，尚未验证完整游戏、实体机和 TWiLight 桌面显示。

06 在 melonDS 中测试了五部 ONS 作品。《Ever17》验证到海面对白与语音，《A Winter’s Tale》到达礼物选择，另三部作品沿测试路线快进回到标题。未在实体机验证。

旧版双引擎包在 melonDS 的 DS 模式下，Ever17 已验证开场正文与快速存读，寒蝉两篇已验证标题至章节选择，Remember11 测试场景已验证菜单、分支、存读档和返回游戏库。测试范围未覆盖全篇或所有设备。

## 源码

先解压 `/nietono/Nietono-08-source.zip`。配置 devkitPro 的 NDS 工具链及 DEVKITPRO 环境变量后，在解压目录执行 `python3 Source/runtime/build.py`，输出为 `Source/runtime/Nietono.nds`。
