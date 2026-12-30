# 唯一的应力多重态与磁点对恢复

采用 [共同单位](ATTEMPT.md#共同单位)。本页中的态都在同一磁场生成的径向 Hilbert 空间内，已除去零范数向量。算符相等指分离插入相等。

## 唯一性

**命题。** 在翻号偶部，按普通二阶张量变换的对称无迹、维数三、自旋二初级多重态恰有一份。若把平移 Ward 中磁场位移的系数定为一，则这份应力张量的归一化唯一。

[旧稿](../20261211-scale-rigidity/mirror/level.md#结论) 已陈述这个重数结论。[应力主定理][statement] 中明说的唯一性是两实数 $\ell_D,\ell_F$ 的唯一性。以下只调用该定理证明中用过的较小对称子空间。

令 $V$ 为实对称无迹 $3\times3$ 矩阵空间，$R$ 在其上作用为 $A\mapsto RAR^{\mathsf{T}}$。一个这样的多重态给出线性映射 $A\mapsto U_A$，交织 $O(3)$ 作用，像落在翻号偶、径向能量为三的空间中。取

$$
H=e_1\otimes e_2+e_2\otimes e_1.
$$

$U_H$ 在第一、第二坐标反射下分别取负，在第三坐标反射和交换前两轴时不变。这恰好是 [剪切子空间][sector] 的全部对称条件。[单重性][simple] 给出其中能量三的空间至多一维。[平移检验][detect] 给出非零的 $T_H$ 态，故 $U_H=bT_H$。

旋转 $H$ 得到另两枚非对角极化，再将各坐标平面旋转 $\pi/4$ 可得两个独立的对角差。这五个方向张成 $V$。交织性和线性因此给出 $U_A=bT_A$ 对每个 $A$ 成立。非零平移响应把 $b$ 固定为一。这里计数的是多重态，单个多重态有五个分量。没有对翻号奇的场、赝张量、任意改进项或重合点的局部项作唯一性断言。

## 磁点对

**命题。** 取任意互相正交的单位向量 $e,f$，令 $A_{ef}=e\otimes e-f\otimes f$。$r$ 始终表示两枚磁点之间的距离。置

$$
\begin{aligned}
P_e(r,x)&=r^{2\Delta}\sigma(x+re/2)\sigma(x-re/2),\\
D_{ef}(r,x)&=\frac{P_e(r,x)-P_f(r,x)}{r^3},&
\lambda&=-\frac{3\Delta}{8\pi}.
\end{aligned}
$$

对任意有限个彼此分离且避开 $x$ 的磁场和应力张量的乘积 $\mathcal{O}$，有

$$
\boxed{\displaystyle
\lim_{r\downarrow0}\langle D_{ef}(r,x)\mathcal{O}\rangle
      =\frac{\lambda}{C_T}\langle T_{A_{ef}}(x)\mathcal{O}\rangle .}
\tag{1}
$$

**已有部分。** [磁点对投影][pair] 和 [分离乘积][fusion] 给出一个与背景无关的非零常数乘以右端的应力核。两方向相减消去标量项。稿中 `eq:fusion` 和 [Lean 的 Fusion][lean-fusion] 以半间距 $s$ 的三次幂作分母，换成 $r=2s$ 要把那里常数除以八。取 $e=(e_1+e_2)/\sqrt{2}$、$f=(e_1-e_2)/\sqrt{2}$ 时 $T_{A_{ef}}=2T_{12}$，与 [早期公式](../20261211-conformal-locality/escape/length/shear.md#结论) 的因子二一致。

**确定常数。** 取 $x=0$，$e=e_1$，$f=e_2$，$A=A_{ef}$，$\mathcal{O}=T_A(e_3)$。由 [已定标的 $T\sigma\sigma$][normal]，两枚磁点到 $e_3$ 的距离都为 $(1+r^2/4)^{1/2}$，向量 $\widehat{V}$ 分别沿 $e_1$ 或 $e_2$，故

$$
\langle D_{ef}(r,0)T_A(e_3)\rangle
=\frac{2\lambda}{(1+r^2/4)^3},\qquad
\langle T_A(0)T_A(e_3)\rangle=2 C_T .
$$

相除得 (1)。仅由三点公式只能完成这一步标定。任意背景下其余项消失用到了前面的磁点对投影。

## 固定外区的极限

下面说明在 [局部共形荷](charge.md) 中怎样把 (1) 放进积分。固定 $x,e,f$，让有限个外部位置在互相分离且离 $x$ 有正距离的紧集上变化，极化留在有界集内。此时 (1) 的收敛对这些外部参数一致。

取以 $x$ 为心的固定小立方体，在其它点处也取固定半径的小立方体，使闭包间均有正间距。把磁点对先用各自的小壳表示，再投影到第一只立方体的外部资料。[壳极限][strong] 给出该投影与 $(\lambda/C_T)T_{A_{ef}}$ 的同一外区代表之差 $E_r$ 满足 $\|E_r\|_2\to0$。这里 $T_{A_{ef}}$ 也只在这个固定外区上读。

按 [互离壳的替换][exchange]，其余插入可同时换成各自固定半径的壳代表，乘积 $G$ 只读第一只立方体之外。每个代表在固定半径上 [本质有界][bound]。平移给出各中心同一个界，极化取有限基后用线性即可。因此配对误差至多为 $\|E_r\|_2\sup\|G\|_2=o(1)$。任意分离构形紧集可用有限多个这样的邻域覆盖。

## 直接后果

所有对角差和非对角极化都可用 $A_{ef}$ 线性生成。由 (1) 每次只替换一个应力槽，可以从 $2k+m$ 点的纯磁关联按次序恢复 $k$ 个应力和 $m$ 个磁点的任意分离关联。每步固定其它点，对下一步再取极限，无须假定多对同时碰撞时的展开。

特别地，两端都取 $e_1,e_2$，中心相距一个 $e_3$，就有

$$
\lim_{t\downarrow0}\lim_{r\downarrow0}
\langle D_{e_1e_2}(r,0)D_{e_1e_2}(t,e_3)\rangle
=\frac{2\lambda^2}{C_T}.
\tag{2}
$$

这给出连续磁四点的一种 $C_T$ 测量。[固定原格读数](../20261215-stress-under-e/ATTEMPT.md#L58) 用最近邻键差，极限顺序与本式不同。

[statement]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L269
[sector]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Shear/Sector.lean#L20
[simple]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Cone/Main.lean#L20
[detect]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L813
[pair]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L985
[fusion]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L1177
[normal]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L258
[lean-fusion]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Primary/Basic.lean#L53
[strong]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Shear/Fusion/Strong.lean#L26
[exchange]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Joint/Fusion/Exchange.lean#L25
[bound]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/stress-tensor-lean/output/StressTensor/Joint/Fusion/Bound.lean#L52
