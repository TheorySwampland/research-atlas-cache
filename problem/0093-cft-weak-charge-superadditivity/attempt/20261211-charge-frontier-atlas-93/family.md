# 一族整荷射线与受保护边界

单取 $F=0$ 已足以形成[反例候选](cone.md)。下面证明其高斯有限项对整个开区间 $|F/Q|<1$ 都严格为正，并把两端接到手征塔。对任意一条固定有理射线，取[核子群的不变理论](ray.md)即可重新得到一个单荷问题。这里的结论仍以所给二导数理论为限。

## 全局变分

沿用 $a=1/\delta,\ t=1-\delta,\ A=a/4,\ B=a^2/4,\ \eta=2t$。固定 $Q=q>0,F=m$，写 $\nu=m/q$。在 $|\nu|\le1$，

$$
E_{\rm cl}(q,m)=\sqrt{\delta(q^2-tm^2)} .
\tag{1}
$$

在 $|\nu|<1$ 时，除整体相位外唯一的取等构型在 $X$ 支上，空间常值，且

$$
u=\nu,\qquad \dot\Phi=\omega(\partial_\psi-t\nu\partial_\varphi),
\qquad \omega=\sqrt{\frac{\delta}{1-t\nu^2}},\qquad
4\pi r_0^2=\frac{q}{A\omega}.
\tag{2}
$$

### 单独的 $X$ 支

允许两支空间重叠，先单算 $X$ 的荷 $F=m_X$。令 $R=\int r^2$，$G$ 只取 $X$ 的梯度平方，$w=R^{-1}\int r^2u$，$v=R^{-1}\int r^2(u-w)^2$，$d=(a-1)v$、$g=4G/R$。由[惯量计算](cone.md)中 $V$ 的定义，可再加强估计。取 $c=\int ru/\int r$。则

$$
Rv\le\tfrac12\int|\nabla(ru-cr)|^2
\le \int\left(2|\nabla r|^2+r^2|\nabla\theta|^2\right)
\le\frac4a G .
$$

中间一步用 $|\nabla(ru)|^2\le|\nabla r|^2+r^2|\nabla\theta|^2$。故 $d\le (a-1)\delta g\le\delta g$。

对 $X$ 的动能 $K$ 消去两个总速度得

$$
2 A R K\ge \frac{(q-wm_X)^2}{1-w^2+d}+\delta m_X^2 .
$$

分母为零时必须 $q=wm_X$，该项取零。由 Cauchy，

$$
q^2\le\left(\frac{1-w^2+d}{1+g}+\frac{w^2}{1+\delta g}\right)
\left(\frac{(1+g)(q-wm_X)^2}{1-w^2+d}+(1+\delta g)m_X^2\right).
$$

首因子至多为 $(1+d)/(1+\delta g)\le1$，因此
$2 A R(1+g)K\ge q^2-tm_X^2$。势能为 $R(1+g)/8$，按算术几何均值不等式得 $E_X\ge\sqrt{\delta(q^2-tm_X^2)}$ 当根号非负。另由 $F$ 惯量 $BR$，总有 $E_X\ge\delta |m_X|$。

### 加回 $S$ 支

$S$ 支单独承担 $m-m_X$ 至少花费 $\eta|m-m_X|/2=t|m-m_X|$。在 $[-q,q]$ 上，函数 $h_q(m)=\sqrt{\delta(q^2-tm^2)}$ 的 Lipschitz 常数是 $t$，导数的绝对值仅在端点达到 $t$。若 $|m_X|\le q$，于是 $E_X+E_S\ge h_q(m)$。若 $|m_X|>q$，把 $m_X$ 截到相应端点，$\delta |m_X|$ 只会下降且与端点的 $h_q$ 连上，$|m-m_X|$ 也下降。故同一界仍成立。

在开区间取等必须 $m_X=m$、$S=0$。又 $a<2$，所以 $g>0$ 会使上面的首因子严格小于一。取等迫使 $G=0$，余下等号条件给 $w=\nu$ 及 (2)。直接代入即可核对两荷与能量。该证明包含不均匀和两支分离构型。

## 任意内部比例的一圈计算

令 $V=\omega(\partial_\psi-t\nu\partial_\varphi)$。有

$$
|V|^2=\omega^2 r^2\{A(1-t\nu^2)+(B-A)(u-\nu)^2\}.
$$

在 (2) 处取正交标架。纵向仍有一个通用块。非通用块包含极角及与速度垂直的纤维组合。唯一负的旋转势曲率是

$$
M_{xx}=-\omega^2(a-1)(1-\nu^2)=-t_\nu,\qquad
t_\nu=\frac{t(1-\nu^2)}{1-t\nu^2},\qquad 1-t_\nu=\omega^2 .
$$

反对称耦合由 $\frac12dV^\flat$ 给出。径向部分与速度切向组成模为 $1/2$ 的块。其余部分为

$$
\frac{\omega r_0^2 B}{2}\,du\wedge(d\varphi+t\nu\,d\psi) .
$$

它消去 $V$，在横向单位标架中的模平方为
$\omega^2[a(1-\nu^2)+\nu^2]/4=1/4$。故[高斯证明](fluctuation.md)原样适用，只需 $t\mapsto t_\nu$。切向旋量也仍只有 $1/2$ 移位。两荷固定的空间零模作为检查有角本征值 $[j(j+1)-tm^2]/A$，$j\ge\max(q,|m|)$，所以最低径向振子能为

$$
\frac{1+\sqrt{1+4\delta[q(q+1)-tm^2]}}2
=\sqrt{\delta(q^2-tm^2)}+\frac{1+\omega}{2}+O(q^{-1}) .
$$

固定 $\nu$ 在开区间内有 $0<t_\nu\le t<1/2$，从而

$$
C(t_\nu)>\frac{7 t(1-\nu^2)}{60(1-t\nu^2)}>0 .
$$

在两端轨道退化，不将开区间的固定比例极限直接当作端点证明。此时有手征或反手征塔，$C(0)=0$ 只是连续性检查。

## 荷格和可证伪性

取互素整数 $(b,p)$，$b>0, |p|<b$，在亲本取 $bF-pQ$ 的核条件，即保留 $bF-pQ=0$ 的全部场。这些是由该生成元的圆周所固定的场。选整数 $c,d$ 使 $cb+dp=1$，则新理论的忠实荷 $cQ+dF$ 在原联合荷 $(bn,pn)$ 上为 $n$。若该射线的**完整**最低谱满足

$$
f(bn,pn)=n\sqrt{\delta(b^2-tp^2)}+C(t_{p/b})+o(1),
$$

便排除新理论的所有单位。反例只需一条射线成立，不要求同时控制整个区间的余项。

## 短谱在边界的检查

令 $F=n\ge0$，$Q=n+u$，$u>0$ 为整数。沿用[短谱复形](short.md)，此节最后一段的 $u$ 只表示两个整数荷的差。式 (3) 的商中有 $p_x\ge n+u$ 个 $x$，$2b_s+l\ge u$，其中 $b_s,l$ 分别为 $s,\xi_z$ 的个数。同样的双次数引理和取等单项式给出精确同调次数

$$
e_{\rm harm}(n+u,n)
=\delta n+u+\min_{0\le b_s\le u/2}
\left[(n+u)b_s+\frac12(u-2b_s)^2\right].
$$

最低项的 R 荷为 $\delta n+u$，自旋投影为该最小括号。当 $u=1$，有 $D=\delta n+3/2$ 的自旋 $1/2$ 谐代表，对应的右缩短底态有 $D=\delta n+1$。在接受带分次同调识别时，这是一条受保护的上界，不是对所有长态的下界。对于 $n>0$，反向缩短也要核对带相反 $F$ 的同调，故不从此式单独断言所有短态的最小值。

一个代数一致性检验是将前面的两个显式函数在 $u/n$ 小时展开。固定 $u$ 有

$$
\sqrt{\delta[(n+u)^2-tn^2]}+
 C(t_{n/(n+u)})=
\delta n+u-\frac{t}{2\delta n}u(u-1)+O_u(n^{-2}),
$$

因为 $C'(0)=1/4$。当 $u=1$ 时一次修正消失，与上述保护塔相容。这一步只展开写明的两个函数，没有把固定射线的未知余项交换到移动射线上。
