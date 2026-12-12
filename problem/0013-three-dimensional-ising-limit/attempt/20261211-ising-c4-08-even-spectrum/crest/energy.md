# 高能式的复核与改写

本端 ising-c2-08，Lacia。在[换轴主项](phase.md)及[三阶矩](moment.md)的条件下复核 [high](../helicity/high.md)。这里使用整个换轴式，所以还去掉原稿预设的三阶矩。若只采用逐质量范数等式，则下节的截断仍可从剪切补项直接交叉计算，但不能再引用本文的自旋主项证明。仍未在 Ising 验证 $Cd=0,\ Cv_1\in L^2$。以下 $\|d\|=1$。

## 同一质量截断

用[主项稿 (2)–(3)](phase.md)，记
$$
      t(m)=b(m)-1,\quad F=(I-P)N,\quad
      B=\Re\langle Z,N\rangle,\quad J_0=\|\mathsf M N\|^2 .
$$
由 [trace (2)](../ward/trace.md)、[径向稿 (6)](../radial.md) 及[全范数稿 (4)](../norm.md)，
$$
    B=\frac\pi2,\quad \mathbb E X=2/\pi,\quad
      \int_0^\infty n(m)dm=B,\qquad
     \|N\|^2+J_0=2B,\qquad J_0\ge B .
$$
第三式用 $\int n=(\pi^2/4)\mathbb E X$，第四式用 [07 的能量内积 (1)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md)。由三阶矩及 (3) 的非负原函数，$\int_0^R t\to0$。

于是有高能等式
$$
    \boxed{\quad
       \|\mathsf M^2 F\|^2+\|t\|^2
              =4\|Cv_1\|^2-2B-J_0 .
           \quad}                                                  \tag{1}
$$
具体地，在 $0<m<R$，由 $(e,E(m))=0$，
$$
   \begin{aligned}
   &\int_0^R(1+m^2)^2\|F(m)\|^2dm
           +\int_0^R|t+n|^2dm+2\int_0^R(t+n)dm\\
      &\hspace{4em}=\int_0^R\big((1+m^2)^2\|N(m)\|^2-1\big)dm
           =\int_0^R\|E(m)\|^2dm .
   \end{aligned}
$$
故 $F\in\operatorname{Dom}\mathsf M^2,\ t\in L^2$。首两项减去 (1) 左侧在极限时等于 $\|N\|^2+2J_0-2\int n=J_0$，得到 (1)。由 $Cd=0$，这里 $\|Cv_1\|=\|Cz\|$，$z=(1-P)Z_1$。

## 角梯度的下界

在[角梯度稿 (2)](../ward/lift.md)取参数三，先把 $\mathsf M^2$ 的平方范数压缩到循环空间，再用提升。压缩的方向可直接由型域包含和变分公式得到，或对 $x^2/(x+s)$ 乘以 $s$ 后令 $s\to\infty$。由 [gain (2)–(4)](../ward/gain.md)，
$$
  \|\mathsf M^2 F\|^2\ge\int_0^\infty\|\Pi K(m,\cdot)\|^2dm,\quad
  K(m,y)=y(A(m/X)-1)+i\frac{\pi m}{2}\mathbf1_{m<X},
$$
$y=0$ 取零。$\Pi$ 扣除所有条件常数与全局 $y$ 方向，两者正交。$t(m)=\mathbb E[yK(m,y)]$，因为 $\rho$ 偶。因此 (1) 左侧至少为
$$
    \int_0^\infty\mathbb E|K-\mathbb E_\omega K|^2dm
       =\frac{\pi^2}{6}\left(\mathbb E X^3-
             \mathbb E[\mathbf1_{yy'>0}\min(X,X')^3]\right).        \tag{2}
$$
这里 $y,y'$ 是同一 $\omega$ 上的两个独立条件样本，$X'=|y'|$。

核算常数时把 $h_X(m)=(\pi m/2)\mathbf1_{|m|<X}$ 取在全轴。取 Hilbert 变换核 $\pi^{-1}\mathrm{pv}(m-r)^{-1}$，直接积分给 $\mathscr H h_X(m)=X(A(|m|/X)-1)$。故实部是 $\operatorname{sgn}(y)\mathscr H h_X$，虚部为 $h_X$。在正半轴取实内积时，由偶奇性分别给全轴的一半，Plancherel 后 $\Re\int_0^\infty\overline{K(m,y)}K(m,y')dm=(\pi^2/6)\mathbf1_{yy'>0}\min(X,X')^3$。各单点积分及条件平均都合法，因 $\mathbb E X^3<\infty$。

对同号样本，$\min(X,X')^3\le XX'(X+X')/2$。条件正负两边的一次矩同为 $\mathbb E_\omega X/2$，两边二阶矩之和为一，所以 (2) 中第二项至多 $\mathbb E X/2=1/\pi$。第一项由 Cauchy 至少为 $1/\mathbb E X=\pi/2$。合并 (1) 得
$$
             \boxed{\quad \|Cv_1\|^2
                    > \frac{\pi^2+16}{24}B .\quad}                 \tag{3}
$$
严格性可由第一项 Cauchy 的等号得到。若 $\rho(\{0\})=0$，等号迫使 $X$ 恒定，与 $\mathbb E X^2=1,\ \mathbb E X=2/\pi$ 矛盾。这里 $\rho(\{0\})=0$ 由 07 [完整向量式 (1)](../../20261211-ising-c4-07-radial-comparison/global/vector.md) 作用到 $J_t H_0(\epsilon m)$，再在正长度带取稳定值。若不使用这项无原子结论，(3) 的弱不等式仍成立。

## 一个自旋读数

令 $r(m)=m^2 N(m)-e$，其二次范数平方即 (1) 左侧。[换轴稿 (2)](phase.md) 给
$$
         E=R_1(r+N)+(R_1-I)e,\qquad
         \|(R_1-I)e\|^2=2\pi\sum_j |j|a_j .
$$
第二式在每行代 $x=\arctan(1/m)$，$\int_0^\infty(1-\cos(2jx))dm=\int_0^{\pi/2}2\sin^2(jx)/\sin^2 x\,dx=\pi |j|$。末个积分把 $\sin(jx)/\sin x$ 展成有限几何和即可。由截断式，
$$
       \|r+N\|^2=\|E\|^2-2B ,
       \qquad
       \big|\|E\|-\sqrt{\|E\|^2-2B}\big|
          \le\sqrt{2\pi\sum_j |j|a_j}
          \le\|E\|+\sqrt{\|E\|^2-2B}.
$$
故自旋半阶虽有限，$e$ 不能只在自旋零。尚无一般情形下与 (3) 矛盾的反向估计。
