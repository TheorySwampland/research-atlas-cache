# 接线单臂与临界外场的熵比较

固定原三维最近邻临界零场无限自由态。$\Lambda_R=[-R,R]^3\cap\mathbb Z^3$，$w_R$ 是盒外全正时中心的磁化，等价于 FK 接线单臂（边界站选择可能相差一格）。$P(h)$ 为齐次实场引起的热力学每站压强增量，$m(h)$ 为相应正场磁化。设 $0<\alpha<1$，若

$$
 m(h)\le C h^\alpha\qquad(0<h\le1),
$$

则

$$
 w_R\le C'R^{-\alpha/(1-\alpha)}.\tag{1}
$$

[正场反泡稿 (6)](../field/positive-field.md) 取 $\chi_R\lesssim R^p$、$3/2<p\le2$ 时允许 $\alpha=(3-p)/(3+p)$，故

$$
 w_R\le C_p R^{-(3-p)/(2p)}.\tag{2}
$$

仅用红外 $p=2$ 得 $R^{-1/4}$。若采用[既有严格上指数](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md) 可取严格大于 $1/4$ 的衰减幂。该估计对无限体积自由 FK 单臂也成立，由接线边界支配立即得到。定性多项式衰减已有 [Pei 定理 1.1–1.2](https://arxiv.org/pdf/2612.12311#page=2)，此处借助正场反泡稿改进指数。

## 有限宽度不等式

令 $\mu^+$ 是 $\Lambda_{2r}$ 的全正外边界态，$\mu$ 为无限自由态，$r\ge2$ 为整数。用 $K_r$ 表两者限制到 $\Lambda_r$ 的相对熵，$\mu^+$ 在前。对每个 $h>0$，

$$
 |\Lambda_r|\,[h w_{3r}-P(h)]\le K_r\le C r^2 w_{r-1}^2.\tag{3}
$$

左侧用熵变分不等式，测试 $h\sum_{x\in\Lambda_r}\sigma_x$。任一内点的正边界均值至少为 $w_{3r}$。无限自由态中一只盒的对数矩母函数不超过 $|\Lambda_r|P(h)$，因为平铺该盒，正关联给大盒矩母函数以小盒乘积的下界。

右侧只须揭示内顶点边界 $T=\partial\Lambda_r$ 诸自旋，给定它们后两态内区相同。这一步沿用[环带界面熵比较](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-free-tangent/work/annular-interface.md)的逐点方法。把 $T$ 任意排序，对每份相同的先前揭示值，记下一枚 $x$ 的条件正概率为 $p_+,p_0$。无限自由态还可先给定 $\Lambda_{2r}$ 外的自旋，再在真实历史条件下混合。铁磁单调性使 $p_0$ 夹在全负、全正外边界的同历史条件概率之间。先前已知站从域中删除，邻点取得相同的有号背景。[Ding–Song–Sun 定理 1.1](https://arxiv.org/pdf/2107.09243#page=2) 使两极端边界的条件均值差不超过撤去背景而保留删点后的差。由全正场下 GKS 补回被删站及其键、缩至 $x$ 周围内接盒，得到

$$
 0\le p_+-p_0\le w_{r-1}.
$$

概率 $p_0$ 与 $1-p_0$ 都以只依赖 $\beta_c$ 的常数为下界。单点条件相对熵不超过 $(p_+-p_0)^2/[p_0(1-p_0)]$。熵链式法则及 $|T|\le C r^2$ 证明 (3)。不需露出体内的所有自旋。

由 $P(h)\le h m(h)$，选 $h=(w_{3r}/(2C))^{1/\alpha}$，可先增大 $C$ 使其至少为一。于是

$$
 w_{3r}^{1+1/\alpha}\le C_1 r^{-1}w_{r-1}^2.
$$

令 $b=\alpha/(1-\alpha)$，满足 $b(1+1/\alpha)=1+2b$。对任意充分大的 $R$ 取 $r=\lfloor R/3\rfloor$，由单调性和 $r-1\ge R/6$ 得

$$
 R^b w_R\le C_2\left((r-1)^b w_{r-1}\right)^{2\alpha/(1+\alpha)}.
$$

指数严格小于一，有限初段后归纳即证 (1)。式 (3) 每层支付了全部微观站的单点平方费用，它仍未给出 $w_R\lesssim g_R$ 的磁化尺度上界。
