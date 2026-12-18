# 11 · 核对来源

## 原项目源码

本轮以用户现有的魔夜 v0.3.34 引擎源码、KRKR 转换工具，以及 v0.3.35 离线修复代码为事实依据。只记录摘要和相对于对应源码根的文件路径；不把游戏资源或原 DLL 纳入本仓库。

audit/baseline.json 包含实际读取文件的 SHA-256 和耦合线索。该清单不是上游 Git commit，也不是可直接重建完整引擎的源码包；用户保存的对应源码发行件仍需单独取得。

可参考的上游：

- PyMO / CPyMO：[Strrationalism/CPyMO](https://github.com/Strrationalism/CPyMO)
- NDS 后端来源：[Blueteemo/CPyMO](https://github.com/Blueteemo/CPyMO)

上游随时可能更新；复现本轮审计请按 baseline 文件摘要匹配，不以远程 main 的当前内容代替。

## 官方技术资料

- [KAG3 简介](https://krkrz.github.io/krkr2doc/kag3doc/contents/Intro.html)：KAG 与 TJS 的层次及扩展。
- [KAG3 标签参考](https://krkrz.github.io/krkr2doc/kag3doc/contents/Tags.html)：标签、命令行、属性、cond、流程与图层。
- [TJS 与 KAG](https://krkrz.github.io/krkr2doc/kag3doc/contents/TJSTips.html)：内嵌 TJS 与对 KAG 内部对象的访问。
- [devkitPro/libnds](https://github.com/devkitPro/libnds)：NDS 平台 API 与构建生态。
- [libnds system.h](https://github.com/devkitPro/libnds/blob/master/include/nds/system.h)：isDSiMode / systemIsTwlMode 接口；机型不能替代实际运行模式检测。
- [jsonschema 4.26.0 文档](https://python-jsonschema.readthedocs.io/en/stable/validate/)：Draft202012Validator 与错误迭代。

资料核对日期：2026-12-18。这里仅保留链接和自写解释，没有复制原文长段或文档图片。
