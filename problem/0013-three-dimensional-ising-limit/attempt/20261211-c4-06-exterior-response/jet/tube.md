# 总长度近对数的真光线定位

Lacia，ising-06。取[两条半线 (1)–(7)](ray.md)的实际切线、坐标、$d=s^2/q^2>0$、$w_q(d)=A_q^l V_q(d)$、$\Phi=J1$ 和候选前提。结合 t16x [有限阶台阶及单侧滤波](../../20261211-ising-kac-fold/mirror/window.md)与[线段合成 (1)–(8)](segment.md)。仅有支撑估计，尚未推出紧性。下文的 $\log$ 是自然对数。

## 未滤波的纪录

给定任意切线列和 $q\to\infty$，取实数 $a_q$、正数 $r_q$，假定
$$
 u_q=\frac{w_q(d)-a_q\Phi}{r_q},\qquad
 r_q\ge q^{-\nu},\qquad
                  \|\mathbf1_{M\le L}u_q\|\le C(1+L)^k
                                      \quad(L\ge1).                 \tag{1}
$$
其中 $\nu>0$ 小于[线段 (2)](segment.md)中补常数的幂及 $1/4$，固定 $k$。该条件正是 07 [纪录 (5)–(6)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)的质量部分，不假定强紧。固定实光滑 $h$ 支在 $Q_r$，置 $z_q=ib\widehat h\,u_q$。对每个 $1\le\omega(q)\le\log q$，有真局域波 $z_q^\flat$ 满足，对任意固定 $p\ge0$，
$$
 \boxed{\begin{aligned}
  z_q^\flat&\in V_X\!\left(Q_{r+Cq^{-3/10}}+
                                    [-C\omega(q)\log q,C\omega(q)\log q]n\right),\\
      \|(1+D)^p(z_q^\flat-z_q)\|
                  &\le C_{h,p}\big(q^{-\nu_0}+\omega(q)^{-1}\big).
 \end{aligned}}                                                     \tag{2}
$$
$\nu_0>0$ 充分小。$C$ 与 $\omega$ 无关，允许固定 $d$ 或使之在 $(0,1)$ 或 $(1,\infty)$ 内紧段上变化。$d=1$ 直接用[基极点](pole.md)。所以两方向均允许时，长度只须 $\log q$ 乘任意慢发散因子。若只要求给定固定精度，取 $C_\epsilon\log q$ 即可。相比前引单侧版，本式失去只有一端伸长的性质。

## 两侧实核

取 $e=1/\omega(q)$，$N=\lceil K\log q\rceil$。固定充分大的 $K$。用实偶乘子
$$
   F(b)=1-\frac{\mathbf1_{[-2e,2e]}*K_N}{\int K_N}(b),\qquad
                     K_N(b)=\operatorname{sinc}(4b/e)^{8N}.
$$
与[线段稿 (5)](segment.md#撤去高能量)相同，$0\le F\le1$，反变换是实有限测度，支在 $[-32N/e,32N/e]$。且
$$
       \sup_{|b|\le e}|F(b)|+\sup_{|b|\ge3e}|1-F(b)|
                          \le C e^{-c_1 N} .                       \tag{3}
$$
此式的指数底数表自然常数。确实 $\int K_N\asymp e/\sqrt N$，$|b|\ge e$ 的尾积分用 $(e/(4|b|))^{8N}$ 即够。核的总变差不参与误差估计。

在[半线稿 (3)–(4)](ray.md)取 $j=1$、$T=C_1 N/e$，正或负积分均可，$T\le q^{1/20}$ 对充分大 $q$ 成立。取 t16x 的 $\chi_N$，由固定台阶与 $N$ 枚半宽 $1/(8N)$ 的光滑概率窗卷积得到。于是
$$
     \|\chi_N'\|_1\le C,\qquad
     \|\chi_N^{(j)}\|_1\le C(C j_*)^j
                    \quad(0\le j\le j_*=N).
$$
乘 $F$ 后，(3) 所述半线积分中 $b\int$ 的端部误差在全轴上至多 $C e^{-c_2 N}$。事实上 $b<e$ 时只用一次分部及本页 (3)，$b\ge e$ 时用 $N$ 次分部，得 $C (C N)^N (Tb)^{1-N}$，取 $C_1$ 充分大即可。这里还用了 $|c+U_q|$ 离零，$c=1/(d-1)$。取 $K$ 使这份代价抵消磁波的 $O(q^\delta)$ 并留所需余幂。

由此 $F(b)\,ib\,w_q(d)$ 有同型的真支撑近似。截断的差腿只付 $C T q^{\delta-4/5}$，常数腿按[半线稿 (4) 后](ray.md#固定阶导数)只付基极点误差。这些误差都在乘 $F$ 以前取负图，乘后不增。减去 $F(b)ib\,a_q\Phi$ 是相同实核对局域磁导数的平移，仍在同一实空间。除 $r_q$ 并乘 $\widehat h$ 后得到 (2) 中 $q^{-\nu_0}$ 的误差。

最后由 (1) 和外测度 $db\,dk/b$，
$$
  \|(1+D)^p\mathbf1_{0<b<3e} ib\widehat h\,u_q\|
                         \le C_{p,h}e .                            \tag{4}
$$
只须保留 $b\,db$，其余用 $1+D\gtrsim1+M+|k|$ 和 $\widehat h$ 的迅降。$b\ge3e$ 用 (3) 的第二项，证 (2)。此处对 (1) 归一后的列才撤去低频。

## 任意小系数的一侧版本

若需要一端的长度有固定上界，另一端的 $(\log q)^2$ 系数仍可取**任意小**。更准确地，对任意 $a>0$、$\epsilon>0$、固定 $p$ 及任一方向 $\sigma$，有有限 $B=B(h,p,a,\epsilon,d)$，使充分大的 $q$ 上
$$
 \boxed{\quad
    \operatorname{dist}_p\!\left(z_q,\
       V_X(Q_{r+Cq^{-3/10}}+
                  \{v n:-B\le\sigma v\le a(\log q)^2\})\right)
                                                \le\epsilon .
       \quad}                                                       \tag{5}
$$
距离按 $(1+D)^p$ 图读取。关键是 $B$ 只加在 $v$ 方向，$u$ 和 $y$ 的宽度不变。

在 t16x [单侧滤波 (1)](../../20261211-ising-kac-fold/mirror/window.md)取 $\omega=1/\lambda$，$\lambda$ 为固定大正数。虽该稿写 $\omega\ge1$，同一证明只需 $N\to\infty$、$T=C N^2/\lambda\le q^{1/20}$、$T\lambda/N\ge C N$。在该稿台阶、截核及负图估计中，$C,K$ 可在选固定 $\lambda$ 之前取定。取 $\lambda$ 足够大使号为 $\sigma$ 的支撑端点至多 $a(\log q)^2/2$。得到 (5) 所需精度以内的
$$
       F_{\sigma,N}(b) z_q,\qquad
       F_{\sigma,N}(b)=\left(\frac{-i\sigma b}
                                  {\lambda/N-i\sigma b}\right)^N .
$$
减去的磁项同样截核，$|a_q|/r_q$ 由 (1) 在一枚固定大质量带上最多多项式增长。选截核精度时计入此项。在固定的 $b$ 正紧带有
$$
          F_{\sigma,N}(b)\longrightarrow e^{-i\sigma\lambda/b}
$$
一致，模恒不超过一。用 (4) 和高能尾，先选一个共同正紧带使外部图范数任意小。在此带取 $e^{i\sigma\lambda/b}$，乘支在略大正紧带的实平台并按共轭反射续成整轴的光滑紧支函数，模至多一。逆 Fourier 为实 Schwartz 核。按一次范数将它截至 $[-B,B]$，乘子误差可任意小。以此核对同一真局域近似继续作实平移平均，得 (5)。固定 $\lambda$ 时不能先把 $F_{\sigma,N}$ 当成一。

**限制。** (5) 不能把一侧系数送零后仍保持 $B$ 和所需的起始 $q$ 不变。两式均为真空波的局域实空间结论，没有给相应局域算子的共同算子范数。
