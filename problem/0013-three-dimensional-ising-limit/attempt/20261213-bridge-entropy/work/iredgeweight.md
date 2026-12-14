# 用不同周期盒的首根权重证明虚场易感率至少按平方根倒数发散

## 1　结果

接[边缘稿第 1–3 节](irtempedge.md)，沿用该稿的单位、实升温正紧段和纸面候选前提。$G$ 是每物理体积的磁压力差，$E$ 是它的正虚轴边缘。本页**加强**该稿的 (1)–(3) 中关于系数、奇性和周期盒的部分。对无限原格和每个实际升温切线，$0<\delta<1/2$，
$$
 \boxed{\qquad
    -\left.\partial_v^2G(t,iv)\right|_{v=E(1-\delta)}
                  \ \ge\ c\delta^{-1/2}.
       \qquad}                                                      \tag{1}
$$
进一步对整数 $k\ge 2$，$-\partial_v^k G$ 在同一点至少为 $c_k\delta^{3/2-k}$。若有通常的非零幂奇部且二阶导无其它更强发散，则磁化边缘指数至多 $1/2$。不假设幂律，未证明指数存在。

令 $M(u)$ 为每物理体积的正根测度在 $[E,E(1+u)]$ 中的质量，$a_n=(2n+2)(-1)^n[f^{2n+2}]G$。有
$$
 \boxed{\begin{aligned}
    M(u)&\ge c\,u^{3/2}/\log^3(e/u) && (0<u<1/2),\\
    E^{2n}a_n&\ge c\,n^{-3/2}/\log^3(e n) && (n\ge1),\\
    |E_{R,N}-E_R|&\le C\,\log^2(eN)/N^2 && (N\ge N_0).
 \end{aligned}}                                                     \tag{2}
$$
有限环面也有前两式和 (1)，相对于**自身**首根和相应的环面压力。特别注意 (1) 中没有对数损失。不能仅从 (2) 前两式直接读出这个强度。

## 2　只用矩的局部性和首根的最小权重

先固定格距。取 $x=r^{-2}$ 为正根 $r$ 的坐标，记相应加权正测度为 $\nu_N$，即[边缘稿第 3 节](irtempedge.md)中的 $2R^3(NW)^{-3}\sum_j r_j^{-2}\delta_{r_j^{-2}}$，其热力学极限为 $\nu$。设
$$
          A_N=\max\operatorname{supp}\nu_N,\qquad
          A=\max\operatorname{supp}\nu=E_R^{-2}.
$$
所需输入为

* $A_N,A$ 在共同紧正段 $[a_*,a^*]$ 内，$\nu_N,\nu$ 总质量一致有界，且 $A_N\to A$。
* $\nu_N(\{A_N\})\ge c N^{-3}$。这一步来自首根重数至少一和 $W/R\asymp1$。
* 对所有 $k\ge0$ 有 $|\int x^k(d\nu_N-d\nu)|\le C^{k+1}e^{-cN}$，即[边缘稿 (4)](irtempedge.md)。因而若次数至多 $2m$、系数绝对和至多 $C_1^{m+1}$，取 $m\le\alpha N$，其中 $\alpha$ 仅依赖共同常数和 $C_1$ 且足够小，则积分的误差为 $O(e^{-c'N})$。

后两条合在一起也可直接得到第一条的收敛。弱收敛给 $\liminf A_N\ge A$。若有固定的正超额，用 $k=\lfloor\alpha N\rfloor$ 的单项式除以 $A_N^k$，则极限测度上的积分和近似误差都指数小，违反首根权。因此本页无须使用此前的 $15/2$ 次质量下盖。

以下在 $a\in[a_*,a^*]$ 上统一使用一族实多项式。置 $z=2x/a-1$，$b_m=1+m^{-2}$，$T_m$ 为 Chebyshev 多项式，取
$$
      P_{m,a}(x)=
       \left(\frac{T_m(b_m)-T_m(z)}{m^2(b_m-z)}\right)^2 ,
                       \quad m\ge2 .                              \tag{3}
$$
商在重合处取导数。次数至多 $2m$，系数绝对和至多 $C_1^{m+1}$，可由三项递推及单项式差商直接得到。它处处非负，且
$$
 \begin{array}{ll}
     P_{m,a}(x)\asymp (1+m^2(a-x))^{-2} & (0\le x\le a),\\
     P_{m,a}(x)\ge c\exp(c m\sqrt{x-a}) & (a\le x\le a^*).
 \end{array}                                                       \tag{4}
$$
第一行因 $T_m(b_m)-1$ 有正常数下盖且 $T_m(b_m)$ 一致有界。第二行用 $T_m(\cosh s)=\cosh(ms)$。$m^2(z-1)$ 有界时由 $T'_m\ge m^2$ 于 $[1,\infty)$，其余范围用指数吸收分母的多项式。

## 3　先给双向首根误差和边缘质量

取 $m=\lfloor\alpha N\rfloor$。若 $A_N>A$，将 $P_{m,A}$ 由 $\nu_N$ 移至 $\nu$，得
$$
       c N^{-3}\exp(c N\sqrt{A_N-A})\le C .
$$
若 $A_{2N}>A_N$，用 $P_{m,A_N}$ 把 $\nu_{2N}$ 移至 $\nu_N$，右侧仍可用同一上盖。故
$$
    (A_N-A)_++(A_{2N}-A_N)_+
                     \le C N^{-2}\log^2(eN).
$$
向上沿 $2^jN$ 求和并用 $A_{2^jN}\to A$，得 (2) 末式。这里不假设盒长单调。

取 $\epsilon>0$ 充分小，$N=\lceil K\epsilon^{-1/2}\log(e/\epsilon)\rceil$，$K$ 大常数。此时 $A_N\ge A-\epsilon/4$。为了给 $[A-\epsilon,A]$ 质量下盖，用一枚在主区接近一而在远处很小的多项式。令 $B=\max(A_N,A)$，对区间 $[0,B]$ 写 $x=B(1+\cos\theta)/2$，记 $D_j(s)=(1+2\sum_{l=1}^j\cos(ls))/(2j+1)$。

在圆周取偶示性函数 $g$，于 $B(1+\cos\theta)/2\ge A-\epsilon/2$ 为一，其余为零。与非负偶核 $D_j^{2k}$ 卷积，按核积分归一，得 $H_0(x)$。因偶性这是 $x$ 的多项式，$0\le H_0\le1$ 于 $[0,B]$。$A_N$ 至过渡处及 $[0,A-\epsilon]$ 至过渡处的角距离均至少 $c\sqrt\epsilon$，因 $|B-A|\le\epsilon/4$。取 $j=\lceil C_2/\sqrt\epsilon\rceil$，$k=\lceil C_3\log(e/\epsilon)\rceil$。距零角至少 $c\sqrt\epsilon$ 时 $|D_j|\le1/2$，而在 $|s|\le c'/(j\sqrt{k})$ 内 $D_j^{2k}\ge c''$，均由有限和或正弦公式。因此核尾比例至多 $Cj\sqrt k\,4^{-k}$。先选 $C_2,C_3$ 足够大，再取 $K$ 足够大，故次数 $2jk\le 2\alpha N$，$H_0(A_N)\ge1/2$，在 $[0,A-\epsilon]$ 上至多 $o(N^{-3})$。其系数上盖由余弦展开系数有界及 $B$ 的范围得到，必要时先缩小 $\alpha$。转移均值即得
$$
             \nu([A-\epsilon,A])\ge c N^{-3}.
$$
同样地，对任一 $M\ge N$，$\nu_M$ 与 $\nu_N$ 的多项式积分误差仍为指数小，且 $|A_M-A|\le\epsilon/4$。可在卷积中用 $B=\max(A_M,A_N,A)$，所得区间改为 $[A_M-2\epsilon,A_M]$ 即可。若 $M<N$，首原子本身就够。换回 $r$ 坐标并用加权和无权的正因子比较，得 (2) 第一式。取 $u=1/(3n)$ 后用区间内 $x^n/A^n\ge c$，得第二式。

## 4　去掉易感率的对数损失

对 $N$ 大，记无量纲量
$$
             H_N=N^3\int (1+N^2(A-x))^{-2}\,d\nu(x).
$$
要证 $H_N\ge c$。第三节只用总质量控制比较的右端，这里利用**同一份 $H_N$ 一直控制后面所有盒长**。设 $n_j=2^jN$，$A_j'=A_{n_j}$，$y_j=N^2(A-A_j')_+$。以 $m=\lfloor\alpha N\rfloor$ 固定，将 $P_{m,A}$ 从 $\nu$ 转至各 $\nu_{n_j}$。由 (4) 得
$$
 \int (1+N^2(A-x)_+)^{-2}\,d\nu_{n_j}(x)
                 \le C N^{-3}(H_N+\epsilon_N),\qquad
                        \epsilon_N=C N^3 e^{-c'N}.                 \tag{5}
$$
特别对首盒，$H_N+\epsilon_N\ge c(1+y_0)^{-2}$。若 $H_N+\epsilon_N>1$ 已足够，所以下面可设其至多一。

当 $y_j>y_{j+1}$ 时有 $A_j'<A$ 且 $A_{j+1}'>A_j'$。取 $m_j=\lfloor\alpha n_j\rfloor$，将 $P_{m_j,A_j'}$ 从第 $j+1$ 盒转至第 $j$ 盒，得
$$
 c n_{j+1}^{-3}\exp(c\,2^j\sqrt{y_j-y_{j+1}})
  \le \int P_{m_j,A_j'}\,d\nu_{n_j}+C e^{-c'n_j}
  \le C N^{-3}(1+y_j)^2 .
$$
末步用 $x\le A_j'$ 时 $1+N^2(A-x)\le (1+y_j)(1+N^2(A_j'-x))$ 和 (5)。因此
$$
       (y_j-y_{j+1})_+\le
         C4^{-j}\big(1+j+\log(1+y_j)\big)^2 .                     \tag{6}
$$
不需要 $y_j$ 单调。设 $F(y)=\int_0^y (1+\log(1+v))^{-2}dv$，则
$$
       F(y_j)-F(y_{j+1})\le C4^{-j}(1+j)^2.
$$
确实若 $y_{j+1}\ge y_j/2$ 用区间上的导数上盖即可。若小于一半，则 (6) 和 $\sup_j4^{-j}(1+j)^2<\infty$ 先迫使 $y_j$ 有界，此后直接用 (6)。因 $y_j\to0$，得到 $F(y_0)\le C$，而 $F$ 无界，故 $y_0\le C'$。回看首盒不等式即得 $H_N\ge c$。

完全相同的论证适用于任一目标大环面 $M$。若 $M\le N$ 直接取首原子。否则以 $A_M,\nu_M$ 为目标，倍增至第一次将超过 $M$ 时把终点换为 $M$。每次比至多二，在末步前仍为原二幂列，末步 $y=0$。指数小误差仍成立。因而 $H_N$ 的下盖统一。

最后 $N\asymp\delta^{-1/2}$，故
$$
     \int (\delta+A-x)^{-2}d\nu(x)\ge c\delta^{-1/2}.
$$
由[根表示](irtempedge.md)，$-\partial_v^2G(t,iv)=\int (1+xv^2)(1-xv^2)^{-2}\,d\nu$，得 (1)。要得到 $k>2$ 的声明，在 (3) 取一个固定偶幂 $2q\ge k$ 代替平方。将 (5) 和 $H_N$ 中的指数二同时换为 $2q$，右侧 $(1+y_j)^2$ 也换成 $2q$ 次，(6) 只改变常数。由此 $\int (1+N^2(A-x))^{-k}d\nu\ge c_kN^{-3}$，可只保留 $x\ge A/2$（其余至多 $O(N^{-2k})$）。在此区间 $k$ 阶核由正根直接求导，至少为 $c_k(\delta+A-x)^{-k}$。较大的 $\delta$ 用固定低阶正系数。所有估计均传到切线，积分用固定 $\delta$，区间下盖用稍小闭区间和弱收敛。

沿热方向的另一加强和复带宽见[边缘复化](iredgeband.md)。这里的指数来自三维的 $N^{-3}$ 和根支撑端点的多项式分辨率 $N^{-2}$，没有用 Yang–Lee 临界场论。
