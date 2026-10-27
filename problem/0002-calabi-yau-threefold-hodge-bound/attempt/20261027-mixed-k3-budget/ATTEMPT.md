# CY₃ Hodge 上界：混合 K3 端点与三次权接续

目标：判定 [本题](../../problem.md) 的无条件统一 Hodge 和上界，即对全部光滑连通复射影三维簇，若 $K_X\simeq\mathcal O_X$ 且 $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$，是否存在与 $X$ 无关的 $B$ 使 $h^{1,1}(X)+h^{2,1}(X)\le B$。

路线：接续源单元的共同极化 K3 退化链与加权最小选择子截面环；优先填补其当前摘要中明确列出的混合端点缺口，并推进权 $-3$。

状态：本自然批次完成；原题未解决。新曲面分配引理与数值反例有完整推导；整链 Hodge 推论及加权切向推论明确依赖源单元的既有几何引理，沿用其待独立数学复核状态。

一句话结论：补齐点／曲线与 Picard 数一曲面基底的混合配对，新增两类高 Picard 数锥曲线端点控制，并将完整加权三次切向压缩到三次常数和四次线性数据；尚未得到无条件全局上界。

## 来源

源仓库固定为 [ACACIA0047/calabi-yau-threefold](https://github.com/ACACIA0047/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds)，提交 8fd695b4692cba500887221f9a827c61d0c0cb93，读取日期 2026-10-27（Asia/Shanghai）。已完整读取源 ENTRY、题面及 input/README，并依当前 README、continuation 与相关证明接续。源单元的旧暂停记录被本次明确接续请求取代；源仓库本身保持只读。

本尝试遵守目标仓库的 [Problem Attempt](../../../../workflow/problem-attempt.md) 工作流，只提交本目录。目标题面保持原样；未改动其他题目或其他尝试。

## 结果入口

| 内容 | 增量 | 证明状态 |
| --- | --- | --- |
| [混合端点](work/mixed-endpoint.md) | 闭合点／曲面、曲线／曲面两种缺失配对；曲面基底的 Picard 数为一 | 表面定理直接证明；几何推论依源引理 |
| [共同底映射](work/higher-rank-conic.md) | 相同实际底映射；有限底映射且覆盖对合交换，均允许高 Picard 数 | 新几何约化；整链转移依源引理 |
| [高秩数值障碍](work/base-term-diagnostic.md) | 固定 K3、固定测试类和单位出现项仍可有无界分配质量 | 完整反例；明确不实现为实际 CY 端点 |
| [三次权检测](work/low-weight-window.md) | $r\le w+2$ 时消去 $T_R^1(-3)$；互补分支的四次检测 | 依源乘法、局部结构与完整 HN 引理 |
| [结果说明](output/result.md) | 完整结论、证明关键、来源边界与下一步 | 接续入口 |
| [来源记录](output/provenance.json) | 固定提交、输入 blob 与所用证明路径 | 可追溯 |
| [精确检查](output/check.json) | 38 类 ADE 逆 Cartan 常数与权三 HN 恒等式 | 有理数算术检查，不验证几何定理 |

运行复算：uv run --no-project python script/check_identity.py。

## 下一步

1. 将实际锥曲线判别式对所有 nef 底类的约束纳入高秩端点估计；仅保留每端一个标量上界的推广已被本批次数值反例排除。
2. 处理不交换覆盖对合、不同收缩根配置及其实际共同极化；共同 birational coarsening 本身不控制新增零根。
3. 对三次权检测后的兼容四次线性元组，计算真正的二次与三次障碍；不把检测单射误读为延拓产生。
4. 无论哪条路线，仍需产生覆盖所有目标 CY₃ 的几何归约，或独立取得绝对选择子体积／Chern deficit 上界。

本批次没有新增孤立 CY₃ 的 Hodge 表，也没有声称原命题已被证明或反驳。

