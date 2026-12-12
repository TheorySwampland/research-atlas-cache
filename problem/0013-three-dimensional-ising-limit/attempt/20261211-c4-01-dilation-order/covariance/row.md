# 任意虚窗下的一行协方差与精确平方差

Lacia，`ising-c4-01`。有限图候选，使用[本端两源路径 (1)–(3)](../phase/path.md)。不要求在首根前，不用鬼点角条件。这里实场 $h$ 必须非负，虚部 $w$ 可以任意混号。

## 逐行结论

有限零场铁磁图，实 $h\ge0$，实 $w$。假定 $M(i w)M(z)\ne0$，其中 $z=h+i w$，$M(z)=E_0 e^{z\cdot\sigma}$。写 $m_i=\partial_i\log M$，$\Gamma_{ij}=\partial_j m_i$，$C_{ij}(w)=\Gamma_{ij}(i w)$。固定 $i$，记
$$
 x=\Re m_i(z),\qquad A=\sum_j h_j C_{ij}(w),\qquad D=A-x .
$$
则
$$
 \boxed{\begin{aligned}
      &\sum_j h_j |\Gamma_{ij}(z)|\le x\le A,\\
      &|m_i(z)-m_i(i w)|^2\le x A,\\
      &\sum_j h_j |\Gamma_{ij}(z)-C_{ij}(w)|
                        \le(\sqrt x+\sqrt A)\sqrt D .
 \end{aligned}}                                                    \tag{1}
$$
这里 $C_{ij}(w)\ge0$ 即使 $w$ 已过首根。若 $|w|\le v$ 且 $v$ 在正窗首根前，则 $C_{ij}(w)\le C_{ij}(v)$，可在第一、二行把 $A$ 放大到 $C_i(v)h$。第一行对任意复探测 $g$ 满足 $|g|\le h$ 给 $|\Gamma_i(z)[g]|\le x$。第三行只在加权和有界时给每个项的控制，不足以推出单独每个 $j$ 都满足最优界。

## 证明

对 $W_{ij}$ 的路和沿路实变量取边缘测度 $\mu_{ij}$，余下两表条件独立同律，记条件单层为 $P_\gamma$，$\gamma$ 包括沿路实变量。对 $M(s)\ne0$ 及 $M(t)\ne0$ 置
$$
 U_j(s)(\gamma)=\frac{E_{P_\gamma} e^{s\cdot A'}}{M(s)},\qquad
 K_j(s,t)=\langle U_j(s),U_j(t)\rangle_{L^2(\mu_{ij})}.
$$
$A'$ 表一层，内积第一槽线性。由[两源路径 (2)](../phase/path.md)，
$$
 m_i(s)+\overline{m_i(t)}
             =\sum_j(s_j+\bar t_j) K_j(s,t).                      \tag{2}
$$
这一步也适用于 $G_{ij}=0$，此时 $\mu_{ij}=0$。固定 $t$，先对 $s_j$ 微分，再取 $t=-\bar s$，得
$$
 \Gamma_{ij}(s)=K_j(s,-\bar s),\qquad
 C_{ij}(w)=\|U_j(i w)\|^2.
$$
全场翻号和取共轭使 $\|U_j(-\bar s)\|=\|U_j(s)\|$。由 Cauchy–Schwarz，$|\Gamma_{ij}(s)|\le\|U_j(s)\|^2$。在 (2) 分别取 $(s,t)=(z,z),(z,i w)$，得
$$
    x=\sum_j h_j\|U_j(z)\|^2,\qquad
    m_i(z)-m_i(i w)=\sum_j h_j K_j(z,i w).
$$
后一式用 $m_i(i w)$ 纯虚。于是
$$
 \boxed{\quad \sum_j h_j\|U_j(z)-U_j(i w)\|^2
             = \sum_j h_j\|U_j(-\bar z)-U_j(i w)\|^2=D .\quad}  \tag{3}
$$
第二个和用同一翻号共轭变换。由 $D\ge0$ 得第一行，第二行由加权 Cauchy–Schwarz。将
$$
 K_j(z,-\bar z)-K_j(i w,i w)=
    \langle U_j(z)-U_j(i w),U_j(-\bar z)\rangle
     +\langle U_j(i w),U_j(-\bar z)-U_j(i w)\rangle
$$
逐项取模再按 $h$ 求和，对两项分别用 (3)，给第三行。

第一行的两侧也可分别由右半平面的 Schwarz–Pick 与 Julia 不等式得到。路径版本保留了各站的平方差。

## 纯虚点上的高阶导数

用 $q_i(w)=-i m_i(i w)$，记
$$
       a_n=\frac{D^{2n+1} q_i(w)[h^{2n+1}]}{(2n+1)!}\qquad(n\ge0).
$$
这里方括号是重复方向，偏导按实角坐标。设 $u_{jn}=[t^n] U_j(i w+t h)$。将 (2) 限于 $s=i w+t h$ 和第二个自变量 $i w+u h$，以 $t,\bar u$ 为独立形式变量。右侧有因子 $t+\bar u$，左侧是同一全纯函数在 $t$ 和 $-\bar u$ 两点的差。取商后读 $t^n\bar u^n$ 系数，
$$
                    \sum_j h_j\|u_{jn}\|^2=a_n\ge0 .              \tag{4}
$$
一般地，$t^k\bar u^l$ 系数为
$$
 \sum_j h_j \langle u_{jk},u_{jl}\rangle =
       (-1)^l i^{-(k+l)}\frac{D^{k+l+1} q_i(w)[h^{k+l+1}]}{(k+l+1)!}.
$$
所以 $a_n^2\le a_{n-1}a_{n+1}$，也可直接用 $k=n-1,l=n+1$ 作一次 Cauchy–Schwarz。取 $\Gamma_{ij}(i w+t h)=K_j(i w+t h,i w-\bar t h)$ 的 $t^n$ 项，
$$
      \frac1{n!}\sum_j h_j |D^n C_{ij}(w)[h^n]|
                           \le \sum_{k=0}^n \sqrt{a_k a_{n-k}}
                           \le(n+1)\sqrt{a_0 a_n}.                \tag{5}
$$
最后一步也可在中间项遇零时用 (4) 的一般式，将 $a_k$ 用对数凸性夹在端点几何内插以下。一次项还给
$$
 \boxed{\quad \sum_{j:C_{ij}>0} h_j
        \frac{(D C_{ij}(w)[h])^2}{C_{ij}(w)}
                \le \frac23 D^3 q_i(w)[h,h,h] .\quad}             \tag{6}
$$
确实每个分子开方后至多 $2\|u_{j0}\|\,\|u_{j1}\|$。若 $C_{ij}=0$，分子也为零。单站 $q=\tan w$ 在 $w\uparrow\pi/2$ 使常数 $2/3$ 渐近最优。

## 切线与远端磁荷

下列形式无需先构造极限中的 $U_j$。把 $i$ 替换为任意一枚非负测试 $f$，$\Gamma_i(z)[g]$ 替换为 $D Q_f(z)[g]$，$Q_f(z)=E[X(f)e^{X(z)}]/M(z)$。亦可取 $Q_f=Q_\infty$ 为 [t13s 远端磁荷](../../20261211-tangent-uniqueness/transport/charge.md) 的指数比。此时 $M(z)=E e^{X(z)}$。定义 $q_f(w)=-i Q_f(i w)$、$A=D q_f(w)[h]$、$x=\Re Q_f(h+i w)$，$D=A-x$。取实光滑紧支窗 $h\ge0,w$，要求 $M(i w)M(h+i w)\ne0$。对任意复光滑紧支窗 $g$，若 $|g|\le h$ 则
$$
 \begin{aligned}
      |D Q_f(h+i w)[g]|&\le x\le A,\quad
         |Q_f(h+i w)-Q_f(i w)|^2\le x A,\\
      |(D Q_f(h+i w)-D Q_f(i w))[g]|&\le(\sqrt x+\sqrt A)\sqrt D .
 \end{aligned}                                                     \tag{7}
$$
此外若 $g=hu$，$u$ 为实光滑函数，则 (6) 的加权 Cauchy–Schwarz 版本给
$$
     |D^2 q_f(w)[h,hu]|^2\le\tfrac23 D^3 q_f(w)[h,h,h]\,
                                               D q_f(w)[h u^2].    \tag{8}
$$
先在格上按 $f$ 的非负权叠加，带平方者再用 Cauchy–Schwarz。格胞积分保持 $|g|\le h$，并有 $(\int hu)^2\le(\int h)(\int hu^2)$。原格自由耗尽后，远端情形先用远站除以正二点，送远；再用沿列的[矩与 Wick 界](../../20261211-critical-magnetic-path/paper/field.tex)及所引远端矩传递。各式只需固定阶的商导数及非零分母。不同格距的选择待证。

## 移动纯虚基点

现在只要求 $M(i u)M(z)\ne0$，$z=h+i w$，$w=u+h r$ 逐点相乘，$h\ge0$，$u,r$ 实。特别地不要求 $M(i w)$ 非零。改记
$$
    A=\sum_j h_j(1+r_j^2) C_{ij}(u),\qquad
    x=\Re m_i(z),\qquad D=A-x .
$$
则
$$
 \boxed{\begin{aligned}
  \sum_j h_j|\Gamma_{ij}(z)|&\le x\le A,\qquad
        |m_i(z)-m_i(i u)|^2\le x A,\\
  \sum_j h_j|\Gamma_{ij}(z)-(1-i r_j)^2 C_{ij}(u)|
                           &\le (\sqrt x+\sqrt A)\sqrt D .
 \end{aligned}}                                                     \tag{9}
$$
由 (2)，
$$
 \begin{aligned}
   \sum_j h_j\|U_j(z)-(1-i r_j)U_j(i u)\|^2&=A-x,\\
   \sum_j h_j\|U_j(-\bar z)-(1+i r_j)U_j(i u)\|^2&=A-x .
 \end{aligned}
$$
证法与 (3) 相同，比较向量的内积为 $(1-i r_j)^2 C_{ij}(u)$。因此 (9) 成立。在 $h_j=0$ 处只需 $w_j=u_j$，该坐标的 $r_j$ 可随意指定。

沿切线取光滑紧支 $u,h$ 及实光滑 $r$。取任意复光滑 $g$ 满足 $|g|\le h$，第三行变成
$$
       |D Q_f(z)[g]-D Q_f(i u)[(1-i r)^2 g]|
                             \le(\sqrt x+\sqrt A)\sqrt{A-x},
       \qquad A=D Q_f(i u)[h(1+r^2)].                              \tag{10}
$$
若用格胞积分，将站上 $r_j$ 定为 $\int_{D_j}h r/\int_{D_j}h$（分母零时取零）。正权平均与胞内取值只差该胞振荡，传递如 (7)。取 $u=0$ 和远端磁荷，恰有
$$
        A=\int h(1+r^2),\qquad
          D Q_\infty(0)[(1-i r)^2 g]=\int(1-i r)^2g .
$$
两量都与切线无关。由 [c4-09 的实磁化下盖 (1)](../../20261211-ising-c4-09/coefficient/minimum.md) 及[远端传递](../../20261211-ising-c4-09/coefficient/charge.md) 还能取
$$
      A-x\le \int h r^2+\int h-Q_\infty(h).
$$
这是可共同使用的上盖。并未得到临界强度时两条切线的实磁荷损失相同。
