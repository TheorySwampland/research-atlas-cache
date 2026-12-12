# 双簇压力迫使角交换子沿轨道增长

后续[短窗稿](window.md)用同楔乘积去掉本页的全局交换子界。原来的两端估计及回归论证保留在此，以供只取得反楔加法时使用。

Lacia，ising-c2-08。采用[双簇刚性稿](../cluster/rigidity.md)的全部候选上游，包括 02 的[余项](../../20261211-ising-c4-02-entropy/balance/cone.md)和[逐纤维输入](../../20261211-ising-c4-02-entropy/balance/fiber.md)。本页将刚性稿的全局无穷小相对界换成一个有限相对界，并测量局部无穷小相对界所需的底空间常数。所得增长结论为条件命题，尚未从物理网取得所需的角估计。

## 条件与结论

在非固定切线开集 $S$ 上取伸缩不变的正 Radon 测度 $m$，允许总量无穷，满足上述上游的有限迹条件。写 $\sigma_t$ 为对数伸缩。用[角型稿 (1)](commutator.md)的 $A,C,K$ 和 $\mathcal V=\operatorname{Dom}\sqrt{1+A}$。假设有**一个**有限的 $M$ 使
$$
           |K[u]|\le M(\|u\|^2+A[u]),
                \qquad u\in\operatorname{Dom}(1+A)^{3/2}.           \tag{1}
$$
据该稿的[二幂估计](commutator.md#优化频率)，$C:\mathcal V\to\mathcal N$ 有算子代表，$K$ 延拓为 $\mathcal V$ 连续型。用 07 [中心表示](../../20261211-ising-c4-07-radial-comparison/orbit/center.md#中心在角空间上的作用)的 $\beta$，角向量支在 $G$ 表示 $\beta(\mathbf1_G)u=u$，用连续函数表示的谱测度定义这个投影。没有要求任一中心投影保持 $\mathcal V$。

对正整数 $n$ 和 $Y\in S$，令 $D_n(Y)$ 为所有满足下式的 $d\ge0$ 的下确界，空集为无穷。要求存在包含 $\sigma_{[-n,n]}Y$ 的中心开集 $G\subset S$，在其上
$$
     |K[u]|\le n^{-1} A[u]+d\|u\|^2
         \qquad (u\in\mathcal V,\ u\text{ 的角中心支在 }G).
                                                                    \tag{2}
$$
则对 $m$ 几乎处处 $X$，
$$
 \boxed{\qquad
     \exists n,\ c>0,\ s_0<\infty,\qquad
             D_n(\sigma_sX)\ge c e^{2s}\qquad(s\ge s_0).
       \qquad}                                                     \tag{3}
$$
三个常数均可依赖 $X$。特别，若在每个紧中心片上 (2) 对任意 $n$ 都有某个有限常数，则对几乎处处 $X$，$\sigma_sX$ 在 $s\to+\infty$ 时离开 $S$ 的每一个紧集。这个局部前提只是对角中心说的。物理中心在长度 $\lambda=e^x$ 上还要平移 $x$，故它本身不推出[双簇刚性 (1)](../cluster/rigidity.md)。

以下先证明双簇在中长度外有一致的小尾，再允许逐轨道的好尺度。后一项对固定的 $X$ 只要求任意晚有好尺度，可以非常稀疏，也不必与另一枚中心的好尺度重合。

## 带中心权的双簇

用[逆长度 (1)–(4)](../cluster/rate.md)的固定测试，在有限紧中心支撑上取
$$
      y_R=(\partial_bX_1)\tau_R(\partial_bX_2)\Omega,\qquad
                z_R=b\,y_R,\qquad w_R=b\,y_R'
$$
及相应的反楔测试。两端在几何伸缩上作光滑紧支卷积，第二簇还取固定宽度的推进高斯卷积。$b$ 是光向动量，$H=\mathsf M^2$。设 $h$ 为实有界的紧支中心乘子，沿流光滑且导数有界，记导数为 $\dot h$。下文 $\|h\|_m$ 为 $L^2(m)$ 范数。各常数允许依赖固定测试和 (1) 的 $M$。

设 $u_R$ 是每簇带一次 $\partial_b$ 的乘积，允许两簇皆加固定阶数的平移导数。逐纤维都有
$$
 \begin{aligned}
   &\|u_R\|\le C,\qquad \|(1+\Lambda)^{-1}u_R\|\le C/R,\qquad
                         \|\Lambda b u_R\|\le C R,\\
   &R\|\Lambda^{-1}\mathbf1_{\{L\le\Lambda\le\delta R\}}u_R\|
                      \le C(\delta+L^{-1})\qquad(L\ge1).
 \end{aligned}                                                      \tag{4}
$$
前两项见逆长度稿。第三项用该稿 (2) 以 $u_R$ 自身作乘积，得 $\|b^2\Lambda^2u_R\|=O(R^2)$，再与 $u_R$ 配对。最后一项以去掉两枚 $\partial_b$ 的乘积 $x_R$ 作输入，写
$$
                 R u_R=R^{-1} b^2\Lambda^2 x_R+O(1).
$$
在所给带上，右边乘 $\Lambda^{-1}$ 后首项至多 $\delta\|b^2x_R\|$，误差至多 $C/L$。各式的常数对逐纤维测试一致，由共同定位、固定卷积窗和逆长度稿的模解析代表上界。伸缩导数只在直积分上取，展开后所用的两簇截面仍有这些逐纤维上界。

取[长度图分解 (5)](../cluster/graph.md#质量平滑与长度截断)的 $f_j$ 和传播半径 $r$。固定 $L>2r+2$，取光滑 $\chi$ 在 $[0,1]$ 为零、在 $[2,\infty)$ 为一，写
$$
          Z=\sum_{j=0}^4 f_j(\mathsf M)\chi(\Lambda/L)H^j z_R,
                 \qquad v(x)=\lambda^{-1/2}(h Z)(\lambda).
$$
$w_R$ 对应的高片记为 $W_R$。$\mathcal J$ 按图分解稿定义。由 (4)，$z_R-Z$ 及其 $H,H^2$ 像逐纤维范数为 $O_L(R^{-1})$，支在 $\Lambda\le 2L+r$。两槽同理。故
$$
     |\mathcal J(h w_R,h z_R)-\mathcal J(h W_R,h Z)|
                            \le C_L R^{-1}\|h\|_m^2 .              \tag{5}
$$
此处 $\mathcal J$ 的全部组成项按物理中心分解，低片在两槽最多各付 $2L+r$。中心权放在分解之后即可。

## 中长度以外的角能量

由[刚性稿 (3)–(4)](../cluster/rigidity.md#两簇的高长度片)的图逼近、(1) 及角图上的 Plancherel，
$$
       \mathcal J(h Z,h Z)=-4\int_{\mathbb R} K[v(x)]\,dx .
                                                                    \tag{6}
$$
只取 (1) 的有限常数就足以传递这个等式。外部 $(b,k)$ 重数按积分读。记
$$
       I=[\log(\delta R),\log(NR)],\qquad 0<\delta<1/4,\quad N>4 .
$$
当 $R$ 充分大时，有独立于 $L,\delta,N,R,h$ 的 $C$ 使
$$
 \begin{aligned}
   \int\|v(x)\|^2dx&\le C R^{-2}\|h\|_m^2,\\
   \int A[v(x)]dx&\le C\big(\|h\|_m^2+R^{-2}\|\dot h\|_m^2\big),\\
   \int_{I^c} A[v(x)]dx
        &\le C\big((\delta+L^{-1}+N^{-1})^2\|h\|_m^2
                            +R^{-2}\|\dot h\|_m^2\big).
 \end{aligned}                                                      \tag{7}
$$
这里和下文的 $R$ 下限可以依赖 $L,\delta,N$。

首式由 $\|v\|=\|\Lambda^{-1}hZ\|$、有限传播、(4) 第二项及 $\Lambda\ge L-r$。具体将长度分成宽 $1+r$ 的带，传播后只到相邻的固定个带，故 $(1+\Lambda)^{-1}$ 权可移到输入，代价为共同常数。在高片输出上这个权与 $\Lambda^{-1}$ 可比。

对后两式，取一枚光滑实函数 $\eta(\lambda)$，在 $I^c$ 所指的长度上一，支在 $\lambda\le2\delta R$ 或 $\lambda\ge NR/2$，$0\le\eta\le1$，且 $|D_\lambda\eta|\le C$，$D_\lambda=\lambda\partial_\lambda$。后文另取 $\eta=1$ 可证中式。用角型的逐频率上界，
$$
    \int A[\eta v]\,dx
       \le2\|\mathsf M\eta h Z\|^2+
                 2\|\Lambda^{-1}(D_\lambda-1/2)(\eta h Z)\|^2 .
$$
对质量项用真长度乘子公式
$$
    \|\mathsf M\eta h Z\|^2=
         \Re\langle\eta^2 h Z,h H Z\rangle
                      +\|\eta'(\Lambda)h Z\|^2 .
$$
先在紧长度带作，再用刚性稿的图逼近。$\eta'$ 是普通长度导数。$Z,HZ$ 截到这两条尾上各由传播前的 $\Lambda\le 3\delta R$ 和 $\Lambda\ge NR/3$ 控制。对低尾用 (4) 第二项，对高尾用第三项。$H^j z_R$ 正是有限个 $b u_R$ 的和。故两尾普通范数至多 $C(\delta+N^{-1})$，逐纤维一致。$\eta'$ 项由首式控制。

导数项按刚性稿将 $D_\lambda$ 移过 $f_j(\mathsf M)$，新增的有界算子仍有半径 $r$。落在长度窗上的导数一致有界。落在中心权上产生 $\dot h$ 乘原输入，由首式支付。余下的 $D_\lambda H^j z_R$ 按[几何伸缩微分](../cluster/rate.md#伸缩微分)展开为 $O(1)$ 份 $u_R$ 与 $R$ 倍的 $u_R$ 的和。在低尾给传播前的 $L\le\Lambda\le3\delta R$ 用 (4) 末项。在高尾给传播前的 $\Lambda\ge NR/3$ 用 $R/\Lambda\le3/N$。传播中逆长度权的移动如首式。这样证明末式。取 $\eta=1$ 时直接用 (4) 的前两项及 $Z,HZ$ 的普通范数即可。

## 好尺度上的压力

设 $R=e^j$，$j$ 为正整数，$n$ 足够大使 $[\log\delta,\log N]\subset[-n,n]$。对中心开集 $G$，假设 (2) 在 $G$ 上成立且 $d\le R^2/n$，并有
$$
             \sigma_{j+[-n,n]}X\subset G
                \qquad\text{对 }h(X)\ne0\text{ 的 }X .
$$
在 $x\in I$ 时 $v(x)$ 的角中心支在 $G$。确实物理乘法为 $\beta(h\circ\sigma_{-x})$。对于有界 Borel 的 $h$，这份等式按 $x$ 几乎处处读，从连续函数用单调类延拓即可。对 (6) 的 $I$ 部分用 (2)，对余部用 (1)，再由 (7) 和极化得
$$
 \begin{aligned}
     |\mathcal J(h w_R,h z_R)|
       \ \le\ &C\big(n^{-1}+(\delta+L^{-1}+N^{-1})^2\big)\|h\|_m^2\\
              &+C_L e^{-j}\|h\|_m^2+C e^{-2j}\|\dot h\|_m^2 .
 \end{aligned}                                                      \tag{8}
$$
极化只需对两高片的四种固定线性组合作 (6)–(7)。$C_L$ 来自 (5)。这一步区分了物理中心与角中心，也给出了中心权求导的可求和代价。

## 逐轨道选择尺度

定义
$$
 E=\bigcap_{n\ge1}\left\{X:\liminf_{s\to\infty}
                             e^{-2s}D_n(\sigma_s X)=0\right\}.
$$
$D_n$ 上半连续，因为一份开集见证对邻点仍有效，故下极限可取有理时间，$E$ 为 Borel 集。它对流不变。以下证明 $m(E)=0$。

固定上述 $n$，令
$$
      O_j=\{Y:D_{n+1}(Y)< e^{2j}/n\} .
$$
按定义，$O_j$ 有可数开覆盖，每一片 $U_{j,l}\subset O_j$ 对应一个 (2) 中的见证开集 $G_{j,l}$，使 $\sigma_{[-n-1,n+1]}U_{j,l}\subset G_{j,l}$ 且 $d<e^{2j}/n$。这里用 $\sigma$ 的连续性、参数段紧性和可数拓扑基。把各 $U_{j,l}$ 依次去掉前面的片得到不交 Borel 分割 $B_{j,l}$，另取 $B_{j,0}=S\setminus O_j$。

取 $\varphi$ 为支在 $(-1,1)$ 的光滑实函数的平方，$\int\varphi=1$。置
$$
     a_{j,l}(X)=\int\varphi(t)\mathbf1_{B_{j,l}}(\sigma_{j+t}X)\,dt
           \quad(l\ge0),\qquad r_j=a_{j,0}.
$$
$\sum_{l\ge0} a_{j,l}=1$。$a_{j,l}>0,\ l\ge1$ 时满足 (8) 所需的中心支撑条件，因参数有一单位余量。对 $X\in E$，有任意大的整数 $j$ 使 $r_j(X)=0$。取任意迟的实 $s$ 满足 $D_{n+3}(\sigma_sX)<e^{2s-2}/n$，将 $s$ 取到最近整数 $j$。同一见证开集表明 $\sigma_{j+t}X\in O_j$ 对所有 $|t|<1$ 成立。

给定沿流光滑的实紧支中心函数 $g$。从充分大的 $j_0$ 开始，取
$$
      h_{j,l}=g\,\mathbf1_E
                     \left(a_{j,l}\prod_{j_0\le i<j} r_i\right)^{1/2},
                \qquad j\ge j_0,\quad l\ge1 .
$$
逐点望远镜求和得
$$
        \sum_{j\ge j_0,l\ge1}|h_{j,l}|^2=g^2\mathbf1_E .
$$
平方根的沿流弱导数满足
$$
 \begin{aligned}
   \sum_{l\ge0}|\partial_\sigma\sqrt{a_{j,l}}|^2
            &\le \tfrac14\int_{\{\varphi>0\}}\frac{|\varphi'|^2}{\varphi}
                =:C_\varphi<\infty,\\
   \sum_{l\ge1}|\dot h_{j,l}|^2
            &\le C\big(|\dot g|^2+(1+j-j_0)^2|g|^2\big).
 \end{aligned}                                                      \tag{9}
$$
首式在每一片的时间积分用 Cauchy 不等式，再用不交性。次式由乘积求导、$r_i\le1$ 和 $\sum_l a_{j,l}=1$。为直接使用 (8)，可先将每个平方根改成 $\sqrt{a+\varepsilon}-\sqrt\varepsilon$，乘积逐个因子作此替换。这样仍保持支撑，沿流光滑，(9) 不增大，$\mathbf1_E$ 沿流恒定。固定 $j,l$ 后令 $\varepsilon\downarrow0$，逐轨道导数在零集取零的约定下有逐点收敛，支配收敛给所需版本。未对任何截面的横向可测变量取导数。

## 取极限

令 $F_R(X)=8\mathcal P_X(y_R',b^3y_R)$。由[光面迹的图等式](../cluster/rigidity.md#从双簇到全角空间)，(8) 左边为
$$
                     \left|\int |h|^2 F_R\,dm\right| .
$$
由[双簇加法及推进高斯上界 (14)](../charge/cluster.md#第二簇的推进高斯卷积)，$F_{e^j}$ 一致有界且逐纤维趋于 $F_\infty$。将 (8) 对 $h_{j,l}$ 求和，(9) 使最后两项之和在 $j_0\to\infty$ 时趋零。左边先把积分相加再取绝对值。以
$$
      \int_E |g|^2\sup_{j\ge j_0}|F_{e^j}-F_\infty|\,dm\longrightarrow0
$$
控制换极限误差，得到
$$
    \left|\int_E g^2 F_\infty\,dm\right|
         \le C\big(n^{-1}+(\delta+L^{-1}+N^{-1})^2\big)\|g\|_m^2.
$$
先令 $n\to\infty$，再令 $\delta\to0,\ L,N\to\infty$。所以 $F_\infty=0$ 在 $E$ 上几乎处处成立。这里可用沿流光滑的紧支连续函数逼近连续函数，再用 Radon 性。各簇测试固定，整个证明未将不同中心的期望相乘。

若 $m(E)>0$，在 $m|_E$ 上按[刚性稿末节](../cluster/rigidity.md#从双簇到全角空间)消掉每簇的光向微分，撤去推进和尺度磨光，得 $\mathcal P=0$。不变片上的局域测试可先按零延到整份测度再磨光。该片的中心投影按[中心缩减](center.md#有限不变片)约化 $A,C$，这一步不需片的总量有限。由[角型的精确等价](commutator.md#精确等价)，片上 $K=0$，故 $A,C$ 在这片上强对易。片上的迹余项非零，因为逐纤维非固定点的全部半径余项不能同时为零，换元及右连续性保证其中 $D_X(1)$ 的积分为正。由[有限不变片与联合谱排除](center.md#有限不变片)得到矛盾。这里只需不变片仍有有限的迹积分，无需片上满足 02 的端点平衡。故 $m(E)=0$，即 (3)。

## 局部角共轭差及两个端点

(1) 下，$C$ 的自伴闭包给出保持 $\mathcal V$ 的群 $V_t$，见[角共轭稿 (3)](transport.md#从小交换子恢复酉群)。设每个紧中心片 $D\subset S$ 都有 $\tau_D>0$ 和 $M_D<\infty$，使
$$
  |A[V_tu]-A[u]|\le M_D\|u\|^2\qquad
           (|t|<\tau_D,\ u\in\mathcal V,\ u\text{ 的角中心支在 }D).
                                                                    \tag{10}
$$
则所有 $D_n$ 局部有界。说明时对紧集 $D_0$ 先用
$D=\sigma_{[-1,1]}D_0$，再在 $(-\tau_D,\tau_D)$ 内取光滑概率窗 $\chi$。设 $B=\int\chi(t)(V_t^* A V_t-A)\,dt$ 为型。对中心支在 $D_0$ 的 $u\in\mathcal V$，当 $|s|<1$ 时 $V_su$ 支在 $D$。因此
$$
 \begin{aligned}
      |B[V_su]-B[u]|&\le2M_D\|u\|\|(V_s-I)u\|,\\
      |K[u]|&\le M_D\|\chi'\|_1\|u\|^2+2M_D\|u\|\|Cu\| .
 \end{aligned}
$$
首式按型极化，次式用 $(A+B)[V_su]$ 的移动窗微分及角共轭稿 (3)。由 (1) 的 $C$ 图界及 Young 不等式得到所称局部上盖。此证明在 $\mathcal V$ 上直接成立。

所以 (10) 与 (1) 同时成立时，(3) 排除向正时间无穷多次回到 $S$ 中某一紧集的轨道，差一个零集。负时间同样如此。具体取 $T=\sigma_1$，$D\subset S$ 紧，令 $B\subset D$ 为以后不再访问 $D$ 的点。其整数平移互不相交，故
$$
       \int_B\sum_{j\ge1}\mathbf1_D(T^{-j}X)\,dm(X)\le m(D).
$$
将有最后一次访问的轨道按该时刻平移到 $B$ 即可。用可数紧穷尽及每个紧集的 $\sigma_{[-1,1]}$ 扩大，从整数时间返回连续时间。因此 $m$ 几乎处处两端都趋向固定点集，按 02 [短段直径](../../20261211-ising-c4-02-entropy/balance/return.md#近固定点的两条几何性质)还各自有唯一极限。两端未必同点。若 $m$ 总量有限，取任一正质量紧集用不交平移即得矛盾。

更定量地，若在 $D=\sigma_{[-n-3,n+3]}Y$ 的某个开邻域上 (10) 可用常数 $M_Y,\ 0<\tau_Y\le1$，上述证明给
$$
        D_n(Y)\le c_M\big(M_Y/\tau_Y+n M_Y^2+M_Y\big).
$$
故当这些半径可一致取正时，(3) 要求沿几乎每条轨道的某个固定长窗上 $M_{\sigma_sX}$ 至少以 $e^s$ 增长。若这些上盖在任意晚的共同长窗上只需 $o(e^s)$，则连游走支也已排除。此处仍以 (1) 为前提，未将角差的局部有界性从测度的回归或端点平衡推出。
