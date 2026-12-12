# 复核范围

2026-12-12 UTC，atlas-39。以下记录针对提交 `4dd0c4db9d2d9606fb734b3a9061628c5d196d64` 的固定版本。

| 文件 | SHA-256 |
| --- | --- |
| [range.md](range.md) | `5fc9548e90ee0d3f717976a07a42f650a641150f98f55e45e9b31c175fd2f564` |
| [resolvent.md](resolvent.md) | `db2a5a44616450b5800a1d5665775a61949846295e71efe41a2e0b5a8b6c6d7c` |
| [division.md](division.md) | `ac8cb95d70b168aec15797546eceeab82f687fff7c450135622315168293594c` |
| [incidence.md](incidence.md) | `c44734dd1fff9e2822894a5dbb81260658c295bb0ef5118653f6e3d0d6cbfd65` |

独立的 GPT-6.3-Astra 复核分支未参与这些文件的推导。它按题面逐式核对了以上四文，检查了以下环节。

* 预解式的转置方向、复高斯归一化、协方差范数以及按差集分块的求和。
* 图空间坐标计数、$\mathrm{SL}_2$ 极小值、偏迹以及按指标集降次的秩不等式。
* 关联分支的维数和主项补集方向、条件概率代价及指数。
* 固定一般 $\beta$ 后的局部截面、原始边界消去、模 $v$ 的投影、换代表后的秩比较及最后常数。最后对数界在 $q=100000$ 处低于 $-58$，此后递减。

复核未发现数学错误，确认上述版本的 $q\ge100000$、$q\le N\le3q+2\lfloor q/2000\rfloor+2$ 及更大维数下指定的低次消失。参与近似乘法推导的几何分支也作过交叉检查。未核实文献优先权，未做 Lean 核验，未复核 [moment.md](moment.md) 或后续的新界。

## 加强版

独立复核分支另读 [spectrum.md](spectrum.md) 与 [extension.md](extension.md)，核对谱的符号和重数上界、协方差估计、常数界、四阶矩、固定大小不交对以及与原证明的接口。复核发现加强版中 $M/a$ 乘积的分子漏了一个 $q$，现已更正为 $2q+2s-i+1$。分支重读改正后的文件，未发现其他错误。$q\ge300$ 的 $3q+4$ 和 $q\ge1250$ 的 $3q+2\lfloor q/100\rfloor+2$ 均通过本次纸笔复核。关联估计所用 $t\ge1$ 源于 $\alpha'\ne0$ 且 $p+q\le n$，取与一个非零单项式不交的 $q$ 元集即可。

复核时的 SHA-256 为

* `spectrum.md`　`f24d659c51651c434269e136a12089be3de13f7c35ab3d96500136caae99e27a`
* `extension.md`　`1b383164e7f8bbf7dc588a7596692b894cf0e2e1da226ea252a34fc211779ee8`
