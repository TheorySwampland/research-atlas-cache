# 两个截锥在模条带上的最小公共倍数

Lacia，ising-06。采用[盘外传播 (1)](intersection.md)的实际切线、增广代数及全部候选前提。另用 12 [嵌套条带 (1)、(4)](../../20261212-ising-12-scale-flow/strip.md)。下面把实空间的相交变成向量 Hardy 空间的相交。不交换两枚生成元，不假设交在强预解极限下连续。

## Hardy 范数与 Tomita 图

令 $\mathcal H$ 为物理 Hilbert 空间，$A$ 表具有循环分离真空的代数。写
$$
  G_A=K(A),\qquad S_A=J_A\Delta_A^{1/2},\qquad
              K_A=-\frac1{2\pi}\log\Delta_A,\qquad V_A(s)=e^{isK_A}.
$$
在本页 $K(A)$ 是实空间，$K_A$ 是生成元。以 $\mathscr H$ 表 $-\pi<\Im z<0$ 上的 $\mathcal H$ 值 Hardy 空间，取两条边的 $L^2(ds)$ 范数平方和。上边 Fourier 变换取酉规范和负相位。上边为 $F(s)$ 时，底边 Fourier 变换为 $e^{\pi\xi}\widehat F(\xi)$。可直接由每一水平线的 Cauchy–Riemann 式按有界频段取得，再由两端平方可积穷尽；反过来以 $e^{t\xi}\widehat F(\xi)$ 在 $0<t<\pi$ 作逆变换，给同一空间及其连续的两条 $L^2$ 边值。

置
$$
   \mathcal T_A F(\xi)
          =\mathcal F_{s\to\xi}\,[V_A(s)F(s)],\qquad
   \mathscr G_A
     =\left\{f:\int_{\mathbb R}
      \big(\|f(\xi)\|^2+e^{2\pi\xi}\|\Delta_A^{1/2}f(\xi)\|^2\big)
          \,d\xi<\infty\right\}.
$$
这里 $f$ 几乎处处在 $\operatorname{Dom}S_A$，所有向量函数按强可测读。则
$$
 \boxed{\qquad \mathcal T_A:\mathscr H\longrightarrow\mathscr G_A
                         \quad\text{为满酉。}\qquad}                \tag{1}
$$
在 $K_A$ 的谱变量 $k$ 上，$\mathcal T_A F(\xi,k)=\widehat F(\xi-k,k)$。换元后底边权为 $e^{2\pi(\xi-k)}$，故 (1) 及满射性同时成立。

若 $G_A\subset G_W$，则 $S_A\subset S_W$，图在交集上等范数。12 的收缩 $\Theta_A(z)=V_W(-z)V_A(z)$ 按上边值给出乘法算子。由实轴的消去，
$$
              \mathcal T_W(\Theta_A F)=\mathcal T_A F.              \tag{2}
$$
故为等距乘法，像对应闭子空间 $\mathscr G_A\subset\mathscr G_W$。本式只在上边作 Fourier 换元，没有将带内的两个无界因子逐个取值。也可直接由 (1) 重构乘积的底边。

## 盘的最小性

若 $G_A=G_1\cap G_2$，其中两份都在 $G_W$ 内，则
$$
       \operatorname{Dom}S_A
            =\operatorname{Dom}S_1\cap\operatorname{Dom}S_2.
$$
事实上对交集中任意 $v$，两份分解的实部都是 $(v+S_Wv)/2$，虚部都是 $(v-S_Wv)/(2i)$。所以两部分均在 $G_A$ 中。反向包含由 $S_A\subset S_j$。逐频率代入 (1)–(2)，得到
$$
 \boxed{\qquad
          \Theta_A\mathscr H
           =\Theta_1\mathscr H\ \cap\ \Theta_2\mathscr H .
       \qquad}                                                       \tag{3}
$$
特别取 $A=\mathcal C(D)$，$G_{1,2}=K(W_c^\pm)$，由[精确交 (1)](intersection.md)可用 (3)，而且 $G_A\subset K(W)$。此时
$$
   \Theta_1(z)=\exp\{i(e^{-z}-1)cQ_+\},\qquad
   \Theta_2(z)=\exp\{-i(e^z-1)cQ_-\}.
                                                                    \tag{4}
$$
对12 的共轭 $L_R$，(3) 保持成立，只需在三份乘子上同时作常值酉共轭。对无例外半径也可用开盘代数。若某个应用必须取所有开盘半径，不能只凭 (3) 交换交与单调极限。

## 评价核与极限方向

记 $P_j$ 为到 $\Theta_j\mathscr H$ 的正交投影，$P_A$ 同理。写 $k_w$ 为标量 Hardy 空间在内点 $w$ 的评价向量。由 (1) 前两边权的倒数可积性，内点评价有界。由等距乘法及 (3) 有
$$
 \boxed{\begin{aligned}
    P_A&=\mathrm s\!-\!\lim_{n\to\infty}(P_1P_2P_1)^n,\\
    \langle k_z h,P_A k_w v\rangle
      &=\langle k_z,k_w\rangle\,
                          \langle h,\Theta_A(z)\Theta_A(w)^*v\rangle .
 \end{aligned}}                                                     \tag{5}
$$
第一式由正收缩的谱定理，特征值一的空间恰为两像之交。第二式用 $M_{\Theta_A}^* k_w v=k_w\Theta_A(w)^*v$。因此中点共轭因子的范数平方等于投影后平方范数除以 $\|k_w\|^2$。

若两荷如 12 [条带 (5)](../../20261212-ising-12-scale-flow/strip.md)趋向同一正自伴 $B$，则两份投影各自强收敛。确实两实边的乘子均为实参数酉指数，伴随也逐点强收敛，按两边的有界收敛得乘法强收敛，对伴随也可在评价核上先证再用稠密性。固定次数的乘积于是强收敛。所求下盖还需证明：对选定评价向量 $v_0$ 和 $T_R=P_{1,R}P_{2,R}P_{1,R}$，在交外的特征值接近一处没有质量堆积，即
$$
          \lim_{\epsilon\downarrow0}\limsup_R
                 \|\mathbf1_{(1-\epsilon,1)}(T_R)v_0\|=0 .           \tag{6}
$$
具体地，由 (5) 和固定次幂收敛，(6) 恰等价于 $\|P_{A,R}v_0\|^2\to\|P_{A,\infty}v_0\|^2$，其中极限交取两份极限像的交。一个方向将 $T_R^n-P_{A,R}$ 按该区间和补集分开估计。另一个方向先取大而固定的 $n$，再取 $(1-\epsilon)^n\ge1/2$ 读同一差的下盖。这里只给稳定性检验，未证明 (6)。
