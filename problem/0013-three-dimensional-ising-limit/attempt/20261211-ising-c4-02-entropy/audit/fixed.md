# 固定压力的远角渐近

本端 ising-c4-02，Lacia。沿用 [七次角尾](moment.md) 的全部候选前提，特别是伸缩不变概率下的增广网，以及 [质量联合 (7)](../review/joint.md#概率下的剖面混合) 对固定实横窗的去平均版。本页将该页两重极限改为一次极限。全程不要求不同大位置窗间有一致的有界窗收敛速度。

## 结论

记 $g\in C_c^\infty(\mathbb R^\times)$，$m_i=\int y^i g(y)dy$。取整数 $l\ge0$，假设 $m_i=0$ 于 $0\le i<l$。沿用 $T_v(g,0)=-v^2G(g)Z_v$，$L_v=-2J/(v^2+M^2)$，$r_v=v^2/(v^2+M^2)$，$E_v(u)=\|(1+M^2/v^2)^{1/2}u\|^2$。令 $n=3+l$，取 [七次角尾 (6)](moment.md#有些阶数确实取到) 的 $K_n(x)$，在负半轴按反射定义。定义有限正测度 $\beta_n$ 于 $[0,1]$，使
$$
    \|f(X)\psi(W) K_n\|^2
     =\int_{\mathbb R^\times}\! |f(x)|^2 \frac{dx}{|x|^{2n+2}}
                             \int |\psi(w)|^2 d\beta_n(w).
$$
它的存在来自同一伸缩及反射计算，因为 $W$ 为位置原子质量，随换单位及反射不变。总质量为 $c_n$。$W=1$ 迫使位置为零，故 $\beta_n(\{1\})=0$。该测度与 [纯角尾的原子律](../review/joint.md) 不作等同。

对 $f\in C_c(\mathbb R^\times)$ 和 $\psi\in C([0,1])$，
$$
 \boxed{\displaystyle
  \lim_{V\to+\infty} V^{7+2l}
       E_1\left(\psi(r_1) f(L_1/V) G(g)Z_1\right)
    =\frac{|m_l|^2}{4(l!)^2}
       \int |f(x)|^2\frac{dx}{|x|^{8+2l}}
                             \int |\psi|^2 d\beta_{3+l}.}            \tag{1}
$$
特别有
$$
 \boxed{\displaystyle
   \lim_{V\to+\infty} V^{7+2l}
          E_1(\mathbf1_{|L_1|>V}G(g)Z_1)
      =\frac{|m_l|^2 c_{3+l}}{2(l!)^2(7+2l)} .}                     \tag{2}
$$
由 [七次角尾末段](moment.md#有些阶数确实取到)，$D>0$ 时存在无穷多个 $l$ 使 $c_{3+l}>0$。对其中任意一个，取 $g$ 为离零光滑实隆起的 $l$ 阶导数，隆起的积分非零，则该临界 $7/2+l$ 阶的 $L_1$ 绝对幂确实不在质量图中。证明是把 (1) 用在相邻二幂角环，临界加权以后每段均有固定正下界。

## 先移尺度

设 $g$ 实，写 $g(y)=\int\varphi(q)e^{iqy}dq$。对 $R\ge1$ 记
$$
    g_R(y)=R^{l+1}g(R y),\qquad
    \varphi_R(q)=R^l\varphi(q/R),\qquad d_R(q)=q^2\varphi_R(q).
$$
$g_R$ 对每个固定 $R$ 仍紧支离零。$Z_V=\sqrt V U_{1/V}Z_1$ 在正长度上成立，$U_{1/V}$ 是内部换元酉，$U_{1/V}G(g)U_{1/V}^*=G(g(V\cdot))$。故
$$
           T_V(g_V,0)=-V^{7/2+l}U_{1/V}G(g)Z_1 .
$$
同时 $D_V,L_V,r_V$ 在该酉下分别对应 $D_1,L_1/V,r_1$。只需计算 $T_V(g_V,0)$ 的固定角窗极限。

## 两个尺度的替换

固定 $a>0$，记 $P_V=\mathbf1_{|L_V|\ge a}$。核心是
$$
       \lim_{R\to\infty}\limsup_{V\to\infty}
        \|D_V P_V(T_V(g_V,0)-T_V(g_R,0))\|=0.                       \tag{3}
$$
只需看 $V\ge R$。采用 [七次角尾 (2)–(4)](moment.md#换轴后再积分)，当 $V>2/a$ 时低自旋 $\pm2$ 不进入 $P_V$，因而
$$
    P_V T_V(g_R,0)
        =P_V\int d_R(q) \mathscr R(V+q)
                                (N_V-\nu(V)v_q)dq .
$$
这也是 $P_V\int d_R(q)U_V(q)dq$，$U_V(q)=V^2\nu(q)Z_V/q^2$ 是 [二次矩 (3)](square.md#单一频率的导数) 的波。取光滑实截断 $\chi(q/H)$，紧支并在 $|q|\le H$ 取一，$H\ge1$。在低频部分，$d_R,d_V$ 当 $R,V\to\infty$ 一致趋于 $q^{l+2}\varphi^{(l)}(0)/l!$，故差趋零。为说明可在图中取极限，用 [二次矩 (11)](square.md#积分横窗) 的
$$
         \|D_V P_V U_V(q)\|\le C a^{-1}(1+|q|^{-1/2}).
$$
这里也可直接由 $|\nu(q)|\le q^2\kappa/2$ 和 [07 正则性](../../20261211-ising-c4-07-radial-comparison/wave/regular.md) 的缩放上界得到。

在高频部分，对 $R\le V$ 有
$$
    |\partial_q^j d_R(q)|
        \le C_{j,m}|q|^{l+2-j}(1+|q|/R)^{-m} .
$$
在 $|q|\le R$ 用零点条件，其余用迅降。令
$$
     c_V=\frac{(V+q)^2+M^2}{V^2+M^2},\qquad
     \mathcal P_V u=\partial_q(c_V u).
$$
$|\partial_q^j c_V|\le C_j |q|^{-j}(1+|q|/V)^2$。将 (4) 的相位分部积分作 $l+4$ 次。对 $\nu(V)v_q$ 项，(3) 的有理波导数上盖使绝对积分至多
$$
        C_a\int_{|q|\ge H}|q|^{-3/2}dq\le C'_a H^{-1/2}.
$$
其中 $L_V^{-l-4}$ 在所取角窗中有界。对 $N_V$ 项，$P_V$ 与反射换轴对易，先用 $\|D_V P_V N_V\|\le C_a$。这来自 [逐枚角尾](../tail.md#结论) 的紧环上界及二幂求和，亦直接由 [纯角尾无平均](../spin.md#无平均的纯角尾) 的实伸缩版本给出。其余分部积分后的系数是 $O_a(|q|^{-2})$，故有 $C_a H^{-1}$ 上盖。上述估计也适用于 $R=V$，因为 $1+|q|/V\le1+|q|/R$ 可由最初的迅降吸收。截断的导数支在 $|q|\asymp H$，同样满足所需的各阶幂界。先送 $R,V$ 再送 $H$，即得 (3)。

## 固定角窗

由 (3)，对支在 $|x|\ge a$ 的连续紧窗 $f$，有
$$
 \lim_{V\to\infty} \|D_V f(L_V)\psi(r_V) T_V(g_V,0)\|
    =\lim_{R\to\infty}\|f(X)\psi(W)A(g_R)\| .
$$
这里先对固定 $R$ 用 [联合谱 (7)](../review/joint.md#概率下的剖面混合) 的实剖面无平均版，右端极限存在性也可由下一段直接得出。

$R$ 充分大时 $g_R$ 的支撑半径小于 $a/2$。由 [半轴 Laplace 表示](../side.md#位置侧) 及 [七次角尾最后一节](moment.md#有些阶数确实取到) 的 Taylor 计算，在所取位置环上，
$$
      A(g_R)(x)=-\frac{(-\operatorname{sgn} x)^l m_l}{2l!}K_{3+l}(x)
                         +O_{L^2}(R^{-1}) .
$$
确实 $\int y^j g_R(y)dy=R^{l-j}m_j$，余项由该紧环内质量指数及固定次导数的一致图界给出。代回即得 (1) 的实 $g$ 版本。

对复 $g$，若 $m_l=0$，直接用 [七次角尾 (1)](moment.md#结论) 的 $l+1$ 版本即可。否则乘一常相位使 $m_l$ 为实。虚部满足 $l+1$ 的零点条件，所以同样可略，得到复 $g$ 的 (1)。用区间窗内外夹逼，先读 $1<|x|<A$，再用 [七次角尾 (1)](moment.md#结论) 控制 $|x|>A$ 即得 (2)。

**边界。** 这条一次极限的尖锐阶数在紧剖面上成立。它与整轴 $y^2$ 的 $V^{-1}$ 角尾是不同读数，不能直接令横向支撑增长来排除 $B>0$。
