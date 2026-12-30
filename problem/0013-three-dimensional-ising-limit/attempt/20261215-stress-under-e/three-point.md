# 一条轴上区分应力三点的两种结构

这一页是单独的条件推论。[主读数 (C)](ATTEMPT.md#只用二四自旋测量)仅需二、四自旋，完全不依赖这里的六自旋或应力三点输入。

## 读数

令 $D=P_3-\tfrac12(P_1+P_2)$，$J=P_1-P_2$。在同一原格上以 $-,0,+$ 表 $-ne_3,0,ne_3$，记

$$
X_n=\mathbb E_\nu[D_-D_0D_+],\qquad
Y_n=\mathbb E_\nu[J_-D_0J_+],\qquad
U_n=2X_n+15Y_n .
$$

按 [Chang 等 (2.4)–(2.8)](https://arxiv.org/pdf/2411.15300#page=8)，将分离的宇称偶 $\langle TTT\rangle$ 写作 $n_B$ 份自由实标量结构加 $n_F$ 份自由 Majorana 结构。两者各用同一平移荷，$C_T^{\rm free}=3/[2(4\pi)^2]$。若有下述分离输入，则

$$
\boxed{\displaystyle
  \lim_{n\to\infty}\frac{75Y_n-14X_n}{2X_n+15Y_n}
    =\frac{n_F}{n_B+n_F}.}
\tag{1}
$$

这个比值给出 $C_T$ 以外的一项应力自耦合数据。$n_B,n_F$ 是结构系数，不是微观自由粒子数。用[同文表 1](https://arxiv.org/pdf/2411.15300#page=4)的估计作对照，右侧约为 $0.01383$。分子有强抵消，实际测量还须控制统计误差和有限尺度修正。

## 额外输入

* 需同一 $L_n$ 的三处联合分离极限 $n^3(J,D)/L_n\leadsto-(W,N)$，其中 $W=T_{11}-T_{22}$，$N=T_{33}-(T_{11}+T_{22})/2=3T_{33}/2$。见 [v5 (7)][shear] 与[有限多个互离小盒的乘积论证][cal]。只知道两端二点的极限不够。
* 需同一个 $T$ 的分离三点具有守恒、无迹、含反射的共形协变性，并且应力的伸缩荷作用在另一应力上给出维数三。这时 $n_B+n_F=C_T/C_T^{\rm free}>0$。无须选定两应力重合时的局部项。若只取 (1)，已知结构分解及系数和非零就够。

**怎样核对应力自身的伸缩荷。** 若用[正交磁对差 (1)–(2)][proj]的外条件版本，在伸缩固定场上令 $F_r$ 为距离 $r$ 的两枚对称磁点的归一乘积沿两条正交方向之差。在任一固定缓冲外有 $F_r=c r^3(T(0):H)+o(r^3)$，$c\ne0$ 与 $r$ 无关，$H$ 为两方向投影之差。取 $v(x)=x$ 于内球，在外磁点积 $G$ 前截断为零。由 (W) 在分离点的作用，

$$
r\partial_r\langle F_rG\rangle
  =\langle T(e(v)^\circ)F_rG\rangle .
$$

两磁腿的增益正是归一化因子 $r^{2\Delta}$ 的对数导数。无迹应变仅在环带上。将等式以 $dr/r$ 从 $s$ 积到 $2s$，两边除以 $cs^3$。用[分离壳代表][shell]在环带配对取极限，左边系数为 $7$，右边为 $7/3$，给出作用在 $T:H$ 上的荷为三。再把外端 $G$ 也取成另一对磁点之差，最后在外端独立缩点，得到三应力的伸缩通量。此处需磁对投影可以与分离的应力壳代表配对。只在形式上对 $o(r^3)$ 求导不能给出该荷。分别在两个自由结构上用同一通量，线性即得系数和。

## 系数核算

采用 [Osborn–Petkou (4.20)–(4.25)](https://arxiv.org/pdf/hep-th/9307010#page=17) 的共线坐标，将其纵轴换为 $e_3$。令 $S=4\pi$，从分离三点中提出 $(S^3|x_{12}|^3|x_{23}|^3|x_{13}|^3)^{-1}$。记 $p=S^3(r-4t)$、$h=S^3(s+2t)$，其中 $r,s,t$ 仅指该文的三点系数。两维横向空间只留下这两个组合。按[自由场 (5.5)–(5.6)](https://arxiv.org/pdf/hep-th/9307010#page=19)和[(5.12)–(5.13)](https://arxiv.org/pdf/hep-th/9307010#page=20)将费米子换算为与一枚实标量具有相同 $C_T$ 的单位，得到

| 自由结构 | $64p$ | $64h$ | $32(-NNN)$ | $32(-WNW)$ |
| --- | ---: | ---: | ---: | ---: |
| 实标量 | $-13$ | $21$ | $675$ | $126$ |
| Majorana | $-32$ | $24$ | $540$ | $144$ |

表中最后两列为提出公因子后的张量收缩。由无迹性，纵向 $T_{33}^3$ 的系数为 $-8(p+3h)$，两枚 $W$ 夹 $T_{33}$ 的系数为 $-8h$。分别乘 $-(3/2)^3$ 和 $-3/2$ 即得表值。共线三距离为 $1,1,2$，故

$$
\frac{256S^3 n^9}{L_n^3}
\binom{X_n}{Y_n}\ \longrightarrow\
\begin{pmatrix}675&540\\126&144\end{pmatrix}
\binom{n_B}{n_F}.
$$

左乘 $(2,15)$ 与 $(-14,75)$ 分别得 $3240(n_B+n_F)$ 与 $3240n_F$。这证明 (1)，共同剪切因子的大小和符号都消失。另以 $A_n=\mathbb E_\nu[J(0)J(ne_3)]$ 核对，$n^6 A_n/L_n^2\to2C_T$ 给出独立的一致性关系

$$
 \frac{6075}{1024}\lim_n\frac{A_n^3}{U_n^2}
       =n_B+n_F=\frac{C_T}{C_T^{\rm free}} .
$$

[cal]: ../20261212-ising-trace-ward/calibrate.md#L39-L51
[proj]: ../20261212-ising-trace-ward/shear.md#L5-L28
[shear]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L384-L424
[shell]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L1104-L1118
