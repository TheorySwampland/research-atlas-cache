# 缩点大磁荷同时插入任意多个分离磁标

本端 ising-09，Lacia。题定三维临界最近邻、单位耦合、零场、无限体积自由态。以下是候选推导，接 01 [大磁荷外壁 (1)–(4)][outside]，05 [共同试验律 (1)][net]，以及 t13s 的[有号投影 (2)][signed]、[磁标融合 (1)–(3)][fusion]和[远端磁泛函 (2)–(3)][charge]。在[两场夹逼](pin.md)中需要知道插入后**越过多少枚根**，只知道配分的符号还不够。

## 磁标与单位

$U_n\to U$ 是实际磁切线正倍数在共同物理坐标下的非零收敛，$g_n(1)\asymp1$，$K_n(s)=g_n(s)^2$ 是二点核，采用题定切线的旋转不变性及全尺度滑动幂。用 $X(x)$ 简记在 $x$ 的磁插入。下列式子只在互异点上读核。给定有限点集 $A$，记 $X_A=\prod_{x\in A}X(x)$，
$$
 C_U(A)=E_U X_A \quad(|A|\text{ 偶}),\qquad
 L_U(A)=\ell_U(X_A)\quad(|A|\text{ 奇}) ,
$$
其中 $C_U(\varnothing)=1,\ L_U(\{x\})=1$。$\ell_U$ 除去无穷远腿的二点，$\ell_U(X(h))=\int h$。实际插入可先把每一枚点标投到自身的互不相交小盒壁，使之成为有界读数，再读配对。也可取各点正概率磨光的极限。[分离磁矩][point]给出的连续核与此相同。因零场 GKS 配对下盖，每个上述数严格为正。远腿版本由有限远标配对后送远得到。

用到以下三种传递。

* 场沿本列收敛时，分离点矩和带一枚远腿的分离点矩也收敛。对后者先把各近标按固定几何缓冲投到各自外壁，单臂上盖给一致范数界。[磁泛函 (2)][charge]的远端误差于是统一，再用有限分离点传递。有限个有正距的光滑窗的固定矩也可同乘，积分用 Wick 和二点局部可积性。
* 两枚点 $x,z$ 靠拢、其余点与之有固定正距时，两个点的乘积可在上述任一类矩中以 $K_U(|z-x|)$ 代替，误差为相对 $o(1)$。由[偶块 (2)][fusion]，相对误差估计对外点内部距离无要求，故多一枚远腿时先保留远点再送远。
* 当 $A$ 奇，$|z|\to\infty$ 时 $C_U(A\cup\{z\})/K_U(|z|)\to L_U(A)$。当 $A$ 偶，$L_U(A\cup\{z\})\to C_U(A)$。第二式将 $z$ 与远腿作外组，仍由[偶块 (2)][fusion]得到。空集也满足第二式。

## 局部前提

$u_n\ge0$ 为有界体窗，密度不必一致有界。设
$$
    \operatorname{supp}u_n\subset Q_{r_n}(0),\quad r_n\to0,\qquad
       F_n(u_n)<1,\qquad J_n(u_n)\to\infty .                       \tag{1}
$$
$F$ 是首枚正零点倒数，$J=H/M$，$M=E\cos X(u)$，$H=\ell(\sin X(u))$。这里 $J$ 在**未把 $r_n$ 换成一**的单位趋于无穷。

另要求此列有下述外壁估计。对 $0\le t\le1$ 写 $q=J_n(tu_n)$，$o$ 为任一固定平移中心，$\Sigma$ 是包住平移后支撑的固定半径小盒壁，$B_o$ 为中心磁点给定该壁的零场预测。用原格实现时，对每行先取格极限的上盖。要求
$$
   \frac{E[e^{\mathrm i X(tu_n)}\mid\Sigma]}{M_n(tu_n)}
          = 1+\mathrm i q B_o+o(1)(1+q)                           \tag{2}
$$
在壁图样上取上确界，误差对 $t$ 一致。这里及下文在 $o$ 处读窗时已平移。只用每个固定半径，误差允许依赖半径。

充分条件是 01 [外壁稿 (1)][outside]。确实在支撑半径 $r_n$ 的单位上，只对原剂量中近根的固定相对小球要求归一磁荷小，无须增剂量。该条件对子窗保持。其 (4) 的奇误差在固定外壁上是 $o(1)q$。居中偶部用该稿紧随 (4) 后保留的线性上盖
$$
     C_\Sigma r_n^\gamma q^2/(1+g_n(r_n)q)\le o(1)q .
$$
这是从内壁的 $C\min\{g_n(r_n)^2 q^2,g_n(r_n)q\}$ 经偶融合得到。下文亦允许其它途径给 (2)。

## 各自调节而后合并

令 $A$ 有 $m$ 枚点。在各点用 $u_n$ 的平移 $u_{x,n}$。对 $0\le\theta_x\le\theta_{*,n}=\arctan J_n(u_n)$，用唯一的 $t_x\in[0,1]$ 使 $J_n(t_xu_n)=\tan\theta_x$。唯一性及连续性由单腿正分式。令 $b=\sum_x t_x u_{x,n}$，$h$ 为与各点有正距的固定光滑实窗。把
$$
      \big(M_n(b+\lambda h),\, H_n(b+\lambda h)\big)
$$
除以严格正的
$$
           \prod_{x\in A} M_n(t_xu_n)\sqrt{1+J_n(t_xu_n)^2}.
$$
所得两坐标一致趋于
$$
 \boxed{\quad
   \big(E_U\Re T,\,\ell_U(\Im T)\big),\qquad
      T=e^{\mathrm i\lambda X(h)}
           \prod_{x\in A}(\cos\theta_x+
                              \mathrm i X(x)\sin\theta_x).
    \quad}                                                         \tag{3}
$$
一致性包括全部允许的参数表和 $\lambda$ 的任意固定实紧区间。收敛指与右侧用同一参数时的差趋零。沿逐枚加量的路径只须逐路径使用，不需要整张角表上的统一原格实现。

证明在每个点取固定小盒，盒及 $h$ 的支撑互隔。给定各壁后内部独立，故左侧两坐标中的每个因子换为相应给壁读数。远腿放在全部盒外，替换同样成立。由 (2) 再乘 $\cos\theta_x$，每个因子等于 $\cos\theta_x+\mathrm i B_x\sin\theta_x+o(1)$，范数有界。乘积中至少一个误差因子的总项为 $o(1)$，取远腿用[局部一次范数界 (3)][charge]。主项再解除各磁点的条件。对 $e^{\mathrm i\lambda X(h)}$ 可按 Wick 和指数矩截断 Taylor，乘上各壁预测后截断费用仍一致。固定次项按第一节传递，得到 (3)。若参数随 $n$ 选择，只要对该列参数逐行做格逼近。反证选取违例参数即得所说的一致性。

## 实际根数

写 $b_{A,n}=\sum_{x\in A}u_{x,n}$。若 $h\ge0$ 非零，对每个充分小的固定 $\lambda>0$，则充分晚时
$$
 \boxed{\quad
        k_{U_n}(b_{A,n}+\lambda h)=\lceil m/2\rceil ,
        \qquad M_n(b_{A,n}+\lambda h)\ne0 .
     \quad}                                                        \tag{4}
$$
$k$ 用[连续相位 (1)–(2)][phase]，即 $M+\mathrm i H$ 辐角从零提升后在非根处取最近的 $\pi$ 倍。对正窗为终点前正根数。

先每次只把一枚角从零增至 $\theta_{*,n}$，前面各枚停在终值，后面为零。令 $A_j$ 是前 $j$ 枚。随 $n\to\infty$，第 $j+1$ 段的极限复数沿参数 $\theta$ 为
$$
   \mathrm i^j(a_j\cos\theta+\mathrm i a_{j+1}\sin\theta),\qquad
   a_j=
      \begin{cases}
          C_U(A_j),& j\text{ 偶},\\
          L_U(A_j),& j\text{ 奇}.
      \end{cases}
$$
可将每段线性重参数到共同区间。所有 $a_j>0$，故全条路径距零有正下盖，角提升的极限从零走到 $m\pi/2$。此时再沿 $\lambda h$ 增量。若 $m$ 偶，极限终值在远离虚轴的同一半平面。若 $m$ 奇，极限在 $\lambda=0$ 的旋转方向导数为 $E_U[X_A X(h)]/L_U(A)>0$，故极限终点严格过了虚轴且只多出小角。由 (3) 的一致收敛，实际角提升有同一取整值。对有界体窗可逐行磨光。固定路径的非零下盖和端点实部的严格符号保住提升，或直接用该行的单射线 Lee–Yang 计数。在极限恰是奇数枚且不加 $h$ 时，未作取整断言。

记 $C_U(A,h)=E_U X_A X(h)$、$L_U(A,h)=\ell_U(X_A X(h))$，各在总阶数相符时使用。最后取 $n\to\infty$ 再令 $\lambda\downarrow0$，由 (3) 有
$$
 \boxed{\quad
       \lim_n J_n(b_{A,n}+\lambda h)=
        \begin{cases}
          -L_U(A)/(\lambda C_U(A,h))+O(\lambda),&m\text{ 奇},\\
          \lambda L_U(A,h)/C_U(A)+O(\lambda^3),&m\text{ 偶}.
        \end{cases}
   \quad}                                                         \tag{5}
$$
这里小窗源的内部真配分可以任意小。所有比值只在同一份未取极限的来源窗上相除。

[outside]: ../../20261211-c4-01-dilation-order/rank/exterior.md
[net]: ../../20261211-ising-c4-05/zero/net.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[fusion]: ../../20261211-tangent-uniqueness/higher/odd-projection.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
