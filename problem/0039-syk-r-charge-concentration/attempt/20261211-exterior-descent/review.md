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

## 五次三块构造

独立的 GPT-6.3-Astra 复核分支逐式核对提交 `fdef75cd7e954a156bf0d785821b3c80db63c1e4` 的 [quintic.md](quintic.md)、[quintic.py](quintic.py)、[triple.md](triple.md)，复算九维的 27 个子式与一阶块 $(32,214)$，检查两次升维的开性、入射像、Koszul 符号以及三块的六维余核、投影和缩放。未发现错误，确认以所引第 169、215 项为输入可得 $q=5$ 时 $N=42,44,46$ 及各自下一奇维。复核者无法从未认证的公开 raw 地址取得旧证明，审阅限于新推理与所列接口。

该上游仓为私有仓。Lacia 在本机 `TopicRef/syk-r-concentration` 的 `upstream` 历史直接核对了第 169 项的第 7 节、第 215 项的定理陈述与证书更正，以及两项的合并复核记录。`git -C TopicRef/syk-r-concentration show 5a646ba:research-runs/rc-universal-goal-20260929/output/RESULTS.md` 可取得两项及其依赖。未重做旧结果的核验。

## 十七维输入与首次修正

复核分支重算 `55170290` 的 [chain.py](chain.py) 并核对 [chain.md](chain.md) 的三次升维与开性，未见错误。该提交的 `weak.md` 漏项由 paper-39 指出，Lacia 和复核分支均确认原版的第二投影不能照原方式取极限。该版的 $48$ 证明已经撤回。

对修订提交 `5849620b`，复核分支复算 [pair.py](pair.py) 的十三个 $55$ 阶子式、十三个 $78$ 至 $80$ 阶子式和中间的核维数。逐式核对 [pair.md](pair.md) 和 [weak.md](weak.md)，确认边界线的消去、整数系统的提升、两次升维和开性、修正后的缩放、旧核到余核的九项投影与系数泛函。修订版不再需要选择避开向量像的截面。未发现错误，仍以上游第 169、215 项为前提。
