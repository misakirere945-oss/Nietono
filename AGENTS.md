# 给接手 AI 的工作入口

你在维护 KRKR→NDS 移植标准与参考工具。先读 README.md、STATUS.md，再按 docs/01 至 docs/11 的顺序理解契约。

## 真实状态

- 本仓库是 `0.1.0-draft.1` 规范和主机工具，不包含通用 NDS 运行时。
- `scan` 只做指令清点；识别标签名不代表支持转换。
- `validate` 默认做预检；只有 `--release` 才检查发行契约。
- `simulate` 仅参考执行 IR 流程与状态，不会渲染、不代表模拟器或真机测试。
- examples/minimal 是从零制作的合成契约样例；它不是由商业游戏自动转换得到的。

## 工作规则

1. 接入新游戏前，清点所有 .ks/.tjs、宏、插件、资源格式、分支和原作 UI 行为。使用可读素材；不要默认执行游戏代码或 DLL。
2. 未知指令必须给出文件、行列、上下文、影响范围与处理状态。不能以忽略错误、删除标签、丢弃分支换取通过。
3. 不要把魔夜路径、书架名称、BGM、CG 编号或章节号写入通用层。作品差异放适配器与数据清单。
4. 源码证据、IR 语义、运行时能力、测试结果必须分开记录；推断要标明。没有证据时写 `not_run` 或 `blocked`。
5. 修改 schema 时同时更新 docs/02、docs/03、tools/make_schemas.py 和契约测试。破坏性改动必须升级规范版本，不能只放宽校验。
6. 资源必须由原始高分辨率素材生成，保留原作有意模糊；不能把已缩小素材反复放大、锐化当作修复。
7. 所有阶段保留源码位置和稳定事件 ID。更新存档必须有迁移表；不允许默认删除用户存档或已解锁记录。
8. 只允许当前 modal 接收输入；返回后两屏同时刷新，旧 touch 释放前不得传给父菜单。
9. 标准、工具、适配器、游戏数据、本体版本分别记录。不得用魔夜已通过的测试替其他游戏背书。
10. 修改代码后运行本文件列出的检查。需要新增回归用例时，应针对真实失效方式，而非复制实现本身。

## 可执行命令

```sh
python -m pip install -r requirements.txt
python tools/knds.py doctor
python tools/knds.py scan examples/minimal/source --out reports/inventory.json
python tools/knds.py validate examples/minimal/project.json --out reports/preflight.json
python tools/knds.py simulate examples/minimal/project.json --choices 0 --out reports/left.json
python tools/knds.py simulate examples/minimal/project.json --choices 1 --out reports/right.json
python -m unittest discover -s tests -v
```

`python tools/knds.py validate examples/minimal/project.json --release` 当前应返回 `4`，不要为了让这个示例显示通过而伪造本体或设备测试。

当前不存在 `knds build`、`knds convert`、`knds render` 命令。实现它们以前，手册中只能写“待实现”，不能指导用户运行虚构命令。

## 一次交接至少留下

- 输入版本与文件摘要、适配器与规范版本；
- 已覆盖标签及未解决项；
- 可复现命令、退出码和检查报告；
- 变化镜头的原作依据、同时间点对照、设备证据；
- 当前阶段、下一步、明确的阻塞条件。

不含私有资源的示例应能在全新目录运行。游戏、SDK、本地路径、认证数据和存档不得混入公开代码提交。
