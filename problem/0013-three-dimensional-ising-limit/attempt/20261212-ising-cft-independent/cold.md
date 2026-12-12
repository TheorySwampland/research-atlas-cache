# 均匀降温的自发磁化与同一热长度

最近邻、零场。记 $g_R=\sqrt{q_R}$，$\mathcal T_R=R^3p_R$，$M^+(\beta)$ 为齐次正相自发磁化。本页用[临界单胞热比较](cell.md)及其候选输入。上界另用 t16v [温度窗 (1)](../20261211-tangent-uniqueness/scale/thermal-window.md)。**结论**是，对任意 $0<t_-<t_+<\infty$，
$$
       \boxed{\quad
       M^+(\beta_c+t/\mathcal T_R)\asymp g_R
           \qquad(t_-\le t\le t_+).
            \quad}
 \tag{1}
$$
与[均匀升温](mass.md)合用，$u\downarrow0$ 时有
$$
    M^+(\beta_c+u)^2\,\xi(\beta_c-u)^3
                          \asymp \chi(\beta_c-u).
 \tag{2}
$$
两边在不同温度，右边用无序侧未截断二点，等价常数与 $u$ 无关。未假定任何幂律或热场二次可积性。也未在此声称有序侧的截断相关长度等于无序侧。

## 在相隔的中心增强

先取 $R$ 大二幂。按[质量稿的周期中心](mass.md#周期排列的临界内盒)，只在每个中心的半径 $R/20$ 盒内将键加上 $\theta/\mathcal T_R$，$0\le\theta\le\tau\le\tau_0$。$G_\theta$ 取该周期模型的零场自由态，$h_\theta(n)=G_\theta(0,nRe_1)/q_R$。有
$$
       c n^{-2\beta}\le h_\theta(n)\le C\qquad(n\ge1).
 \tag{3}
$$
下界由 GKS 和[磁幂](input.md)，$\beta<3/4$ 是磁滑动上指数。上界对两个粗格角点各取半径 $R/4$ 的临界盒，给定外部条件独立，两均值至多 $C g_R$。此处没有对有序相在远处分解作假设。

[单胞 (4)–(5)](cell.md) 的小复圆盘也允许 $\theta$ 取负。把中心从减键改为增键，对该中心的偏导变号，使 $\partial_\theta G$ 仍然从下控制同一行列式的绝对值。重复[质量稿 (5)–(6)](mass.md)在各条平行粗格线上的望远镜，这次保留实际的比
$$
                    r_\theta(n)=h_\theta(n/4)/h_\theta(n/2)\ge1 .
$$
在每个二幂 $n\ge32$ 上，
$$
 \log\frac{h_\tau(n)}{h_0(n)}
       \ge c n^2\int_0^\tau
                  h_\theta(n)\big(r_\theta(n)-r_\theta(n)^{-1}\big)
                                        \,d\theta .
 \tag{4}
$$
先有限自由盒逐中心对 $\log G$ 求导，保留有限个中心，再经 Fatou 与自由耗尽。无须在有序区对极限自发磁化求导。粗格反射比较在自由耗尽仍成立。

## 求和后留下长程序

因 $r-1/r\ge2\log r$ 对 $r\ge1$，由 (3)–(4)，
$$
        \int_0^\tau\log r_\theta(n)\,d\theta
                        \le C (1+\log n)n^{-(2-2\beta)} .
$$
在二幂上求和，左侧望远镜。由 (3) 在 $n=8$ 的下界与 $\theta$ 的单调性，得到每个大二幂 $N$
$$
          \tau\log\frac{c_0}{h_\tau(N)}
             \le\int_0^\tau
                        \log\frac{h_\theta(8)}{h_\theta(N)}\,d\theta
             \le C .
$$
于是 $\inf_{N\ge1} h_\tau(N)\ge c e^{-C/\tau}$。齐次模型 $\beta_c+\tau/\mathcal T_R$ 逐边更强，二点不减。任意两个彼此分离到无穷的点周围各取趋向无穷的不接触内盒，给出外部自旋，两个条件均值绝对值均由相应全正边界磁化上盖。它们的乘积上极限至多 $(M^+)^2$。故得 (1) 的下界。

上界用 $M^+\le a_R^+$ 和所引真实温度窗。一般固定强度区间和实 $R$ 如[质量稿末节](mass.md#其余方向与任意固定强度)，换到固定小比例二幂尺度，新的 $\tau$ 仍在某正紧段且足够小。最后取首个 $\mathcal T_R\ge1/u$ 的二幂即得 (2)。

## 临界指数的条件换算

若另知 $p_R=R^{-e+o(1)}$、$q_R=R^{-2\Delta+o(1)}$，则无序侧相关长度和磁化率、有序侧自发磁化的幂指数分别为
$$
       \nu=\frac1{3-e},\qquad
       \gamma_{\rm sus}=\frac{3-2\Delta}{3-e},\qquad
       \beta_{\rm mag}=\frac{\Delta}{3-e}.
$$
(2) 在没有这些幂指数时已经给出双侧常数形式的超标度关系。
