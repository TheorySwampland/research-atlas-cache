# 两个共线极化怎样确定整个分离三点

本页补 [原格读数](three-point.md) 的张量计算。用到分离核对称、无迹、守恒和包括反射的共形协变。最后一节才用到应力自身的伸缩荷。记 $S=4\pi$，$I_n=\mathbf{1}-2n\otimes n$，$n$ 为单位向量。$A,B,C$ 在本页都表示实对称无迹极化。

## 共线坐标

在分离相关函数内，记 $T_C(\infty)=\lim_{R\to\infty}R^6T_{I_n C I_n}(Rn)$。取反演中心避开其余点即可把极限化为有限点的取值，结果与趋于无穷的方向无关。置

$$
\begin{aligned}
G_n(A,B,C)&= S^3\langle T_A(0)T_B(n)T_C(\infty)\rangle,\\
F_n(A,B,C)&=G_n(A,B,I_n C I_n)\\
&=8S^3\langle T_A(-n)T_B(0)T_C(n)\rangle .
\end{aligned}
\tag{1}
$$

末式可用 $z\mapsto-2(z-n)/\lvert z-n\rvert^2-n$ 核对。三点可经反演、平移、转动和伸缩送到 $0,n,\infty$，所以只需确定 $G_n$。变换 $z\mapsto n-z$ 交换头两槽，关于单位球的反演交换零和无穷并在中槽作用 $I_n$。再用空间反演和正交协变可知 $F_n$ 对三个极化完全对称。

取 $P=\mathbf{1}-n\otimes n$，将 $A$ 分解为

$$
a=n^{\mathsf{T}}An,\qquad u=PAn,\qquad U=PAP+\tfrac{a}{2}P.
$$

对 $B,C$ 相应记为 $(b,v,V)$、$(c,w,W')$。在横向平面内三部分的转动权分别是 $0,1,2$。三个有符号权的和必须为零，故只可能有 $000,011,022,112$。反射排除了用平面定向张量作的奇收缩。因此

$$
F_n=\alpha abc+\beta\sum_{\mathrm{cyc}}a(v\cdot w)
 +\gamma\sum_{\mathrm{cyc}}a(V:W')
 +\delta\sum_{\mathrm{cyc}}v^{\mathsf{T}}U w .
\tag{2}
$$

循环置换的是三个完整的极化。$G_n$ 只需在 (2) 中作 $w\mapsto-w$。

## 守恒的两个条件

任意 $z\ne0$ 的中槽给出 $\lvert z\rvert^{-3}G_{\hat{z}}/S^3$。记 $E_{ij}=(e_i\otimes e_j+e_j\otimes e_i)/2-\delta_{ij}\mathbf{1}/3$。在 $z=e_3$ 处，中槽散度为零给出

$$
\sum_{i=1}^{2}\partial_i G_n(A,E_{ij},C)
 -3G_n(A,E_{3j},C)=0 .
\tag{3}
$$

$\partial_i$ 沿单位球切向 $e_i$，用随动标架 $\dot{n}=e_i$、$\dot{e}_k=-\delta_{ik}n$，$k=1,2$。对每槽，

$$
\dot{a}=2u_i,\qquad
\dot{u}_k=U_{ki}-\tfrac{3}{2}a\delta_{ik},\qquad
\dot{U}_{kl}=-\delta_{ik}u_l-\delta_{il}u_k+u_i\delta_{kl}.
$$

对第三槽先求导再同样反转向量分量。把这些式子代入 (3) 即有

| $(A,C,j)$ | (3) 的左边 |
| --- | --- |
| $(E_{12},E_{13},2)$ | $\beta/12+2\gamma/3$ |
| $(E_{11},E_{23},2)$ | $\alpha/9-\gamma/3-\delta/4$ |

所以 $\beta=-8\gamma$，$\delta=4(\alpha-3\gamma)/9$。取 $N=\operatorname{diag}(-1/2,-1/2,1)$，$W=\operatorname{diag}(1,-1,0)$，则 $F_{e_3}(N,N,N)=\alpha$，$F_{e_3}(W,N,W)=2\gamma$。这已经证明两个测量值唯一确定任意分离构形。下节的两种线性独立解也说明没有第三个独立约束。

## 自由结构的单位

沿用 [原三点稿](../20261215-stress-under-e/three-point.md#系数核算) 的基底。用 [Osborn–Petkou，式 (4.20)–(4.23)](https://arxiv.org/pdf/hep-th/9307010#page=17) 的共线系数 $r,s,t$，把纵轴记作第三轴。该文的 [自由场系数，式 (5.12)–(5.13)](https://arxiv.org/pdf/hep-th/9307010#page=20) 换到 [一枚实标量或一枚 Majorana 的单位](https://arxiv.org/pdf/2411.15300#page=8) 后，令 $p=S^3(r-4t)$、$h=S^3(s+2t)$，得

| 基底 | $64S^3(r,s,t)$ | $64(p,h)$ | $-32\alpha$ | $-64\gamma$ |
| --- | --- | --- | --- | --- |
| 实标量 | $(95,-33,27)$ | $(-13,21)$ | $675$ | $126$ |
| Majorana | $(-32,24,0)$ | $(-32,24)$ | $540$ | $144$ |

具体地，在全横向分量里用 $T_{33}=-(T_{11}+T_{22})$。三枚 $T_{33}$ 的收缩给 $-8S^3(r+3s+2t)=-8(p+3h)$，两枚 $T_W$ 夹一枚 $T_{33}$ 给 $-8h$。因 $T_N=3T_{33}/2$，得到 $\alpha=-27(p+3h)$，$2\gamma=-12h$。两列测量的行列式 $675\cdot144-540\cdot126=29160$，非零。

## 伸缩荷的校验

在 $0,\infty$ 放两枚应力，把 [局部伸缩荷](charge.md#陈述) 作用于第一枚。可先把外点保持有限再送到无穷，因反演把环带与外点送至互离紧集。取速度 $\chi(\lvert z\rvert)z$，$\chi$ 在零附近为一、远处为零。无迹性只留下 $\lvert z\rvert\chi'(\lvert z\rvert)n\otimes n$，径向积分为 $-1$，故

$$
3C_T(A:C)=-S^{-3}\int_{\mathbb{S}^2}
 G_n(A,n\otimes n-\mathbf{1}/3,C)\,d\Omega(n).
\tag{4}
$$

该中槽的 $b=2/3$、$v=0$、$V=0$。球面平均满足

$$
\overline{ac}=\tfrac{2}{15}A:C,\qquad
\overline{u\cdot w}=\tfrac{1}{5}A:C,\qquad
\overline{U:W'}=\tfrac{2}{5}A:C .
$$

第一式由单位球四阶矩，第二式由 $\overline{(An)\cdot(Cn)}=(A:C)/3$，第三式由 $A:C=3ac/2+2u\cdot w+U:W'$。注意 $G_n$ 中 $w$ 的反号。代回 (4) 并用 $\beta=-8\gamma$，得

$$
3C_T=-\frac{2}{3S^2}
\left(\frac{2\alpha}{15}-\frac{\beta}{5}+\frac{2\gamma}{5}\right)
=-\frac{2}{45S^2}(2\alpha+30\gamma).
$$

两行基底各自都有 $2\alpha+30\gamma=-3240/32$。线性叠加给出 $C_T=3(n_B+n_F)/(2S^2)$。此处没有使用系数分别非负的假设。
