# 三动量有限部分穿过零轴

Lacia，ising-02。采用[三动量扣除 (1)–(4)](triple.md)的模型与候选输入，本页另直接使用 08 [右逆的积分式 (4)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md#右逆)。这里证明**极限函数**的连续延拓，取极限前的有限窗仍只在三个非零实动量上比较。允许 $m(S)=\infty$。

## 结论

[三动量稿 (1)](triple.md)的 $F$ 有唯一的连续延拓到 $\mathbb R^3\setminus\{0\}$，保留三槽对称、同时反号不变及 $-3$ 次齐次性。写 $Q(p,r)$ 为[二参数核](kernel.md)的 $\int\langle Z_p,N_{-r}\rangle dm$，$k(p,r)$ 为该稿扣过真剪切主项的长度核。则
$$
 \boxed{\begin{aligned}
     F(x,0,z)&=\frac{Q(-z,x)}{x^2(z-x)^2}
                  &&(xz\ne0,\ z\ne x),\\
     2(x+z)^2 F(x,0,z)&=k(x,-z)
                  &&(xz\ne0),\\
     F(0,0,z)&=B/|z|^3 &&(z\ne0).
 \end{aligned}}                                                     \tag{1}
$$
首行在 $x+z=0$ 仍适用，此时第二行本身不能定值。特别 $4F(1,0,-1)=Q(1,1)$，故[导数式 (1)](speed.md)与 07 的 $24F_*+J$ 规范一致。紧性另给 $|F(x,y,z)|\le C/(|x|+|y|+|z|)^3$。这不是对未扣除同号常数的余项所作的一致界。

## 一次中心范数的尾

按[三动量稿 (4)](triple.md#固定两个绝对值之和)写 $b_p,t_p,l_p$，$\mathscr X_j$ 是以 $j$ 次范数积各物理中心的内部 Hilbert 范数。对 $L\ge2$ 有
$$
       \|\mathbf1_{L\le\Lambda<2L}l_+\|_{\mathscr X_1}
                              =o(L^{-2})\qquad(L\to\infty).
                                                                    \tag{2}
$$
$l_-$ 同理，$l_p$ 在 $p$ 的离零紧段也有同样的一致小量，由长度伸缩即可。

确实 08 的右逆将 $l_+$ 写成 $(I-P)l_0$，$P$ 为到 $e^{-\lambda}\mathcal N$ 的径向投影，
$$
   G(\lambda)=-\int_1^\infty a^{-2}e^{-(a-1)\lambda}v(a\lambda)da,
      \qquad l_0(\lambda)=e^{-\lambda}\int_1^\lambda e^s G(s)\frac{ds}s .
$$
这里 $v$ 表该稿的右端项 $r-2v_c\in\mathscr X_1$，不用作剪切波记号。对任意 $L\ge1$，$G$ 在 $[L,2L]$ 的一次范数至多
$$
       \|\mathbf1_{\Lambda\ge L}v\|_{\mathscr X_1}
             \int_1^\infty a^{-5/2}e^{-(a-1)L}da
                              =o(1/L) .
$$
因为 $v(a\lambda)=a^{-1/2}\mathcal U_{1/a}v(\lambda)$，酉换元亦为中心一次等距，$v$ 的长度尾由支配收敛趋零。$l_0$ 取 $s=a\lambda$。在 $1/2<a<1$，以 $G$ 在 $[aL,2aL]$ 的上盖再积 $a^{-3/2}e^{-(1-a)L}$，费用 $o(L^{-2})$。$1/(2L)\le a\le1/2$ 时用 $G$ 的全局一次范数，费用 $O(\sqrt L\,e^{-L/2})$。更小的 $a$ 不出现。$Pl_0$ 在 $\mathscr X_1$ 有界，且 $(Pl_0)(2\lambda)=e^{-\lambda}(Pl_0)(\lambda)$，故尾指数小。得 (2)。

## 留下的交叉项

对 $xz\ne0$、实 $y\ne0$，置
$$
    D_y=\frac{\nu(y)}{y^2},\qquad D_0=\Lambda^2/2,\qquad
    B_x=|x| b_x,\qquad T_x=Z_x+B_x=|x|(t_x-l_x).
$$
本节 $B_x$ 是带下标的向量，与无下标的常数 $B$ 不同。由质心零及二阶矩，$|D_y|\le\Lambda^2/2$ 且在交换谱中逐点趋于 $D_0$。定义
$$
    R(x,y,z)=\int\left(
      \langle T_x,D_y Z_{-z}\rangle_X
                   -\langle B_x,D_y T_{-z}\rangle_X\right)dm(X).
                                                                    \tag{3}
$$
这是将 $Q_X(x,y,z)/y^2$ 中两端同取发散波的项扣掉。按[三动量稿 (4) 后](triple.md#固定两个绝对值之和)，所有剩项均可积并对 $xz\ne0$ 的参数连续，包括 $y=0$。例如两端同取 $l$ 可各付一次 $\Lambda$，若一端是 $b$ 则把两次 $\Lambda$ 交给有指数尾的该端。两端有 $t$ 时用短端的二幂上盖。

在 $x\to0$、$z$ 留在离零紧段、$y$ 有界时，
$$
   R(x,y,z)=\int\langle Z,D_y Z_{-z}\rangle_X dm
                        +o(\sqrt{|x|}).
                                                                    \tag{4}
$$
事实上 $T_x-Z$ 是 $-|x|l_x$ 与 $((1+|x|\lambda)e^{-|x|\lambda}-1)Z$ 之和。前者由伸缩得 $\mathscr X_1$ 范数 $O(\sqrt{|x|})$，在每个固定长度上截断 $\Lambda\le L$ 后至多 $\sqrt{|x|}\|\mathbf1_{\Lambda\le |x|L}l_{\operatorname{sgn}x}\|_{\mathscr X_1}=o(\sqrt{|x|})$。后者按[混合 (2)](../balance/mixed.md)及 $\min(1,x^2\lambda^2)$ 逐段求和，代价同阶，在固定上截断后为 $O_L(x^2)$。另一槽 $D_y Z_{-z}$ 在 $\mathscr X_\infty$ 一致有界，且有一致的长度指数尾，故对应总误差为 $o(\sqrt{|x|})$。

对第二项，用长度换元将每个二幂段 $[L,2L)$ 送到 $[1,2)$，得到
$$
    \|\mathbf1_{L\le\Lambda<2L}B_x\|_{\mathscr X_\infty}
                           \le C |x|\sqrt L\,e^{-|x|L}.
$$
确实在单位段上 $e^{-\lambda}b^{\rm ang}_{\operatorname{sgn}x}$ 的无穷范数有界，换元只将指数改为 $e^{-|x|L\lambda}$，并引入 $\sqrt L$。在同一段上 $D_y T_{-z}$ 的一次范数于 $L\ge1$ 一致有界且于 $L\to\infty$ 一致趋零，由 (2) 及 $t_{-z}$ 的二幂指数上盖。$L<1$ 时由短端上盖知其范数亦有界。所有二幂段的 $|x|\sqrt L\,e^{-|x|L}$ 之和至多 $C\sqrt{|x|}$，任何固定上截断后的和为 $O_L(|x|)$。故配对总和为 $o(\sqrt{|x|})$，得到 (4)。

由[标量接触 (4)](../balance/mixed.md)，(4) 右边的积分等于 $Q(-z,y)/y^2$，在 $y=0$ 为 $B/|z|$。这些值连续，因 $Q(-z,y)/y^2=Q(y,-z)/z^2$，$Q(0,-z)=B|z|$。这一步对每个 $x$ 都已先去掉中心截断，故不会出现 $A_h$ 乘 $o(1)$ 的误差。

## 固定和的差式

取 $x,z$ 与 $x',z'$ 符号分别相同，$|x|+|z|=|x'|+|z'|$。在非零动量上记
$$
          c=\frac{|xz|}{|x'z'|},\quad
                d=x+z-y,\qquad d'=x'+z'-y .
$$
由[三动量稿 (1)、(3)](triple.md)，
$$
         d^2 F(x,y,z)-c(d')^2 F(x',y,z')
                       =R(x,y,z)-c R(x',y,z').                     \tag{5}
$$
确实两份纯 $b$ 项消掉，$Q^0$ 也消掉。同号时 $d=d'$，故 $C_hL$ 抵消。混号时本来就没有这项。所有取极限的量都已在三动量稿分别给出。

## 只消去一个坐标

先令 $x\to0$，$y,z$ 趋于非零且不相等的值。取 $|x'|=(|x|+|z|)/3$，$|z'|=2|x'|$，符号按 (5) 选。则 $c\to0$，右侧的参照三元组在各开象限的紧片内，至多切换符号。用 (4)–(5) 和 $d\to z-y\ne0$，得 $F(0,y,z)=Q(-z,y)/(y^2(z-y)^2)$。按置换即 (1) 首行。由[二参数核 (1)](kernel.md)的公式得第二行在 $z\ne x$ 时成立。

剩下 $y\to0$ 而 $x,z$ 趋于同一非零值。仍用 (5)，此时 $x,z$ 同号，$d=d'$ 远离零。$x',z'$ 的极限不同，所以上一段已给 $F(x',0,z')$。在 $y=0$ 的 $R$ 之差为
$$
          R(x,0,z)-c R(x',0,z')
                       =\tfrac12\big(k(x,-z)-c k(x',-z')\big).
$$
原因是原式两端同取 $b$ 仍逐长度消失，剩项绝对可积。将 $\Lambda^2/2$ 配对按[二参数核 (1)](kernel.md)以同一列窗读取，$K^0(x,-z)=K^0(x',-z')=0$。故 (5) 使 $F(x,0,z)$ 在相等处也由 (1) 第二行连续给出。整个单零层的连续性由这两个相互重叠的公式得到。

## 同时消去两个坐标

设 $x,y\to0$、$z$ 留在任意离零紧段。取同样的 $x',z'$，它们的绝对值留在正紧段。此时参照 $F(x',y,z')$ 已由单零层的连续性保持有界，$R(x',y,z')$ 也有界。还有 $Q(y,-z)=B|z|+o(\sqrt{|y|})$。确实差为 $-\int\langle v_y,N_z\rangle_Xdm$，$N_z\in\mathscr X_1$，而 $v_y/\sqrt{|y|}$ 的单条范数一致有界，在每条切线上弱趋零。后者先在任一离零紧质量段由有理波公式得出，再用零质量无原子及密度。对 $N_z$ 用[混合 (2)](../balance/mixed.md)的共同二幂可积上盖以及逐条连续性，便得关于 $z$ 的紧段一致性。由 $c=O(|x|)$、$d^2=z^2+O(|x|+|y|)$ 和 (4)–(5)，
$$
         F(x,y,z)=\frac{B}{|z|^3}+o\left(\sqrt{|x|+|y|}\right).
                                                                    \tag{6}
$$
以上论证先对非零坐标列，已补值点的连续性和同一余项由取任意近的非零坐标逼近给出。由置换及齐次性得到全部 (1)。

**范围。** 穿轴后得到与 06 [三变量 (1)](../../20261211-c4-06-exterior-response/scalar/triple.md)形式相同的连续齐次余项。无穷测度下的有限部分额外扣除了同号项，不能据此对原有发散的核直接使用 Cauchy 不等式。
