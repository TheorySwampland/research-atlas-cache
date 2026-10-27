# Attempt

- **目标：** 接续第 81 题，判定精确带符号超共形指数的局部系数熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 从源单元第 65 批的共同本征值测度变分问题出发，构造有限 Fourier 矩见证，证明全半径障碍，并识别规范积分总变差的精确压力。
- **状态：** 本批次四个解析结果与两份精确算术证书完成；原命题仍未解决。新证明尚待单独的独立复核。
- **一句话结论：** 在 \((5,3,3,0)\) 及 \((A,3,3,0),A\ge4\) 的基准射线上，原 unitary 轮廓的总变差上界即使优化全部固定内域 fugacity 半径及单电标量边界，仍严格高于 \(6.15327079\)，无法达到 \(6.08366801396\ldots\) 的引力预测；固定内域方法的缺口还延伸到一个四维开邻域。

## Entry

日期：2026-10-27，Asia/Shanghai。

题面为上两级目录中的 [problem.md](../../problem.md)，保持只读。源单元为 [n4-sym-index-dressed-entropy](https://github.com/ACACIA0047/n4-sym-superconformal-index/tree/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy)，冻结在提交 fa83ee2114784bf15feb4deebdc192b9a7d71d37。本尝试只写当前目录；其余题目、其他尝试与源仓库均未修改。

优先阅读 [本批报告](output/report.md)，然后按需要阅读：

| 内容 | 文件 |
| --- | --- |
| 完整有限矩障碍证明 | [common-moment-obstruction.md](work/common-moment-obstruction.md) |
| 非对称半径的凸性与对称化 | [radial-symmetry.md](work/radial-symmetry.md) |
| 原规范积分总变差的精确压力 | [total-variation-pressure.md](work/total-variation-pressure.md) |
| 全部固定内域半径的排除定理 | [interior-radius-obstruction.md](work/interior-radius-obstruction.md) |
| 无外部依赖的精确证书程序 | [certificate.py](script/certificate.py) |
| 已运行的证书输出 | [certificate.json](output/certificate.json) |
| 二变量 Bernstein 正性证书 | [interior_certificate.py](script/interior_certificate.py) |
| 二变量证书输出 | [interior-certificate.json](output/interior-certificate.json) |
| 来源与继承边界 | [source.md](source.md) |

## Continuation

本次已经排除把第 65 批共同矩层级算得更精确、提高 Fourier 阶数、调整所有横向半径、改选单电标量边界、或将全部 fugacity 移入固定收敛内域来闭合该基准的路线。总变差压力等式说明缺口发生在先取规范积分绝对值的层面，不能归咎于随后共同测度松弛。

优先方向是控制完整规范积分的相位抵消，或构造保留原积分同调类及接触项的变形轮廓。任意随 \(N\) 改变的 fugacity 半径与独立双标量边界转移尚无统一排除定理。源仓库其他 Ward、角色与接触路线的未闭合假设仍应按原记录保留。

本批没有改善源报告中 \(8.133312\) 的已认证系数上界，也没有建立新的系数下界、相等区域或原命题反例。后续不得将对上界表达式的下界误当成带符号指数的下界。

