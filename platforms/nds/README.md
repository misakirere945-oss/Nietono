# Nietono for Nintendo DS

[返回平台列表](../../README.md) · [旧版双引擎包](https://github.com/misakirere945-oss/Nietono/raw/refs/heads/main/Nietono_Dual.zip) · [旧版校验值](../../SHA256SUMS.txt)

## ONS 直读预览版 06

[**06 完整包**（含字库、源码）](https://github.com/misakirere945-oss/Nietono/releases/download/nds-ons-preview06/Nietono-NDS-ONS-preview06.zip) · [仅下载启动器（.nds）](https://github.com/misakirere945-oss/Nietono/releases/download/nds-ons-preview06/Nietono-ONS06.nds) · [06 版更新与测试说明](https://github.com/misakirere945-oss/Nietono/releases/tag/nds-ons-preview06)

适用于 DS、DS Lite 和 DSi。烧录卡需支持 DLDI。使用 melonDS 时，请挂载自制软件 SD 卡。

先备份存储卡。首次安装请解压完整包，把 `TF` **里面的内容**合并到卡根目录，启动 `/Nietono-ONS06.nds`。已装 05 且字库齐全时可只下载启动器。

## 游戏目录

| 游戏类型 | 卡根目录下的路径示例 | 放置方法 |
| --- | --- | --- |
| ONS | `/ons/Ever17/nscript.dat` | 解压后保留整款游戏，包括脚本、资源包和子目录。入口也可以是 `0.txt`、`00.txt` 或 `0.utf` |
| NDS PyMO | `/pymo/Ever17/gameconfig.txt` | 使用已转换的掌机包，保留同级的 `nds-cache`、字体和影音资源 |
| 原生 Nietono | `/nietono/Remember11/game.ndp` | 将移植包里的游戏文件夹整个复制过来 |

每款游戏单独放一个文件夹，打开这一层就能看到入口文件。`/nietono/ons/` 是字库目录，请保留。旧的 `/pymo/games/` 和 `/nietono/games/` 仍可用。

《Ever17》的 ONS 版和 NDS PyMO 移植版各选对应的一行即可。寒蝉两篇可分别放在 `/pymo/higurashi_question/` 和 `/pymo/higurashikai/`。出现缓存无效提示时，检查 NDS PyMO 移植包是否完整。手机、电脑 PyMO 原包需要先转换。

## ONS 阅读与存档

A 或轻触下屏翻页，X 打开阅读菜单，按住 R 快进，遇到选项会停下。菜单内左右切换三个存档位，按 A 确认。存档写在游戏目录里。请勿用旧版读取 06 在脚本循环内保存的新档。

06 支持 MIDI 合成、部分转场和震屏。视频仍需用完整包内的 Tools 生成同名 .nvm 缓存。部分脚本命令、素材格式和特效尚未支持，详见包内 README.txt。

## 游戏库操作

上下选择，左右翻页，A 或 START 启动，SELECT 重新扫描，B 查看关于。触摸时点一次选中，再点一次启动。

![双屏运行截图](../../Nietono_Dual_Preview.png)

## 兼容记录

06 在 melonDS 中测试了五部 ONS 作品。《Ever17》验证到海面对白与语音，《A Winter’s Tale》到达礼物选择，另三部作品沿测试路线快进回到标题。未在实体机验证。

旧版双引擎包在 melonDS 的 DS 模式下，Ever17 已验证开场正文与快速存读，寒蝉两篇已验证标题至章节选择，Remember11 测试场景已验证菜单、分支、存读档和返回游戏库。测试范围未覆盖全篇或所有设备。

## 源码

配置 devkitPro 的 NDS 工具链及 DEVKITPRO 环境变量后，在解压目录执行 `python3 Source/runtime/build.py`，输出为 `Source/runtime/Nietono.nds`。
