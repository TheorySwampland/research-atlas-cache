# 两条平行缝把混合剖面实性传到整个外部

固定题定最近邻三维临界自由态的一枚实际磁切线。使用 07 [剖面实性 (1)–(2)][mix]、11 [零面接触 (1)–(4)][contact]，以及下文逐项引用的原有候选结论。与 06、07、08、11 讨论得到。只从混合剖面的条件出发，不假设同一个光向坐标划出的两个不交开集在无穷远有重叠。

## 结论

用 $p=(t_p,x_p,y_p)$，$u_p=(t_p-x_p)/\sqrt2$，$v_p=(t_p+x_p)/\sqrt2$。令 $E=1+D$ 为普通能量加一，$b$ 为纵向动量。给定实点源的平移族 $W(p)=U(p)W$，满足
$$
       \|E^{-s}(1+b)^{-m}W\|<\infty,\qquad
            0\le s\le 1/2,\quad m<\infty .
$$
内积右线性。令
$$
            L_p(B)=\langle W(p),B\Omega\rangle
                          -\langle B^*\Omega,W(p)\rangle .
$$
假设在下述开集上，对各个次序的任意有限长磁词 $B=\phi(z_1)\cdots\phi(z_n)$ 都有 $L_p(B)=0$，按各槽独立的实时间测试作分布解读。

* 每个 $z_j$ 都与 $p$ 严格类空，且 $u_j\ne u_p$。
* $(u_j-u_p)(u_k-u_p)<0$ 时 $z_j,z_k$ 严格类空。

这正是 [07 剖面 (2)][mix] 的规格。记 $Q_R=\{|t|+|(x,y)|<R\}$，$D_R$ 为零时底盘，$V_R=\overline{\mathcal M(D_R)_{\rm sa}\Omega}^{\,\mathbb R}$。对任意 $r>0$ 和实 $f\in C_c^\infty(Q_r)$ 有
$$
            \boxed{\quad W(f)=\int f(p)W(p)\,dp\ \in V_{16r} .\quad}  \tag{1}
$$
实际只用大于 $8r$ 的任意稍大半径。负图上盖与总平移的快降使 $W(f)$ 是普通向量。

## 把两端留在已知开集

固定 $p\in Q_r$。令 $R=8r,\ T=3r$。在零时面半径 $R$ 的闭盘外删去两条平行直线
$$
                             x=-T,\qquad x=T .                       \tag{2}
$$
取任意有限个底闭包紧含于余区的圆盘，各自的标准开菱形中取若干磁点 $z_j=(t_j,x_j,y_j)$。圆盘可重叠，同一个圆盘内的点可互相类时甚至重合。考虑所有点共同作普通时间平移
$$
       z_j(\lambda)=z_j+\lambda e_0,\qquad
          t_p-x_p-T\le \lambda\le t_p-x_p+T.                        \tag{3}
$$
区间内部含零。全过程有 $|(x_j,y_j)|-|t_j|>R$，
$|\lambda|<4r$，故每点与源点 $p$ 严格类空。

两端分别满足
$$
                \sqrt2(u_{z_j(\lambda)}-u_p)=t_j-x_j\pm T.
$$
每个菱形的符号由其底在相应切线的哪一侧决定，因为整个底和该线严格分离。异号的两个菱形处在以该线为棱的相反开楔中，共同时移保持它们之间的严格类空间隔。所以每个端点都在已知的开零集中。特别地，两条切线对全部 $p$ **固定不动**，相应移动的是共同平移区间的两端。

## 曲线的变形

给每个磁点选择它所属底盘内的一枚零时点，全部所选空间点两两不同。可在同一个底盘内选择任意有限个不同点。按各自菱形中的线段将 $z_j$ 移到该点，以 $\theta\in[0,1]$ 作共同参数。每个 $\theta$ 都按 (3) 作共同时间平移。因为菱形凸，前节的端点开零区对整条变形仍成立。最后 $\theta=1$ 时所有磁点同一时刻且两两类空。用 [11 接触 (2)][contact]，包括任意个 $u_j=u_p$ 同时成立时，整条终曲线都在开零集中。这里调用接触排除时不需要在任何类时词上估计薄层。

写 $\Sigma$ 为 $L_p(\phi(z_1)\cdots\phi(z_n))$ 在全部 $3n$ 个独立变量中的分布支撑。按 [02 支撑法向 (3)][sector]，若一个开球在外部与 $\Sigma$ 接触，接触点的非零法向 $\zeta=(\zeta_i)$ 经同一个整体符号后，所有前缀和及后缀和都在闭未来锥。该论证适用于本页负图点源。由[磁场能量界 (2)–(4)][energy]，任意词的真空波在各固定能量图中是温和向量分布。第一项的 Fourier 支撑有全部后缀条件，第二项有反号前缀条件。可先截 $W(p)$ 的能量再按温和分布送回。于是两锥给解析波前的上盖，应用该稿同一个双法向结论即可。特别
$$
                   \left(\sum_i\zeta_i\right)\cdot e_0\ne0 .          \tag{4}
$$
总和若为零，每个前缀与其互补后缀都为零，迫使所有分量为零。这里从始至终只用**一个词序**，未要求每个分量都在未来锥。

仿照 06 [两个截锥 (7)][disk] 的最近点论证，若初始曲线碰到 $\Sigma$，则从终曲线回走到初始曲线，至 $\Sigma$ 的最小欧氏距离会取到某个充分小的正数。此数取为小于终曲线和全部端点到 $\Sigma$ 的距离。达到最小距离的曲线参数 $\lambda$ 必在内部。以该曲线点为球心、该距离为半径的开球与 $\Sigma$ 不交。在一个最近支撑点，固定此支撑点对 $\lambda$ 求极小，球的法向必须消去 $(e_0,\ldots,e_0)$。这违反 (4)。故初始曲线也与 $\Sigma$ 不交，在 $\lambda=0$ 得到原词的开邻域零读数。

## 先涂抹点源，再闭合外代数

上节针对每个 $p\in Q_r$ 都在同一批小菱形上给出零读数。先沿各磁槽作紧支涂抹，再按实 $f$ 积分，得到普通向量 $W(f)$ 对这些磁多项式的极端等式。用 [08 磁多项式闭合 (5)][criterion] 的 Gevrey 估计将等式传到对应指数酉及其任意有限乘积。取强星闭包时使用的是 $W(f)$ 的普通范数。由 t16w [短时间带 (1)–(2)][local]，这些开菱形的实时间磁场生成对应底盘的全部 $\mathcal M$，包括重采样。这一步若仅知道磁网包含于增广网，不能直接调用下一步。

按 [02 面割缝 (1)][seam]，对任一底闭包紧含于 $D_R$ 外的圆盘，都可在其内同时删去 (2) 两条线段，用余下小盘的代数生成。因此极端等式对整个
$$
                 \mathcal B_R=\bigvee_{\bar B\subset D_R^{\rm out}}
                                        \mathcal M(B)
$$
成立。此处 $B$ 为零时圆盘。06 [外部生成族 (3) 前][disk] 与[楔对偶 (1)、菱形 (4)–(5)][wedge]给
$\mathcal B_R'=\bigcap_{\overline Q_R\subset W_0}\mathcal W(W_0)
\subset\mathcal M(D_{16r})$。外部代数有循环分离真空。由 Tomita 实子空间对偶，$W(f)$ 在 $\overline{(\mathcal B_R')_{\rm sa}\Omega}^{\,\mathbb R}$，得 (1)。

**应用界限。** 对 [07 余项列 (2)][ratio] 的强簇点，使用 [07 剖面 (1)–(2)][mix] 和本页可取得 (1)。于是 [08 记录 (1)–(3)][record] 或 07 的[原列偶极判别][original]可用。取得强簇点仍需独立的紧性输入。本页没有从逐个固定测试配对推断强收敛。

[mix]: ../../20261211-ising-c4-07-radial-comparison/pole/profile.md
[contact]: ../../20261212-ising-11-scale-rigidity/contact.md
[sector]: ../../20261211-ising-c4-02-entropy/phase/sector.md
[energy]: ../modular/energy.md
[disk]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[criterion]: ../../20261211-ising-c4-08-even-spectrum/criterion.md#从磁多项式到有界算子
[local]: ../../20261211-conformal-locality/escape/clock/local.md
[seam]: ../../20261211-ising-c4-02-entropy/phase/seam.md
[wedge]: ../modular/wedge.md
[ratio]: ../../20261211-ising-c4-07-radial-comparison/pole/ratio.md
[record]: ../../20261211-ising-c4-08-even-spectrum/screen/record.md
[original]: ../../20261211-ising-c4-07-radial-comparison/pole/record.md#直接在原列检出余项
