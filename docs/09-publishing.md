# 09 · GitHub 仓库与发布

建议把这套标准单独放到仓库，仓库与引擎名称为 `Nietono`。也可作为现有仓库的独立 standards/ 子目录，但应保留自己的版本和状态。

## 当前发布内容

Release 标题：`Nietono v0.1.0-draft.1 · KRKR → NDS 标准与 AI 开发手册`

Tag：`v0.1.0-draft.1`；勾选 Pre-release，说明这是契约和参考工具预发布，不能写“通用引擎完成版”。

当前仓库：https://github.com/misakirere945-oss/Nietono 。直接上游为 [NDS CPyMO](https://github.com/Blueteemo/CPyMO)，详见 ../UPSTREAM.md。

上传普通源文件到仓库根目录，使 AI 能直接读取 AGENTS.md、README.md、STATUS.md、docs/、schemas/、tools/ 和 tests/，不要只放一个 ZIP 下载附件。

## 本地导入流程

先新建空仓库或选定明确的现有仓库。下面的远程地址占位符必须替换成实际地址；不要对别人的上游仓库推送。

```sh
git init
git add README.md AGENTS.md STATUS.md LICENSE NOTICE.md requirements.txt .gitignore .github docs schemas tools tests examples adapters audit
git commit -m "Add KRKR to NDS draft standard and reference tools"
git branch -M main
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>
git push -u origin main
```

已有仓库时应在独立分支导入，审查差异后再合并，不覆盖现有魔夜发行资料或引擎源码。这里不包含自动执行的发布脚本，避免误推到错误仓库。

## 发布前

1. 在全新目录安装 requirements.txt 并运行 README 的命令。
2. 校验 schema 可再生成、测试通过、两个参考路线结果不同；示例 --release 仍必须被阻止。
3. 检查压缩包不含游戏、XP3/DLL、SDK、模拟器、个人存档、认证信息和工作区绝对路径。
4. 记录工具检查报告与源文件摘要。GitHub CI 只表示主机检查，不表示 NDS 兼容认证。
5. 更新 STATUS.md 中远程发布状态；记录实际仓库、commit 和 release URL。

## 给其他 AI 的启动提示词

> 请先阅读仓库根目录 AGENTS.md、README.md、STATUS.md 和 docs/06-ai-porting-manual.md。先运行现有参考工具，报告当前实现边界，再接入我提供的可读 KRKR 素材。遇到未知宏、TJS、插件或指令必须列出文件和行列，不可忽略；不能用魔夜适配结果推断新作品兼容。每一步保留 IR、资源摘要、能力和验收证据，按实际阶段交付。

发布说明模板在 ../RELEASE-DRAFT.md。它只介绍本次真实交付，不能将未来的路线图写成已实现功能。
