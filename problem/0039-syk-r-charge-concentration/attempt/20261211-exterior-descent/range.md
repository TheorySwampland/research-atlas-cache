# 一般奇形式的集中范围超过 $3q+2$

本次结论，附完整推导，待独立复核。只使用复数域。为便于检查，常数取得保守。

**定理。** 对每个奇数 $q\ge100000$，令 $s_*=\lfloor q/2000\rfloor$。当

$$
q\le N\le 3q+2s_*+2
\tag{1}
$$

时，[原题](../../problem.md) 的完整 RC 成立。更具体地，一般 $C\in\Lambda^q\mathbb C^N$ 的上同调在 $|2p-N|>q$ 时消失。这里的一般性是在全部复系数空间对每一对 $(q,N)$ 同时选一个开集。此定理包含充分大奇 $q$ 的第一缺口 $N=3q+3$。它保留有限下界和随 $q$ 线性增长的上界。

## 三个输入

* [端点估计](resolvent.md) 控制一般奇维系数在平局次数的原始核维数。
* [线性因子与近似乘法](division.md) 由每个方向上的小秩误差构造单一外乘算子。
* [关联估计](incidence.md) 排除一般系数的原始低秩非零循环。该文的起点也给出 $p<q$ 时所需的既有一般单射。

## 逐次数归纳

记 $E^j U=\Lambda^j U$，越界取零。对 $0\le p\le q+s_*$ 逐一证明

$$
H_C^p=0\qquad \text{在维数 }2p+q+1\text{ 的一般系数上}.
\tag{2}
$$

一旦在最小维数得到 (2)，它就能推广到更大维数，前提是此前各次已完成。将系数原样放到多一个变量的空间，所得上同调在次数 $p$ 是原来 $H^p\oplus H^{p-1}$（第二项乘上新变量）。两项消失，秩的开性将这个见证推广到新空间的一般系数。重复即可。初值 $p=0$ 的负次数为零，$p<q$ 的全部初值见关联估计。

令 $p=q+s$，$0\le s\le s_*$，假定较低次数已证。写

$$
n=2p+q,\qquad V=U\oplus\mathbb C e,\qquad \dim U=n,\qquad
C=\beta+e\gamma,
\qquad \beta\in E^qU,\quad\gamma\in E^{q-1}U.
$$

这一分解参数化全部系数。取一般 $\beta$，并记

$$
Z=\ker(\beta\wedge-:E^pU\to E^{p+q}U),\quad k=\dim Z,\quad M=\binom np.
$$

归纳假设给出 $H_\beta^{p-1}=0$，同时对一般 $v\in U$ 有

$$
H_{\beta\bmod v}^{p-1}=0,
\tag{3}
$$

因为 $\dim U/\mathbb Cv=2(p-1)+q+1$。这里先对一个固定非零 $v$ 用系数投影的满射性，再用秩的开性即可。

## 从剩余类到除法

若 (2) 失败，取一般 $\beta$ 后对一般 $\gamma$，存在一个非边界循环 $\alpha+e b$。其方程为

$$
\beta\alpha=0,\qquad \gamma\alpha=\beta b .
$$

$\alpha$ 不是 $\beta$ 的边界。否则先减去一个 $C$ 的边界消去 $\alpha$，余下是 $e$ 乘一个次数为 $p-1$ 的 $\beta$ 循环，由 (3) 前的消失结论也是边界。

固定 $\beta$，在 $\gamma$ 的一个开邻域内取正则循环截面，且所选点的值为上述循环。可行性来自常秩矩阵的核在非零子式上有正则标架。对任意方向 $D\in E^{q-1}U$ 微分得

$$
D\alpha=\beta b_D-\gamma\alpha_D,\qquad \alpha_D\in Z.
$$

因此

$$
K=\{D\in E^{q-1}U:D\alpha\in\beta E^{p-1}U\}
\qquad\text{满足}\qquad \operatorname{codim}K\le k.
\tag{4}
$$

在 $K$ 上线性选择 $F$ 满足 $\beta F(D)=D\alpha$，并任意线性延拓为 $F:E^{q-1}U\to E^{p-1}U$。若 $D\in K\cap v E^{q-2}U$，约化到 $U/\mathbb Cv$ 后，$F(D)$ 是一次数 $p-1$ 的循环。因此由 (3)

$$
F(D)\in v E^{p-2}U+\beta E^{s-1}U.
$$

在整个 $v E^{q-2}U$ 上，$F$ 模 $v$ 的秩至多为 $\delta=k+\binom n{s-1}$，约定 $\binom n{-1}=0$。由[近似乘法定理](division.md)，存在 $c\in E^s U$，使

$$
\operatorname{rank}(F-c\wedge-)\le 2n^2\binom ns\delta.
$$

取 $\alpha'=\alpha-\beta c$。这是非零的实际 $\beta$ 循环，因 $\beta^2=0$ 且 $\alpha$ 非边界。对 $D\in K$，因 $\deg D=q-1$ 为偶数，有 $D\alpha'=\beta(F(D)-cD)$。由 (4) 及 $E^q U=U E^{q-1}U$ 得到原始秩的上界

$$
t=\operatorname{rank}(\alpha'\wedge-:E^q U\to E^{p+q}U)
\le n\left(k+2n^2\binom ns\delta\right).
\tag{5}
$$

这一步从模边界的小秩得到更换循环代表后的原始小秩。

## 常数比较

[端点估计](resolvent.md) 给出 $k\le2M e^{-q/100}$。$n\le3.001q$，由标准二项式估计及 $s\le q/2000$，

$$
\binom n{s-1}\le\binom ns\le
\exp\!\left(\frac{q}{2000}\log(3.001\cdot2000 e)\right)
<e^{0.005q}.
$$

$s=0$ 时该不等式也成立。因 $M\ge\binom{2q}q\ge 4^q/(2q+1)$，有 $\delta\le3Me^{-q/100}$。由 (5) 和[关联估计 (5)](incidence.md) 必须有

$$
2^{-7}(n+1)^{-14}3^{-4s}\le t/M\le8n^3 e^{-0.005q}.
$$

这要求 $1\le 1024(3.002q)^{17}\exp(-(0.005-0.002\log3)q)$。右边在 $q=100000$ 时已经小于 $1$，其对数的导数在此后严格为负。矛盾，归纳完成。

## 从支撑到原题

固定 (1) 的 $N$。若 $2p<N-q$，则 $p\le q+s_*$ 且 $N\ge 2p+q+1$，故低侧消失。顶次外积给出 $H_C^p$ 与 $H_C^{N-p}$ 的完美配对，因为外乘矩阵互为带符号转置，故高侧也消失。有限多个秩条件的共同非空开集来自仿射空间的不可约性。具体可在每个矩阵的最大秩处各取一个非零子式，取乘积即可。

任一剩余类在闭区间 $[(N-q)/2,(N+q)/2]$ 中有一个次数，或恰有两个端点。后一种情形由 $p\mapsto N-p$ 在同一剩余类中配对，两个次数对应的交错符号相反，Euler 指标为零。非零指标类故只有唯一最近次数，Euler–Poincaré 公式给出该次重数为指标的绝对值。此即题设的完整逐类公式。

## 范围之外

同样的证明给出略强的低次结论。固定 $q\ge100000$，对任意 $0\le p\le q+s_*$ 和任何 $N\ge2p+q+1$ 均有一般 $H^p=0$。超出 (1) 后还可能有更高的低侧次数，故不能据此声称全维数 RC。
