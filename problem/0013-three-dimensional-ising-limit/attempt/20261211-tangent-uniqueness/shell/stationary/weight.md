# 允许无穷总质量的单迹插入上盖

本页固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。用 c4-07 的[条件主稿][slow]、[单倍率上盖][scale]、[局部停留][stay]及[游走测度][radon]，并用 t13t 的[局部平移][translation]、[点插入][point]。这些工作稿与所引上游均保留候选状态。

## 可用的轨道权

以 $\sigma_s$ 表长度变为 $e^s$ 后重新定场单位的流，$X$ 表实际切线，$\Theta$ 表分离应力的迹，$b_X(r)=\langle\Theta(0)\Theta(r e_3)\rangle_X$。记 $\mathcal U$ 为非尺度协变开集。在上述前提下，若 Comparator C 失败，则可取 $\mathcal U$ 上非零伸缩不变正 Radon 测度 $\mu$ 及非负有界可测函数 $D$，满足
$$
      \int b_X(1)\,d\mu(X)=1,\qquad
      \int D(X)^p\,d\mu(X)<\infty\quad( p\ge p_0 )
                                                               \tag{1}
$$
其中 $0<p_0<1$。给定任意固定 $C<\infty$，有
$$
           \sup_{|u|\le C} D(\sigma_{u}X)\le C' D(X).
                                                               \tag{2}
$$
对位置 $x$、长度 $r>0$，$\partial^k\Theta(x)$ 在球 $B_{2r}(x)$ 外的全部配对可用只读 $r<|y-x|<2r$ 的中心化翻号偶读数 $Z_{x,r,k}$ 实现，并有
$$
    \boxed{\qquad \|Z_{x,r,k}\|_\infty
                  \le C_k r^{-3-|k|}D(\sigma_{\log r}X).\qquad}  \tag{3}
$$
特别是去掉 $r$ 的显式量纲后，在每个固定尺度上的代表上盖对 $\mu$ 可积且积分上盖与尺度无关。只对至少有一枚迹的配对使用，不能由此平均任意无迹应力。

## 从原格路径长度到权

若有伸缩不变概率给 $\mathcal U$ 正质量，取其在 $\mathcal U$ 上的限制并按 (1) 归一，$D=1$ 即够，(3) 为[点插入 (1)–(2)][point]。下文设所有不变概率均集中在尺度不动点集。此时任何 $\tau>0$ 均满足[单倍率稿 (P)][scale]。沿用[游走测度 (3)、(6)][radon]的 $\tau,\mathcal P,d_h(X)$，其中 $d_h(X)$ 为 $\mathcal P$ 中归一分离磁矩在第 $h,h+1$ 步的最大变差。令
$$
  D_0(X)=\sum_{h\in\mathbb Z}e^{-c|h|}d_h(X),\qquad
  D(X)=\sup_{0\le u\le\tau}D_0(\sigma_u X).
$$
$c>0$ 充分小，取在[单倍率稿末段][scale]允许的指数中。[游走测度 (5)–(6)][radon]对小的固定 $c$ 仍给 $\int D_0^{p_0} d\mu_0<\infty$，其中 $\mu_0$ 是连续时间平均前的 $\sigma_\tau$ 不变测度。使用该稿强版的 $p_0<1$。$D_0(\sigma_{j\tau}X)\le e^{c|j|} D_0(X)$。定义 $D$ 后立即有 (2)，且由紧时间上的连续性可测。

为使 (1) 对 $D$ 成立，需排除在两次离散观测中间的大幅摆动。由[单倍率稿 (8)][scale]对 $\mathcal P$ 中每枚磁矩 $M$，
$$
     \sup_{|u|\le 2\tau}|\partial_u M(\sigma_u X)|\le C D_0(X).
$$
故 $\sup_{0\le u\le\tau} d_h(\sigma_u X)\le C D_0(\sigma_{h\tau}X)$。由 $p_0<1$ 的次加性和 $\sigma_\tau$ 不变性，
$$
     \int D^{p_0}\,d\mu_0
     \le C\sum_h e^{-p_0 c|h|}\int D_0^{p_0}\,d\mu_0 <\infty .
$$
(2) 允许如[游走稿末节][radon]先作时间平均再归一。由 $D$ 有界得 (1)。这一步不以总质量有限为条件。

## 贴壳代表的上确界

[单倍率稿][scale]证明 (1) 时实际先控制了更强的量
$$
    A(X)=\sup_{\|\psi\|_{C^6}\le1}
          \|E[\Theta(\psi)\mid\mathcal F_X(Q_4^c)]\|_2,
           \qquad \operatorname{supp}\psi\Subset Q_1^\circ .
$$
条件期望指该稿中光滑窗的外侧代表。具体在该稿 (7) 后的峰值选择，取 $t=0$，给出 $A(X)\le C D_0(X)$。这比仅用 $\sqrt{b_X(1)}$ 的上盖更适于本处。按固定小倍 $a$ 缩放，使稍大的 $Q_{4a}$ 仍在 $B_{1/10}$ 内。由开壳条件独立，$\psi(\cdot/a)$ 的上述外侧代表 $Z$ 可在该小球内一枚壳上读取，有
$$
       E|Z|\le C D(X)\|\psi\|_{C^6}
$$
由 (2) 和应力换元得到。对单位球外任意可积 $G$，[局部平移 (1)][translation]遂使 $\langle\Theta(\psi((\cdot-z)/a))G\rangle_X$ 在 $z=0$ 附近的任意固定阶导数满足同一上盖乘 $C_k E|G|$。零阶用区域相对密度上盖。

最后用 $\delta_0=[\chi(s)(s_+)^7/7!]^{(8)}+q(s)$，其中 $\chi$ 为原点邻域恒一的紧支光滑截断，$q$ 光滑紧支。三坐标张量积把点配对化为有限个 $C^6$ 窗的平移导数，先取光滑逼近，使用上一段的再高一阶界。故点及其导数在外端 $L^1$ 单位球上一致受 $C_k D(X)$ 控制。按[点插入 (2)][point]取外侧的任意薄壳代表，用一次相似换元即证 (3)。

同一论证允许把切线上的任何固定分离配对中一枚迹换成 (3)。可测性只需求到标量配对层次。分离应力可用局部截断和有限窗极限，给定整面时用可数柱函数生成的有穷分割作条件化，再令分割递增。均值用可测概率核计算。有界代表的最优范数也可由外区可数稠密柱测试的对偶上确界读出。没有使用逐 $X$ 任选的代表在另一枚切线上的可测对应。

[slow]: ../../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[scale]: ../../../20261211-ising-c4-07-radial-comparison/orbit/trace.md
[stay]: ../../../20261211-ising-c4-07-radial-comparison/orbit/length.md
[radon]: ../../../20261211-ising-c4-07-radial-comparison/orbit/average.md
[point]: ../../../20261211-conformal-locality/local/point.md
[translation]: ../../../20261211-conformal-locality/local/translation.md
