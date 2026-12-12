# 任意固定奇阶的强度前缀下盖

采用[一次前缀 (1)–(7)](lower.md)、[能量分配 (1)–(6)](loss.md)、[任意阶平面速度 (1)–(5)](../wedge/hierarchy.md)及其候选输入。固定任意实际磁切线 $X$ 及正单位，$Q=Q_X$。$f\ge0$ 为真实平面迹上的光滑紧支密度，$f_s(x)=e^{-2s}f(e^{-s}x)$。沿阶数稿记
$$
       T_n(f)=\sum_{j=0}^{n-1}\frac{(-1)^j}{j!}
              \left.\left(\frac d{dv}\right)^j\right|_{v=1}
                           \frac{Q(\sqrt v f)}{\sqrt v},\qquad
       B_n(f)=\partial_s|_0 T_n(f_s).
$$
$T_1=Q$。令 $H_{2n+1}(f)=T_n(f)-DT_n(f)[f]$。

## 结论

每个固定整数 $n\ge1$ 有
$$
 \boxed{\quad
       \int_0^T B_n(t f)\,\frac{dt}{t^2}
          \asymp_n |f|-\frac{T_n(T f)}{T}
               =\int_0^T H_{2n+1}(t f)\,\frac{dt}{t^2},
                     \qquad 0<T\le\infty.
       \quad}                                                       \tag{1}
$$
无穷上限时 $T_n(T f)/T\to0$。常数不依赖 $f,T,X$ 及场单位。不要求对 $n$ 一致。特别，令 $a_n(f)=(-1)^n[t^{2n+1}]Q(tf)$，则
$$
       \boxed{\qquad
       -\partial_s|_0 a_n(f_s)\asymp_n a_n(f)
                      \asymp_n \int f V_f^n .
                 \qquad}                                            \tag{2}
$$
末式的能量比较及导数上盖见[三点树 (1)](../wedge/tree.md)，这里新增固定阶正下盖。由 (1) 的 $T\downarrow0$ 展开即得，因为 $T_n(tf)=t|f|-t^{2n+1}a_n(f)+O_f(t^{2n+3})$，对 $s$ 局部亦可求导。系数 $2n$ 进入所写的常数。

只证 (1) 下盖。上盖沿用[阶数稿 (1)](../wedge/hierarchy.md)。$n=1$ 已有[一次前缀](lower.md)，下取 $n\ge2$。由强度换元只须证 $T=1$，写
$$
            I_n(f)=\int_0^1 B_n(t f)\,dt/t^2 .
$$
以下 $K(D)$ 为直径 $D$ 的原二点值，$E_3,V_g,U_t$ 见[能量分配](loss.md)。所有面测度按自身密度记。

## 限制三枚标记的低频费用

取可数份 $g_j=f\mathbf1_{A_j}$，每个位置属于至多 $N$ 个 $A_j$。为每份选 $0<t_j,\alpha_j\le1$，要求在 $A_j$ 上 $U_{t_j}(x)\le\delta$，$\delta>0$ 为[一次前缀 (7)](lower.md)中充分小的通用常数。则
$$
   \boxed{\quad
       \sum_j \alpha_j^{n-1}t_j^2 E_3(g_j)
           \le C_n N I_n(f)+C\sum_j \alpha_j^n |g_j|.
        \quad}                                                      \tag{3}
$$
右边第二常数可与 $n$ 无关。

按 10 端[三标权 (1)–(4)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md)及[阶数稿的完全单调性](../wedge/hierarchy.md)，有一份有限正测度，变量为三标位置 $(x,y,u)$ 及 $\lambda\ge0$，其关于 $\lambda$ 的 Laplace 变换在 $v>0$ 时为
$$
     \frac12 f(x)f(y)f(u)P_{xyu}(\sqrt v f)\,d^2x\,d^2y\,d^2u .
$$
这里先只需有限个 $j$。测度可在有限图将三标删图权中的非负完全单调因子逐项作 Laplace 表示，再取共同弱极限。也可按该稿的极限顺序对任一非负位置测试使用完全单调性及其有限差分，先取正有理参数，再由 Laplace 唯一性组合。总质量由零场三标上盖控制，位置边际至多为 $C K(D)f(x)f(y)f(u)$，对角无剩余，$\lambda=\infty$ 的质量可直接舍去。限制到给定 Borel 子集可先用此共同位置边际上盖逼近。以下对每份 $g_j$ 只须在参数 $t_j^2,t_j^2/\alpha_j$ 保留三标比较，可以在同一次抽取中列入。

写 $\beta$ 为 $\lambda$ 边际，$\beta_j$ 为三标都在 $A_j$ 内时该边际的限制。由[一阶速度公式 (3)](lower.md)，
$$
       B_1(tf)=t^3\int e^{-t^2\lambda}\,d\beta(\lambda),\qquad
       I_n(f)=\frac12\int L_n(\lambda)\,d\beta(\lambda),
       \quad L_n(\lambda)=\frac1{(n-1)!}\int_0^1
                       e^{-v\lambda}(v\lambda)^{n-1}\,dv .
$$
利用 $\mathcal P_n(vR)=(-1)^{n-1}R^{(n-1)}(1)/(n-1)!$ 及 $v=t^2$ 的换元。对 $\lambda\ge\alpha_j/t_j^2$ 有
$$
             L_n(\lambda)\ge c_n\alpha_j^{\,n-1}t_j^2
                                           e^{-t_j^2\lambda}.
$$
$\lambda\le1$ 时用 $L_n\ge e^{-1}\lambda^{n-1}/n!$，较大时用 $L_n\gtrsim_n1/\lambda$。

在 $t_j^2$ 的 Laplace 值上，由三点均弱、[短边下盖 (4)、(6)](lower.md)，
$$
             \int e^{-t_j^2\lambda}\,d\beta_j
                                      \ge c E_3(g_j).
$$
另一方面
$$
 \begin{aligned}
      \beta_j([0,\alpha_j/t_j^2])
           &\le e\int e^{-(t_j^2/\alpha_j)\lambda}\,d\beta_j\\
           &\le e\, B_1(R_j g_j)/R_j^3
                \le C |g_j| /R_j^2,\qquad R_j=t_j/\sqrt{\alpha_j}.
 \end{aligned}                                                       \tag{4}
$$
第二行先按三标权在非负场下非增，把 $R_j f$ 降到 $R_j g_j$，三个标签原已在 $A_j$ 内。再用 $B_1(h)\le C H(h)\le C|h|$。对有界密度截断，$B_1$ 可以用[伸缩核 (5)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)积分定义，其树上盖不要求边界光滑。两估计相减后按低频之外的 $L_n$ 下盖求和，用 $\sum_j\beta_j\le N\beta$，得到 (3)。先对任意有限子族移项，再扩大子族。

## 弱部按势分档

取 $W=\{U_1<\delta\}$，$g=f\mathbf1_W$，$V=V_g$。在 $g$ 几乎处处 $V\le C U_1\le C\delta$。理由是对任意 $a\le g$，$Q(a)\ge DQ(f)[a]\ge |a|/2$，按直径分二幂求和。如把 $\delta$ 取小可令 $V\le1$ 于所需处。任一子份 $h$ 的 $V_h$ 若在 $h$ 几乎处处有上盖，则在整个平面有其常数倍上盖。取支撑内好点逼近距待测点最近的位置，待测点到任意两个支撑点的直径至多损失固定倍，Fatou 及滑动幂给出比较。

写 $M_n=\int g V^n$。下证
$$
                            M_n\le C_n I_n(f).                      \tag{5}
$$
令 $A_j=\{2^j\le V<2^{j+1}\}\cap W$，仅需 $j\le0$。令 $G_j$ 为 $g$ 限到 $\bigcup_{|i-j|\le m}A_i$，其中 $m$ 是后选的大整数。先有
$$
                  M_n\le C_n\sum_j 2^{(n-1)j} E_3(G_j).
                                                                    \tag{6}
$$
为证，对 $A_j$ 上的 $x$，将 $V_g(x)$ 按低档、中间档和高档的三份源拆开，上盖为三份各自势的常数倍和。此步由
$V_h(x)\asymp\sum_l K(2^l)h(B(x,2^l))^2$
及平方和不等式。低档由全平面上盖至多 $C 2^{j-m}$，可吸收。高档记 $h_j=g\mathbf1_{\{V\ge 2^{j+m+1}\}}$。于是
$$
       2^j\,g(A_j)\le C E_3(G_j)
                            +C E_3(g\mathbf1_{A_j},h_j,h_j).
$$
乘 $2^{(n-1)j}$ 求和，混合项按[能量 Hölder (3)](loss.md)至多为
$$
   C\left(\sum_j 2^{(n-1)j}E_3(g\mathbf1_{A_j})\right)^{1/3}
      \left(\sum_j 2^{(n-1)j}E_3(h_j)\right)^{2/3}
       \le C_n 2^{-2m(n-1)/3} M_n .
$$
末步用 $V_{h_j}\le V$ 并对每个点先对 $j$ 求和。因 $n>1$ 可选 $m$ 吸收，得 (6)。

在 (3) 取子源 $G_j$，$t_j=1$，$\alpha_j=\eta 2^j$，$0<\eta<1$。重数至多 $2m+1$。除去 $\eta^{n-1}$ 后，第二项至多 $C_{n,m}\eta M_n$，因为 $\sum 2^{nj}|G_j|\le C_{n,m}M_n$。取 $\eta$ 小吸收到 (6)，得 (5)。

## 第一次跨越弱势的点

记 $S=\{U_1\ge\delta\}$，$m_S=\int_S f$。若有更弱阈值 $0<\delta'<\delta$，则
$$
        \int_{\{U_1\ge\delta'\}} f
                           \le C_{n,\delta'}(m_S+M_n).            \tag{7}
$$
确实设 $\sigma=f\mathbf1_S$。在 $W$ 中排除任意一套所用二幂网格中有含 $x$ 的盒 $P$ 使 $\sigma(P)>g(P)$ 的点。每套中先限制在有限层，取这些盒中极大的，互不交，故排除的 $g$ 质量至多 $m_S$。再扩大层数并合并九套网格，总代价至多 $9m_S$。其余点有 $V_\sigma\le C V_g$，按同一方盒和比较。因 $U_1\le C V_f\le C'(V_g+V_\sigma)$，留在中间档的 $g$ 质量至多 $C_{n,\delta'} M_n$。证得 (7)。

将 $S$ 按 $U_t$ 的首次越过分档，取 $t_j=2^{-j}$，$j\ge0$。对每个 $x\in S$ 选唯一的 $j$ 使 $U_{t_j}\ge\delta>U_{t_j/2}$，令 $A_j'$ 为这份集合，$g_j=f\mathbf1_{A_j'}$。在 $u_j=t_j/2$ 时，$\delta/4\le U_{u_j}<\delta$。由[能量分配 (5)](loss.md)，$V_{\nu_{u_j}}\ge c\delta$ 于该组点。令 $\sigma'=f\mathbf1_{\{U_1\ge\delta'\}}$。$\nu_{u_j}$ 限到此集外的部分逐点至多为 $f\mathbf1_{\{U_1<\delta'\}}$，后者的势在全平面上至多 $C\delta'$。故可固定 $\delta'$ 足够小，使
$$
              V_{\nu_{u_j}^{\,\sigma'}}(x)\ge c'\delta
                            \qquad(x\in A_j').
$$
这里 $\nu_t^{\,\sigma'}$ 表以 $\sigma'$ 代替 $f$ 计算的分配，按 GHS 逐点上盖原分配限到该集的部分。

由[分配稿 (1)](loss.md)及 $t\mapsto\nu_t^{\,\sigma'}$ 随 $t$ 逐点非减，
$$
             \sum_j u_j^{-1} E_3(\nu_{u_j}^{\,\sigma'})
                          \le C|\sigma'|
                          \le C_{n,\delta'}(m_S+M_n).
$$
确实在每个 $[u_j,2u_j]$ 内按左端作下盖，区间内部互不相交。因此由混合能量 Hölder，
$$
 \begin{aligned}
      m_S&\le C_\delta\sum_j E_3(g_j,\nu_{u_j}^{\,\sigma'},
                                               \nu_{u_j}^{\,\sigma'})\\
         &\le C_{n,\delta,\delta'}
                   \left(\sum_j u_j^2 E_3(g_j)\right)^{1/3}
                              (m_S+M_n)^{2/3}.
 \end{aligned}
$$
对互不交的 $g_j$ 用 (3)，剂量取 $u_j$，参数均取固定 $0<\alpha<1$。得到
$$
                   \sum_j u_j^2 E_3(g_j)
                            \le C_n\alpha^{1-n} I_n(f)+C\alpha m_S .
$$
若 $m_S\le M_n$，已由 (5) 得到所需上盖。否则用 $m_S+M_n\le2m_S$，选 $\alpha$ 足够小吸收末项，得 $m_S\le C_n I_n(f)$。

最后 $DT_n$ 在正方向非负，由[阶数稿 (3)–(4)](../wedge/hierarchy.md)，故
$$
       |f|-T_n(f)\le m_S+|g|-T_n(g)\le m_S+C_n M_n\le C'_n I_n(f).
$$
得 (1)。本推导使用靠近零强度处的部分谱质量，并不把全部强度处的瞬时速度写成一个固定常数。
