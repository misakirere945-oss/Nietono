# Nietono 的直接上游

**NDS CPyMO — CPyMO for Nintendo DS**

- 维护者 / NDS 平台移植：千岚之夏（Blueteemo）
- 上游仓库：https://github.com/Blueteemo/CPyMO
- 本项目的现有代码审计基线：NDS CPyMO 1.4.0 衍生的魔夜专用适配；具体文件与运行时摘要见 audit/baseline.json。

Nietono 以该 NDS 后端和魔夜适配经验为基础，规划可复用的 KRKR→NDS 移植标准、工具链与通用运行时。当前发布只包含标准草案、独立主机参考工具和合成示例，通用运行时尚未接入本仓库。

## 继续保留的来源

- CPyMO：Seng Jik（Strrationalism）及贡献者，https://github.com/Strrationalism/CPyMO
- PyMO：chen_xin_ming 及贡献者
- NDS CPyMO：千岚之夏（Blueteemo）及贡献者
- Nietono / 魔夜专用适配：Shanaᴱᵛᵉʳ¹⁷；测试与问题反馈：黑漆漆的炸弹魔

## 许可证范围

NDS CPyMO / CPyMO 继承或修改的引擎、后端代码继续按其原有 AGPL-3.0-or-later 和第三方许可处理，保留原始署名、源码与构建说明。

本仓库从零编写的规范、独立参考工具和合成示例使用 MIT；这一许可不改变上游引擎的许可证。后续导入上游代码时，必须保留它自己的许可范围，不得将整个衍生引擎重新标为 MIT。
