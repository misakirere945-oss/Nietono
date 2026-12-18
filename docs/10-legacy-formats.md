# 10 · 当前魔夜格式的接口记录

这是现有 v0.3.34 本体的 legacy 记录，不是整个 CPyMO 生态的通用 ABI，也不等于新运行时已能读取标准 IR。基线摘要见 audit/baseline.json。

## NPA4 图像

由 full_scene.py / pack_npi 和 source/npl4-reader.h、source/main.c 对照：

- 头部 16 字节：`<4sHHHHI`，magic、逻辑宽高、物理宽高、是否有 A8 平面。
- 颜色平面为小端 RGB555，bit15 置 1；若有透明，则颜色之后为逐像素 A8 平面。
- 每平面分成至多 8192 原始字节的块；块头 `<HHI` 为存储字节数、原始字节数、Adler-32。
- 存储长度等于原始长度时为原样块，否则为无长度前缀的 LZ4 block。
- 块边界、总像素、alpha 标志、长度和 checksum 都必须由实际 reader 检查。后缀正确不代表内容兼容。

## NMS1 动画

由 tools/nms_codec.py 与 source/nms-reader.h 对照：

- 头部 36 字节：`<4sHH7I`，magic、宽、高、fps、条目数、duration_us、loop_start_us、transition_us、flags、index Adler-32。
- 索引每项 16 字节：`<4I`，payload offset、bytes、decoded Adler-32、time_us。
- NMS1 为 RGB555 全帧；相同 payload 可以被多个条目引用；压缩/未压缩按 reader 的长度规则区分。
- 首帧时间为 0，时间严格递增且小于 duration，loop 和 transition 不得超过 duration；flags 为 0。
- 当前 reader 限宽高 256×192、文件不超过 512 MiB、count 不超过 18000、头部 fps 1～30；但呈现上限另设为 12 fps。提高头部 fps 并不解除实际呈现限制。
- 保存转场或动画时，不能仅记录脚本行号而丢掉相对时间、loop 位置和已提交事件。

NMC1/NMC2、NVL/NVA 和 cue 文件是另外的协议；本轮只记录存在，不提供未经完整审计的通用字段定义。

## 路径与保存

已有 nds-cache 的资源定位使用后端固定规则，不是任意 JSON 路径。新的 emitter 若沿用它，必须精确复用寻址、大小写和名称长度规则；若要更换，升级运行时格式能力并提供迁移，不能只改转换器文件名。

目前魔夜个人数据在 `<game>/save/`，包含 config/global/slot、字号与模式等文件。通用化要保留 legacy 读写路径和迁移窗口，先验证旧档，再决定何时切换新标准存档。
