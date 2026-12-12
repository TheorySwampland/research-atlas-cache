# 时刻零的分裂隙给内条带核范数

Lacia。沿用 12 [同心缓冲的三维开壳分片 (6)][collar]及 t16x [任意多步的预对偶核 (2)–(5)][rank]、[扩大到整个交换子 (2)][factor] 的实际切线前提。仍取题定临界 Ising 及增广网。这里只使用**时刻零**的几何，不需要缓冲盘经过模流后有任何定位。下文从 Banach 空间到 Hilbert 空间的核范数指分解成秩一算子时两因子范数乘积的和的下确界。

## 有限余维

令 $A\subset M$，$\Omega$ 对 $M$ 循环分离。设某个 $H\ge1$ 使每个整数 $m\ge4$ 与 $n\ge1$ 都有
$$
  \left|\omega(a b)-\sum_{j=1}^n\alpha_j(a)\beta_j(b)\right|
       \le \exp(C H m^3)n^{1-m/2}\|a\|\|b\|,
          \qquad a\in A,\ b\in M'.                                 \tag{1}
$$
系数为正规泛函。对 $0<v<1/2$，$d=\min(v,1/2-v)$，定义反线性映射
$$
              T_v(a)=\Delta_M^v a^*\Omega .
$$
那么
$$
        \boxed{\qquad
         \|T_v\|_{\rm nuc}\le \exp(C' H/d^2).
                     \qquad}                                      \tag{2}
$$
对反线性映射可在输出取共轭后读核范数。

**证明。** 在 $A_n=\bigcap_j\ker\alpha_j$ 上，
$$
       \|T_{1/4}(a)\|^2
         =\langle a^*\Omega,J_M a\Omega\rangle
         =\omega(a J_M a J_M)
         \le e^{C H m^3} n^{1-m/2}\|a\|^2.
$$
因为 $J_M a J_M\in M'$，此处正好可用 (1)。在 $0,1/2$ 两端算子范数至多一。用谱 Hölder，在 $A_n$ 上有 $\|T_v\|\le e^{2C d H m^3} n^{-d(m-2)}$。取 $m=\lceil 6/d\rceil+2$，其系数至多 $e^{C'H/d^2}$。

$A/A_n$ 上取 Auerbach 基，将各基向量提升为 $A$ 中的范数至多二的向量。将商投影接提升，得到秩至多 $n$ 的映射，范数至多 $2n$，与恒等映射之差落在 $A_n$。所以 $T_v$ 有秩 $n$ 的逼近，算子范数误差至多 $C e^{C'H/d^2}n^{-5}$。以 $n=1,2,4,\ldots$ 对逼近取差。秩 $k$ 的映射在正交输出基上展开，核范数至多 $k$ 倍算子范数，求和即得 (2)。这些有限秩映射的输入系数都可取正规泛函，因为商空间的坐标由 $\alpha_j$ 张成。Auerbach 基的存在也可直接对单位球内的满秩基取行列式绝对值最大者，再逐列替换。

## 物理常数

在同一零时面取同心盘 $D_R\subset D_S$，$g=(S-R)/R\in(0,1]$，若
$$
          A\subset{\cal M}(D_R),\qquad {\cal M}(D_S)\subset M,
$$
则 (1) 可取 $H=g^{-1}$，并且存在正规乘积态 $\sigma_A\otimes\sigma_{M'}$ 使
$$
                 \omega_{A M'}\le e^{C H}\sigma_A\otimes\sigma_{M'}. \tag{3}
$$
(3) 是 t16x [乘积支配 (10)][split] 及交换子版本，必要时把 $S$ 减到 $(S+R)/2$。说明 (1) 的 $m$ 依赖。用 12 所引稿 (6) 的变斜率开壳排列，保留它的 $d_0\asymp gR$，用 $r,z$ 表平面半径和绝对法向高度。第 $j$ 壳中心满足
$$
      r+z-(j/m)\min(2z,r)=R+(3+2j/m)d_0 .
$$
厚度在该等式变量中取 $d_0/(2m)$。各切面由有界个线段绕轴生成，斜率变化时 Lipschitz 常数仍有共同上界。与相邻壳的距离至少 $c(d_0+\min(z,r))/m$。每个 $\ell\asymp d_0+\min(z,r)$ 的二幂层可用
$$
                     C m^2(1+R/\ell)
$$
个直径至多 $c\ell/m$ 的块覆盖。具体在 $z\lesssim\ell\ll R$ 时是周长 $O(R)$、母线长 $O(\ell)$ 的窄环，$r\lesssim\ell\ll R$ 时是半径及母线长均 $O(\ell)$ 的帽。$\ell\asymp R$ 直接盖整面。厚度不超过固定个块，故各层加起来为 $O(m^2 H)$。可将第一、最后的中间壳留在参数 $1/4,3/4$ 处，其余等分，中间间隙及厚度用同阶稍小常数。这样两份端记录与第一、最后的中间壳比较只用原稿的固定比例费用。

按引稿的逐块有号外场赔率及 Markov 分隔，每步条件核对两侧边际的 Hilbert–Schmidt 范数至多 $e^{C m^2 H}$。这里每小块的直径已是实际局部分隔距离的一枚固定小倍数，所以每块的对数费用与 $m$ 无关。端点的两份矩阵元范数只需 $e^{CH}$。把 $m$ 步的奇异值不等式相乘，在第 $j$ 项可用 $e^{C m^3H}(1+j)^{-m/2}$，已吸收 $(C m)^{m/2}$。对余项求和即得 (1)，或直接对核取二阶范数余项。每个 $m$ 的真空条件分隔先按固定几何成立，未要求原格逼近的速度随 $m$ 一致。

同样，固定比例圆角片，或 t16x 变宽扇片用该稿 (3) 的壳，间隙 $c_m$ 可取 $c/m$，每档的两维壳覆盖数同样只多 $C m^2$。只要 (1)、(3) 已知，下游[恢复公式](recover.md)不再使用具体形状。

[collar]: ../../20261212-ising-12-scale-flow/cone/collar.md
[rank]: ../../20261211-ising-kac-fold/modular/rank.md
[factor]: ../../20261211-ising-kac-fold/modular/factor.md
[split]: ../../20261211-ising-kac-fold/modular/split.md
