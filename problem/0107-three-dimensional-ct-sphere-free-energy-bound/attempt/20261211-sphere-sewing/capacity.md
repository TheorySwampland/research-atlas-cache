# 双锥排序的应力参照量

**结果与缺口**　给出与 [互信息凸性](dihedral.md) 共用几何和归一化的应力比较量。在非均匀切口上，对尺度积分后，其排序差恰为圆上的 $\dot H^{1/2}$ 二次型。对同心变换，互信息与应力各给一个精确的正矩，实际未知的是二者的锐常数比较和全局扇区匹配。以下没有假设互信息等于应力协方差。

## 同心球

设内外半径为 $r,1$，$0<r<1$，$z=2\sqrt r/(1-r)$，$\nu=\pi^4 C_T/6$。取两个标准的局域应力积分

$$
K_A=2\pi\int_{|X|<r}\frac{r^2-|X|^2}{2r}T_{00}(X)\,d^2X,\qquad
K_E=2\pi\int_{|Y|>1}\frac{|Y|^2-1}{2}T_{00}(Y)\,d^2Y .
$$

先只定义这两个积分的分离点交叉协方差 $C(z)$，不需要各自的方差。与 [2506.10917v1](https://arxiv.org/abs/2506.10917v1) 所讨论的球形模哈密顿量两点函数有关。若实际代数的单侧模算符有额外边界项，须另行计入，下面的 $C$ 始终只取题面的总应力积分。

等时应力核为 $2C_T/(3|X-Y|^6)$。两角平均所需的展开是

$$
\int_0^{2\pi}\frac{d\theta}{2\pi}(1-2q\cos\theta+q^2)^{-3}
=\sum_{n\ge0}\binom{n+2}{2}^2 q^{2n},\qquad q=|X|/|Y| .
$$

两边径向积分分别给 $r^{2n+4}/[2(n+1)(n+2)]$ 和 $1/[2(n+1)(n+2)]$，故

$$
\boxed{C(z)=\nu\frac{r^3}{1-r^2}=\frac\nu4 z-\nu+O(z^{-1}).}
\tag{1}
$$

例如通常的实标量边界算符 $2\pi\xi\int_{\partial A}\phi^2$，$\xi=1/8$，若两边都按同号添加，它们的额外协方差为 $(\pi^2/32)r/(1-r^2)$。这是由 $2\langle\phi(X)\phi(Y)\rangle^2=1/(8\pi^2|X-Y|^2)$ 得出的，交叉 $T,\phi^2$ 的分离点两点函数为零。因 $r/(1-r^2)=z^2/(4\sqrt{1+z^2})$，此项改变斜率却没有常数项。它的二阶导数变号，不应包含在下列正核中。

直接求导，

$$
C''(z)=\frac{3\nu r^2(1-r)^3(5+4r+r^2)}{2(1+r)^5}\ge0,
\qquad \int_0^\infty z C''(z)\,dz=\nu .
\tag{2}
$$

记 $J$ 为 [双锥排序](dihedral.md) 的同心互信息。于是

$$
\boxed{
2(F-k_s C_T)=
2(F-F_{\rm MI})+
\int_0^\infty z\,[dJ'_+(z)-\alpha_s C''(z)\,dz],
\qquad \alpha_s=\frac{12k_s}{\pi^4}.
}
\tag{3}
$$

它比较两个有限一阶矩。两个正测度的逐点大小关系没有从正性推出。

## 有限角版本

记 $H_\lambda(\theta)=\sqrt{1-\lambda^2}/(1-\lambda\cos\theta)$，
$0<\lambda<1$，尖括号为圆周均匀平均。对 $G=J,C$，令

$$
\mathcal E_\lambda[G](z)=\langle G(zH_\lambda)\rangle-G(z)\ge0 .
$$

若 $G(0)=0$，$G(z)=A z-B+o(1)$，则

$$
\boxed{\displaystyle
\int_0^\infty \mathcal E_\lambda[G](z)\frac{dz}{z}
=B\log\frac{1+\sqrt{1-\lambda^2}}{2\sqrt{1-\lambda^2}}.}
\tag{4}
$$

先减去 $A z$，均值为一使左侧不变。再以有限积分限换元，低端差趋零，高端差趋 $-B\log H_\lambda$。固定的 $H_\lambda$ 有正下界和有限上界，故能取平均。平均对数可由 $\lambda=2p/(1+p^2)$ 的 Poisson 核展开得到。$J$ 的 $B$ 为 $2F_{\rm MI}$，$C$ 的 $B$ 为 $\nu$。这给出 (3) 的无穷小角变分以外的版本，无需对 $J$ 作两次普通求导。

## 角核

用 [dihedral.md](dihedral.md) 的两个固定顶点，时间间隔记为 $T$。设两个正逆半径变量为 $a=T/g-2$、$b=2-T/h$，它们均可随方向改变。同心构型取 $ab=4/z^2$。为构造应力参照，令 $X=2(1-\cos(\theta-\phi))$，定义

$$
\begin{aligned}
G_X(ab)&=\pi^2 C_T X^2\int_a^\infty\int_b^\infty
\frac{(u-a)(v-b)}{(uv+X)^5}\,du\,dv,\\
\mathcal C[a,b]&=\int_0^{2\pi}\int_0^{2\pi}G_X(a(\theta)b(\phi))\,d\theta\,d\phi.
\end{aligned}
\tag{5}
$$

第一式只依赖 $ab$，同时 $a\mapsto c a,b\mapsto b/c$ 的换元不改变它。核的几何来由可直接用两射线说明。在点 $(-r+s,sn)$、$(1-w,wm)$ 处取切矢 $l=(1,n),l'=(-1,m)$。平方间隔为 $D^2$。平直的反演收缩满足 $D^2(l\cdot I\cdot l')=T^2(1-n\cdot m)$。改用 $u=T/s-2,v=2-T/w$，则 $D^2=sw(uv+X)$。乘两侧的局域模权 $2\pi s^2(1-s/g)\,ds$ 与 $2\pi w^2(w/h-1)\,dw$，取向相应变换，就得到 (5) 的被积式。在紧化外锥，$v$ 延伸到 $+\infty$，须包括越过平直坐标无穷远的部分。这里可把 (5) 完全当成显式参照泛函，下面独立核定它和圆盘积分的相容性，不需要对一般锥切口宣称模哈密顿量无边界项。

### 核对常数剖面

以 $P=ab$ 作 Mellin 变量。$1/2<\Re s<3$ 时，

$$
\int_0^\infty P^{s-1}G_X(P)\,dP
=\pi^2 C_T X^{s-1}\frac{\mathrm B(s+2,3-s)}{s^2(s+1)^2}.
$$

令 $u=aU,v=bV$ 后先对 $P$ 积分，两个剩余的一维积分都是 $\int_1^\infty (U-1)U^{-s-2}dU=1/[s(s+1)]$。角核 $X^{s-1}$ 的双角积分为 $4\pi^2\Gamma(2s-1)/\Gamma(s)^2$。故总 Mellin 变换为 $\nu\mathrm B(3-s,2s-1)$，与 (1) 中令 $P=(1-r)^2/r$ 的直接变换相同。这证明常数剖面时 $\mathcal C[a,b]=C(z)$。

### 尺度积分

对 $X>0$，写 $g_X(t)=G_X(e^t)$。由于 $\partial_{\log a}\partial_{\log b}=\partial_t^2$，有

$$
g_X''(t)=\pi^2 C_T X^2 P\int_P^\infty \frac{\log(w/P)}{(w+X)^5}\,dw\ge0,\quad P=e^t,
\qquad \int_{\mathbb R}g_X''(t)dt=\frac{\pi^2 C_T}{12X}.
$$

第二式交换正积分，用 $\int_0^w\log(w/P)dP=w$。取 $f>0$ 光滑，$h=\log f$，定义

$$
\mathscr D_C(f)=\int_0^\infty
\left[\langle C(z/f)\rangle-\mathcal C[af,bf]\right]\frac{dz}{z}.
$$

每一对角的被积式可对称写成 $[g_X(t+d)+g_X(t-d)]/2-g_X(t)$，其中 $t=\log P+h(\theta)+h(\phi)$，$d=h(\theta)-h(\phi)$。它非负。二阶差分的三角权重积分为 $d^2$，而 $|d\log z|=|dt|/2$，故由 Tonelli 定理

$$
\boxed{\displaystyle
\mathscr D_C(f)=\frac{\pi^2 C_T}{48}
\int_0^{2\pi}\int_0^{2\pi}
\frac{(h(\theta)-h(\phi))^2}{2(1-\cos(\theta-\phi))}\,d\theta\,d\phi
=\frac{\nu}{2}\sum_{n\ne0}|n|\,|\widehat h_n|^2 .}
\tag{6}
$$

最后用归一化 Fourier 系数和 $\langle (1-\cos n\theta)/(1-\cos\theta)\rangle=|n|$。特别地 $f=1/H_\lambda$ 时，$\widehat h_n=-p^{|n|}/|n|$ 对 $n\ne0$ 成立，故 (6) 等于 $-\nu\log(1-p^2)$，正是 (4) 的结果。这里的正规化使两个积分一致，并没有重定义 $F$。

## 同一变形下的互信息

以 $\mathcal I[a,b]$ 记上述双锥互信息。在固定 $z$ 下取 $ab=4/z^2$，$a,b$ 都是常数。在计算 $\mathcal I[af,bf]$ 时，总可选 $b$ 使 $b\max f<2$。取双锥交圆的两个法向作独立伸缩且伸缩积为一的共形变换，保持两顶点与交圆各点，作用为 $a\mapsto c a,b\mapsto b/c$。也可把两锥映成相交的两零平面，变换就是沿交线法向的 Lorentz boost。因而选取 $b$ 不影响结果。

对于任意光滑正 $f$，定义
$$
\mathscr D_J(f)=\int_0^\infty
\left[\langle J(z/f)\rangle-\mathcal I[af,bf]\right]\frac{dz}{z}.
\tag{7}
$$
角平均中的 $z/f$ 表示逐点代入同心函数。由 [双锥排序](dihedral.md) 的 (2)，在每个 $z$ 处括号非负。证明是均匀旋转 $f$，两个切口的序相同，排序后均趋于相应分位数的常剖面。更具体地，沿每个方向取 $N$ 个等距样本，角度均匀耦合到连续均匀测度时角误差至多 $2\pi/N$，故分位函数的偏差也至多为 $f$ 在这个角尺度的连续模。用常数切口夹逼，利用 $J$ 已证的连续性即可。这适用于带平台的 $f$。

在分段光滑且正的定义域上，只要所用的极限成立，$\mathscr D_J$ 是非负、常数伸缩不变的次模泛函。对逐点较大与较小的剖面，角平均项之和恰好不变，剩余项是超模量的负数。可先在有限的尺度区间上证明，再取非负极限。在一般剖面上尚未断言它总有限。

当 $f=1/H_\lambda$ 时，双锥交圆上的共形变换可把两个剖面同时化回常数。由 [dihedral.md](dihedral.md) (4) 也可直接计算。两个未来向量平行，其各自的长度与常剖面相同。故
$$
\mathscr D_J(1/H_\lambda)=-2F_{\rm MI}\log(1-p^2),
\qquad
\mathscr D_C(1/H_\lambda)=-\nu\log(1-p^2).
\tag{8}
$$
尤其只需对一个非平凡的此种角变换证明
$$
\mathscr D_J(1/H_\lambda)-\alpha_s\mathscr D_C(1/H_\lambda)
\ge 2(F-F_{\rm MI})\log(1-p^2)
$$
便得到原比较。这个变换没有解除全局匹配的要求。

## 一个更强比较的障碍

即使在 $F=F_{\rm MI}$ 的理论中，也不能简单地要求 (3) 中的测度差处处非负，或要求 (4) 中固定 $\lambda$ 的排序差在所有 $z$ 上按同一常数支配。取标准自由实标量、对称互信息常数匹配 $F_s$。它使 (3) 或 (8) 的总差饱和为零。另一方面，由 [Cardy 1304.7985 §3.2](https://arxiv.org/pdf/1304.7985#page=14) 的远距主项对两个共面圆盘取共形变换，得到 $J(z)=z^2/12+o(z^2)$。这里圆心距为 $L$、半径为 $R_A,R_B$ 时，$z^2=4R_AR_B/[L^2-(R_A+R_B)^2]$。由 (1)，$C(z)=O(z^6)$。因此每个非恒定 $H_\lambda$ 在充分小 $z$ 时都给出
$$
\mathcal E_\lambda[J](z)-\alpha_s\mathcal E_\lambda[C](z)
=\frac{z^2}{12}\operatorname{Var}(H_\lambda)+o(z^2)>0.
$$
于是差必须另有负的尺度区间。同理若 (3) 的测度差非负，零总矩就迫使 $J-\alpha_s C$ 是一次函数，与上述小 $z$ 行为冲突。这只排除逐尺度比较。要获得标量锐常数，需要有允许跨尺度补偿的论证。
