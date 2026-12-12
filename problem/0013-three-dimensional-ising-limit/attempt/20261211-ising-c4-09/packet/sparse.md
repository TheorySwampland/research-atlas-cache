# 稀疏等边立方的任意共同剂量

Lacia，ising-09。用[有号图样首项 (1)][signed]、[远端读数 (2)–(5)][charge]、[固定点组 (4)][point]和[硬盒外律 (1)][hard]。均按候选输入。这里固定的是每枚立方的剂量单位，允许同一非零剂量、零点的混合系数或全正硬钉。与 [01 端单一剂量][source]使用的整窗方差单位不同。结论将用于[有限立方表](cube.md)。

## 立方读数

取 $p=\mathbf1_{[0,1)^3}$，实际切线按 $E X(p)^2=1$ 归一。记 $T_rX=d_X(r)X(r\,\cdot)$，仍按 $p$ 归一，写
$$
        p_z=\tau_z p,\qquad p_{r,x}(y)=r^{-3}p((y-x)/r).
$$
用 $Q_X,\mathcal L_X$ 表[远端磁荷及线性读数][charge]，$\mathcal L_X(X(f))=\int f$。给定整数 $H\ge4$，只用 $H\mathbb Z^3$ 中互异的非零点。对其有限子集 $J$ 令
$$
  b_J(X,s)=D Q_X\left(s\sum_{z\in J}p_z\right)[p],
          \qquad \tau(s)=\min(s,1),\qquad s>0 .
$$
$b_\varnothing=1$。写 $b_J(X,\infty)$ 为 $s\to\infty$ 的极限。对 $m\ge2$ 偶数，$\mathbf z=(z_1,\dots,z_m)$ 为这样的互异位置表，记 $J_A=\{z_i:i\in A\}$，定义
$$
     B_{\mathbf z}(X,s)=
        \tau(s)^{-m}\sum_{A\subseteq[m]}(-1)^{m-|A|} b_{J_A}(X,s).
                                                                    \tag{1}
$$
在 $s=0$ 用连续延拓。以下证明，对于**每个预定** $s\in[0,\infty]$，
$$
 \boxed{\quad
     B_{\mathbf z}(T_r X,s)\ \text{对每张上述表均与 }r>0\text{ 无关}
        \quad\Longrightarrow\quad T_r X=X\ \text{对全部 } r>0 .
 \quad}                                                             \tag{2}
$$
这里用所有有限偶数 $m$。最终选表只会保留有限多个阶数、有限多个位置。

## 两个端点和共同上盖

立方可以直接用格胞积分。固定有界区域内，二点核行和有共同上盖，故光滑逼近立方在磁场二次范数中一致收敛。Wick 上盖再给任意固定阶矩、有限实剂量指数倾斜的传递。[局部磁泛函的一次上盖][charge]给同样的远端传递。因而该规范与光滑窗规范在紧切线集上连续互换。下文所有 $s$ 的紧性指用 $s/(1+s)$ 为坐标。

对任一固定位置表，$b_J$ 在实轴有限处连续，零附近有共同复盘。第 $l$ 次 Taylor 系数对输入源为 $l$ 次齐次多项式，故在 (1) 中 $l<m$ 的项全部相消，零端连续。无穷端的联合连续性可如下核对。用[有限距离原格比 (1)](ratio.md)的公式，窗换为本页的立方。固定的远窗距离 $L$ 充分大，分离两探针和全部源。由 GHS，在原格任一非负场下，
$$
 E_0\left|(P_R-E_h P_R)e^h/E_0 e^h\right|
        \le\sqrt{\operatorname{Var}_h(P_R)}\le v_R .
$$
沿用该稿记号，$h$ 表总倾斜指数。故[有限距离逼近 (3)](ratio.md#先固定远窗再找两列)的第一式在正实轴上一致成立，误差 $O(L^{-\epsilon})$ 与剂量无关。

固定 $L$ 后，对每个源立方用[硬盒外律 (1)][hard]。把其它源及两枚探针全部放在远区记录内。相对于两枚探针的外律，对一个源作硬钉替换的对数密度误差在再乘其它源权及归一后至多多一倍。有限个立方可依次处理。若两份探针联合律的密度比与一相差至多 $\eta$，则两协方差之差至多
$$
                 (\eta+\eta^2)\, v_R^2.
$$
确实先按分母律中心化两窗，二次项和两次均值改动分别用 Cauchy 不等式和 GHS。零场分母对固定 $L$ 至少为 $c_L v_R^2$。此处硬盒稿的单位是 $R^3 g_R$，$g_R=\sqrt{G(0,Re_1)}$，本页的总自旋标准差 $R^3 v_R\asymp R^3g_R$。若只对固定的硬盒稿参数 $\lambda$ 取极限，可用 GHS 把所有 $s$ 充分大的协方差夹在硬钉和 $\lambda$ 对应的有限场之间，再送 $\lambda\to\infty$。于是固定 $L$ 的比值在 $s=\infty$ 连续传递，且对任意 $s_R\to\infty$ 传到同一硬钉极限。再用 $O(L^{-\epsilon})$ 的一致逼近，得到 $b_J$ 及 (1) 的联合连续性。

令 $\chi_Z(s)=Q_Z(sp)/\tau(s)$。在全部实际切线及 $0<s<\infty$ 上有
$$
                        0<c\le\chi_Z(s)\le C.                     \tag{3}
$$
小剂量由一次系数为一及统一展开。大剂量下界由非负磁响应的单调性，上界由局部一次范数估计作用在期望为一的正权上。分别取 $\chi_Z(0)=1$ 和饱和极限 $\chi_Z(\infty)$，上下界保留。

## 每枚小盒只留一个中心化读数

取固定的互异有理点 $x_0=0,x_1,\dots,x_m$。取 $r\downarrow0$ 为正整数阶乘的倒数，使 $z_i=x_i/r\in H\mathbb Z^3$。令 $a=d_X(r)$，$Z=T_r X$。滑动幂给 $a\to0$。在 $Z$ 上写
$$
  P_i=Z(p_{z_i})=a X(p_{r,x_i}),\quad
  V_0=P_0,\qquad
  V_i=\frac{e^{sP_i}/E e^{sP_i}-1}{\tau(s)} \quad (1\le i\le m).
$$
先取 $0<s<\infty$。各 $V_i$ 中心化且一次绝对矩有共同上盖，小剂量用指数矩，大剂量用正权期望。写 $\xi=\chi_Z(s)$，则 $\mathcal L_Z(V_i)=\xi$ 对 $i>0$ 成立，$\mathcal L_Z(V_0)=1$。

设 $I$ 是 $\{0,\dots,m\}$ 的非空子集，$l=|I|$，$l'=|I\setminus\{0\}|$。一致于 $s$ 有
$$
 \begin{aligned}
   E\prod_{i\in I} V_i
      &=\xi^{l'}E\prod_{i\in I}P_i+O(a^l r^\eta),\\
   \mathcal L_Z\left(\prod_{i\in I} V_i\right)
      &=\xi^{l'}\mathcal L_Z\left(\prod_{i\in I}P_i\right)
                                                   +O(a^{l-1} r^\eta).
 \end{aligned}                                                      \tag{4}
$$
两主项分别为 $O(a^l)$ 和 $O(a^{l-1})$。常数可依赖给定有理点组。

为证，先固定 $r$，沿实现 $X$ 的格宽 $n$ 取 $rn$ 和 $nx_i$ 都为整数。在原格以边长 $rn$ 的自旋平均除以 $v_{rn}$ 实现 $P_i$，用同一公式定义 $V_i$。格磁泛函为 $\ell$，在小盒单位下用 $v_{rn}\ell$，故 $P_i$ 的该读数为一。以 $\xi_n=v_{rn}\ell(V_i)$ 代 $\xi$，各 $i>0$ 一致，极限为 $\xi$。取固定小 $\rho>0$，使半径 $\rho n$ 的各外盒不交。因 $x_i$ 互异，小盒都在相应外盒深处。给定每个外盒边界，用[有号图样 (1)][signed]，令 $d=g_n/g_{rn}$，得
$$
   |E[P_i\mid\partial]|+|E[V_i\mid\partial]|\le C d,\qquad
   |E[V_i-\xi_n P_i\mid\partial]|\le C d r^\eta\quad(i>0).
$$
后一式的主项恰因磁泛函为零消失。$i=0$ 只用第一式。给定外部后各盒内部独立，故乘积经投影后有 $O(d^l)$ 上盖，逐个换成 $\xi_n P_i$ 的总误差 $O(d^l r^\eta)$。对远端磁泛函也能先作同一投影，因为定义中的远端自旋在全部盒外。投影后仍在固定倍 $n$ 的大盒内，$v_{rn}\ell$ 的一次范数上盖至多 $C v_{rn}/g_n\le C/d$。最后 $v_n/v_{rn}\to a$ 且 $d\asymp v_n/v_{rn}$。先送 $n\to\infty$ 得 (4)。

## 子集差的首项

置 $B_{m+1,X}=D^{m+1}Q_X(0)$，在互异点上取其连续密度。则
$$
 \boxed{\displaystyle
 B_{\mathbf z}(T_r X,s)
   =(a\xi)^m\left(B_{m+1,X}(0,x_1,\ldots,x_m)+o(1)\right).
 }                                                                  \tag{5}
$$
余项对全部 $s\in[0,\infty]$ 一致。说明为什么读数在固定大剂量仍能提取一个混合系数。作有理函数
$$
    A(t)=
      \frac{\mathcal L_Z\big(\prod_{i=0}^m(1+t_i V_i)\big)}
           {E\prod_{i=0}^m(1+t_i V_i)} .
$$
$\partial_{t_0}A$ 在 $t_0=0$、$t_i=\tau(s)\mathbf1_{\{i\in A_0\}}$ 处即 $b_{J_{A_0}}(Z,s)$。由 (4)，$a A(u/a)$ 在某个与 $r,s$ 无关的小复多盘上一致有界，因为分母常数项为一，所有固定次数的系数都受控。因此 $A$ 的总次数 $h$ 的任一系数至多 $C^{h+1} a^{h-1}$。对子集取差后只留下含 $t_0$ 一次、其余每个变量至少一次的项。除以 $\tau(s)^m$ 后各项额外的幂 $\tau(s)^{h-1-m}$ 至多一，故重复标签共付 $O(a^{m+1})$。

余下的 $[t_0\cdots t_m]A$ 只用每个标签一次。将 (4) 代入分子和分母的有限乘积展开，总误差为 $O(a^m r^\eta)$，主项为
$$
            \xi^m D^{m+1}Q_Z(0)[p_{z_0},\ldots,p_{z_m}]
           =(a\xi)^m B_{m+1,X}[p_{r,x_0},\ldots,p_{r,x_m}] .
$$
第一步只读每个形式变量一次，故线性因子可换成指数。第二步是远腿单位换元。用[分离点系数 (4)][point]让 $r\downarrow0$ 得到 (5)，立方平均在互异点处同样趋于点值。由 (3) 及以上统一误差，固定 $r$ 时先送 $s$ 到两个端点也得到 (5)。

## 恢复场律

若 (2) 左侧成立，取 $Y=T_u X$，$u>0$ 任意。沿上述同一阶乘列取子列，使
$$
     \frac{d_X(r)\chi_{T_rX}(s)}
          {d_Y(r)\chi_{T_rY}(s)}\longrightarrow\lambda\in(0,\infty).
$$
这是 (3) 及同轨道定倍二点的双向比较。该列与有理点组、$m$ 无关。由 (5)，$B_{m+1,Y}=\lambda^m B_{m+1,X}$ 在全部互异有理点组上成立。先平移首点到零，再用分离连续性和[部分 Wick 配对的局部可积上盖][point]，得到对任意测试均成立。因而 $Q_Y$ 和 $Q_{\lambda X}$ 的每一阶相同，包括固定的一阶及消失的偶阶。由[远端恢复][charge]得 $Y$ 与 $\lambda X$ 同律，立方方差一迫使 $\lambda=1$。这证明 (2)。这里对所有阶使用同一 $\lambda$，依赖每枚小盒使用相同的剂量及形状。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[point]: ../../20261211-ising-kac-fold/extremal/point.md
[hard]: ../../20261211-tangent-uniqueness/box/fixed.md
[source]: ../../20261211-c4-01-dilation-order/gauge/source.md
