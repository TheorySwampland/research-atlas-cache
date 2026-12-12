# 成对自适应报告中保留两层张量差的展开

ising-06 内部 selection，Lacia，2026-12-12 UTC。原格条件证明。沿用[树界](cluster.md)、[生成元](generator.md)及其临界格输入。这里采用 10 端[正交补全][complete]与 t16v [整胞补全 (1)–(7)][project]中的逐对投影，取外场变化在零处的一次导数，再送外端至无穷。目标是保留两层磁荷的**差**。与本端[单表线性估计](linear.md)不同，观测是一条共同路径，两个后验响应在同一过滤中比较。与 t16v [逐槽投影 (3)–(4)][projection]不同，本页计算一种指定的真实自适应报告，不作最优费用的变分。

## 原格表和误差单位

取两份独立的零场原格，读有限非空表 $E\subset\mathbb Z^3$ 上的 $X_i=\sigma_i$、$Y_i=\tau_{ki}$，$k\ge1$ 为固定整数。$c_X,c_Y$ 为各自对表上原自旋所加实场的远端磁荷，单站一阶导均为一。两枚磁荷取在该表边际上，表示为有界有号密度 $S_X,S_Y$ 的配对。即 $c_X(h)=E_h S_X$，其中 $S_X$ 是远站自旋除以远端零场二点后，条件于本表的极限，$Y$ 同样。存在性由[有号首项][signed]给出。

给 $a,b>0$，$d=\sqrt{a^2+b^2}$，置

$$
        S=aS_X+bS_Y,\qquad D_i=(b X_i-aY_i)/d.
$$

对 $i\in E$ 取精度 $t_i\ge0$，令 $g_{ij}=g_{1\vee|i-j|}$，

$$
              \chi=\max_{i\in E}\sum_{j\in E} t_j g_{ij}^2 .
$$

以下常数可依赖 $k,a/b$、固定阶数及原格输入。表的点数、直径、总精度均不计入常数。

用共同报告历史下的条件协方差

$$
     a_i(s)=\operatorname{Cov}_s(X_i,S),\qquad
     b_i(s)=\operatorname{Cov}_s(Y_i,S),\qquad
     D_i^{[s]}=\frac{b_i(s)X_i-a_i(s)Y_i}{\sqrt{a_i(s)^2+b_i(s)^2}} .
$$

给定初始自旋后按独立标准布朗噪声 $W$ 读

$$
              dZ_i(s)=\sqrt{t_i}D_i^{[s]}\,ds+dW_i(s),
                         \qquad 0\le s\le1.                        \tag{1}
$$

起点 $a_i(0)=a,b_i(0)=b$，故 $D_i^{[0]}=D_i$。令 $I_i$ 为创新布朗运动，$N_i=I_i(1)$ 是相互独立的标准正态数。$a_i,b_i$ 是严格正鞅。以下写 $U_i=a_i(1)/a,\ V_i=b_i(1)/b$。

在每个 $2l+1$ 槽上取对称张量

$$
         L_l=\frac{b^{2l}\partial^{2l+1}c_X(0)
                         -a^{2l}\partial^{2l+1}c_Y(0)}{d^{2l}},
        \qquad
         \lambda_{l,i}^2=
           \sum_{j_1,\ldots,j_{2l}\in E}
              t_{j_1}\cdots t_{j_{2l}}
                        L_l(i,j_1,\ldots,j_{2l})^2 .
$$

允许重复标号，未除阶乘。固定 $m\ge1$，记
$\lambda_l=\max_i\lambda_{l,i}$，
$\Lambda=\sum_{l=1}^m\lambda_l+\chi^{m+1}$。由树界 $\lambda_l\le C_l\chi^l$，但两份接近时不将其换成此上盖。

## 主结论

当 $\chi$ 充分小，对每个固定 $p\ge2$，

$$
 \boxed{\begin{aligned}
  &\max_i\left\|\sup_{s\le1}
             |a_i(s)/a-b_i(s)/b|\right\|_p\le C_{m,p}\Lambda ,\\
  &U_i-V_i=
       \sum_{l=1}^m \frac1{(2l)!}
       \sum_{j_1,\ldots,j_{2l}}
            L_l(i,j_1,\ldots,j_{2l})
                \left(\prod_{r=1}^{2l}\sqrt{t_{j_r}}\right)
                    {:N_{j_1}\cdots N_{j_{2l}}:}
                  +O_{L^p}(\chi\Lambda+\chi^{m+1}) .
 \end{aligned}}                                                     \tag{2}
$$

冒号内为标准正态的 Wick 积，含重复时用相应的 Hermite 多项式。对 $a_i,b_i$ 两个响应鞅各自为密度的路径概率，亲和损失为

$$
 \boxed{\quad
   1-E\sqrt{U_i V_i}
      =\frac18\sum_{l=1}^m\frac{\lambda_{l,i}^2}{(2l)!}
                    +O_m(\chi\Lambda^2+\chi^{m+1}\Lambda) .
 \quad}                                                            \tag{3}
$$

例如三次未消去时，首项为 $\lambda_{1,i}^2/16$。若 $\lambda_1,\ldots,\lambda_{m-1}=o(\chi^m)$ 且 $\lambda_{m,i}\asymp\chi^m$，则第 $m$ 项是相对误差趋零的首项。不要求两层任一低阶张量独自很小。若 $\lambda_1$ 已为 $\chi$ 阶，(2) 中高阶项可能小于余项，不能把它们单独视为下一阶的全部系数。

## 带竖键的确定性树界

沿报告路径，后验只在每对站上加两份实场和竖键

$$
            J_i(s)=t_i\int_0^s
                    \frac{a_i(r)b_i(r)}{a_i(r)^2+b_i(r)^2}\,dr
                          \in[0,t_i/2].
$$

这是 (1) 中信号平方的似然项，因 $X_i^2=Y_i^2=1$。给任意这类竖键和任意实场，原层最近邻键不变。将第二层站位除以 $k$ 放入同一坐标。两层同一物理位置的两个自旋仍当成两站。对任意 $n$ 个表标号，各槽 $Q_i$ 可取 $X_i,Y_i$ 或两者系数模至多一的线性组合。逐时固定系数，记 $H(A),K(A)$ 为[树界](cluster.md)的树权和带直径因子的树权。声称

$$
 \begin{aligned}
   |\kappa(Q_A)|&\le C_n K(A),\\
   |\kappa(Q_A,S)|&\le C_n(a+b)H(A).
 \end{aligned}                                                       \tag{4}
$$

先核实零场双层的二点上盖。在竖键从零到给定值的直线插值中，任一二点 $G^*_{uv}$ 的导数由零场四点配对界控制于
$\sum_i t_i(G^*_{uX_i}G^*_{vY_i}+G^*_{uY_i}G^*_{vX_i})$。对表站用

$$
           \sum_i t_i g_{ui}^2g_{vi}^2\le C\chi\,g_{uv}^2.
$$

因为三角形有一条中转边至少为首尾距离的一半。把 $G^*_{uv}/g_{uv}^2$ 的表内最大值记为 $M$，于是 $M(s)\le C+C\chi\int_0^s M(r)^2\,dr$，小 $\chi$ 给统一上盖。对不在表内的任意站 $u$，$g_{ui}^2$ 行和仍至多 $C\chi$，只须取最近的表站代换 $u$。用已有的表内上盖和同一积分不等式的线性版，得任一站到表站的相应上盖。特别取一枚远站，除以该层原零场远端二点，送远，表中所有单站对 $S$ 的响应至多 $C(a+b)$。任意实场用共同实场的截断二点上盖，故此结论不变。这里两层只在有限表重权，给定两张表以后各自远站的条件律保持原来的条件律。

还要给两层连同竖键的盒内零场正壁一臂上盖。取两层同一物理格盒，在外壁或出盒邻站钉正。对内部站 $u$ 写 $r_u$ 为到盒外距离与一取大，$m_u$ 为正壁均值。若 $r_u$ 足够大，暂撤去 $u$ 周围半宽 $r_u/2$ 内的竖键。给这个小盒钉全正上盖，可知此时 $m_u\le C g_{r_u}$。沿直线加回所撤竖键，用非负场 GHS，

$$
    m_u\le C g_{r_u}+
      C\sum_{i:\ |u-i|\le r_u/2}
                     t_i g_{ui}^2(m_{X_i}+m_{Y_i}) .
$$

确实加一键的导数至多为两个单站均值与另端截断二点的交叉和，均值可用终值，截断二点去场补图后用刚证的零场上盖。右边站到盒外距离与 $r_u$ 可比。故 $\max m_u/g_{r_u}\le C+C\chi\max m_u/g_{r_u}$，小 $\chi$ 吸收。小距离直接用一。再用任意共同实场的壁差比较，得有号背景下的振幅上盖。

现在照[树界稿的分块归纳](cluster.md#选择一层分块)同时切两层小盒。竖键只连同一物理位置，不会跨过小盒的分隔壁。条件独立、有序耦合及上述单站振幅正是那里所需的输入。先把 $S$ 写成两枚原格远站除远端二点的正线性组合，作 (2) 型外端比较后送远，即得 (4)。线性组合槽逐一展开。

$a_i,b_i$ 的正性也可逐报告验证。固定非负竖键，先在零实场用 GKS 与原来单站磁荷一取得正下盖。加任意实场后，由[正 Laplace 表示](report.md#正-laplace-表示与对数半凸性)，配分平方乘截断二点是正测度的 Laplace 变换，在零场反号对称，故其值至少为零实场的值。分别取远端极限，仍得严格正。有限表上的系数对当前场和键光滑，分母在紧集内有正下盖，观测方向始终有界，故路径构造可用[整胞补全](../../20261211-tangent-uniqueness/transport/bridge/project.md)的有限维似然方程，逐个有界区间延拓。也可先作有限远站，最后在有限表上用一致的局部 Lipschitz 控制送远。

## 当前通道和固定差模

对任何固定标号槽表 $Q_A$，条件累积量满足

$$
 \begin{aligned}
   d\kappa_s(Q_A)
     ={}&\sum_j\sqrt{t_j}\,\kappa_s(Q_A,D_j^{[s]})\,dI_j\\
       &-\frac12\sum_j t_j
           \sum_{\varnothing\ne L\subsetneq A}
                \kappa_s(Q_L,D_j^{[s]})
                \kappa_s(Q_{A\setminus L},D_j^{[s]})\,ds .
 \end{aligned}                                                       \tag{5}
$$

这里亦可在固定槽中放 $S$。对条件矩母函数应用鞅公式，取对数后漂移为后验指数倾斜所引起的信号均值位移的负平方之半，逐一求导即得 (5)。信号方向只取当前可预测值，不对它求参数导。因 $\kappa_s(S,D_j^{[s]})=0$，$a_i,b_i$ 无漂移，故由 (4) 为真鞅。

令 $A$ 非空，以下各槽的 $D_i$ 始终取起始方向，定义

$$
       R_A(s)=\frac{d}{ab}\kappa_s(S,(D_i)_{i\in A}),\qquad
       R_i=a_i(s)/a-b_i(s)/b .
$$

独立初值和翻号使 $R_A(0)$ 在 $|A|=1$ 或偶数时为零，在 $|A|=2l+1\ge3$ 时恰为 $L_l(A)$。置

$$
       E_{Aj}(s)=\frac{d}{ab}
              \kappa_s(S,(D_i)_{i\in A},D_j^{[s]}-D_j).
$$

允许 $A$ 为空。当前方向与初始方向之差的每个系数绝对值至多 $C|R_j|$ 这一说法在两个响应同时很小时未必成立。以下分两步处理。令 $B_j^*$ 是 $a_j(s)/a$ 或 $b_j(s)/b$ 在 $[0,1]$ 上曾低于 $1/2$ 的事件。在其补集上确有该系数上盖，在整个空间则系数至多二。因此

$$
     |E_{Aj}(s)|\le C H(Aj)(|R_j(s)|+{\bf1}_{B_j^*}).               \tag{6}
$$

每个 $j$ 单独有 $\Pr(B_j^*)\le C_N\chi^N$，$N$ 可预先取任意大，不能直接对所有 $j$ 作并集。确实 $a_j/a,b_j/b$ 的鞅系数由 (4) 上盖于 $C\sqrt{t_l}g_{jl}$，故任一固定 $p$ 阶路径最大位移的范数至多 $C_p\sqrt\chi$，提高矩阶即可。还能得到

$$
   \max_i\left\|\sup_s |a_i(s)/a-1|+\sup_s|b_i(s)/b-1|\right\|_p
                     \le C_p\chi .                                \tag{7}
$$

为证，$\kappa_s(S,Q_i,Q_j)$ 对固定单站槽初值为零。由 (4)、(5) 及[生成元稿的树缩并 (3)–(4)](generator.md)，固定 $i,j$ 的该量在路径上的最大值的 $p$ 阶范数至多 $C_p(a+b)g_{ij}\sqrt\chi$。具体地，增加 $l$ 的创新项付 $\sqrt{t_l}(g_{il}+g_{jl})$，漂移付 $t_l(g_{il}+g_{jl})^2$。代回两份响应鞅的系数求平方和，得 (7)。这个证明允许在系数中的新槽使用两个固定坐标的有界可预测组合。

由 (5)，

$$
 \begin{aligned}
   dR_A={}&
          \sum_j\sqrt{t_j}(R_{Aj}+E_{Aj})\,dI_j\\
          &-\sum_j t_j\!
             \sum_{\varnothing\ne J\subseteq A}
              \kappa_s((D_i)_{i\in J},D_j^{[s]})
                          (R_{(A\setminus J)j}+E_{(A\setminus J)j})\,ds .
 \end{aligned}                                                       \tag{8}
$$

当 $J=A$ 时第二因子恰为零。这里最重要的是所有非误差项都带一个 $R$，没有只按两层普通磁荷的各自大小支付的独立漂移。

## 固定一槽的加权二次范数

记

$$
   P_n=\max_{i_1}\left[
        \sum_{i_2,\ldots,i_n} t_{i_2}\cdots t_{i_n}
               \left\|\sup_{s\le1}|R_{i_1\cdots i_n}(s)|\right\|_p^2
                         \right]^{1/2}.
$$

本节暂略 $p$ 下标。对任意固定 $n$，(4) 及按树叶倒序求和给 $P_n\le C_n\chi^{(n-1)/2}$。设 $P_n^0$ 为只取初值时的版本。在 (8) 中，纯 $R$ 的创新积分贡献至多 $C_p P_{n+1}$，由鞅矩界与 Minkowski。由 (6)，其余创新项贡献至多 $C_n\chi^{n/2}(P_1+\chi^N)$，这里及下文 $N$ 取充分大的固定整数，坏事件概率预先使用更高的幂。

核对漂移。设 $h=|J|$，第二因子槽数 $r=n-h+1$。漂移中纯 $R$ 项至多

$$
                          C_n\chi^{(h+1)/2}P_r .                    \tag{9}
$$

确实固定 $j$ 和 $u\in J$，第一因子由 $C_n K(jJ)$ 上盖。保持 $u,j$ 不变，按 $J\setminus\{u\}$ 的槽作带权平方和再开根，得 $C_n g_{uj}^2\chi^{(h-1)/2}$，由[逐次删标号](generator.md#每次加一标号的费用)即可。若整个式子的固定首槽在 $J$，就取它为 $u$，以 $j$ 为锚控制第二因子，用 Minkowski 先保留 $\sum_j t_j$，最后用一遍行和。若首槽在 $A\setminus J$，任选一枚 $u\in J$，在其余 $J$ 槽取完范数后，剩下从 $j$ 到 $u$ 的核为 $g_{uj}^2$，在 $\ell^2(t)$ 上范数至多 $\chi$。对每组固定的 $A\setminus J$ 标号应用，再对其中未固定的槽取平方和，得同一上盖。对含 $E$ 的漂移只须将 $P_r$ 换成 $C_n\chi^{(r-1)/2}(P_1+\chi^N)$。

因此对 $1\le n\le 2m+2$，

$$
       P_n\le P_n^0+C_{m,p}P_{n+1}
               +C_{m,p}\sqrt\chi\left(\max_{r\le2m+2}P_r+\chi^N\right).
$$

末端 $P_{2m+3}\le C_m\chi^{m+1}$。有限次倒序代入，取最大值，吸收 $\sqrt\chi$ 项，得 $\max_{n\le2m+2}P_n\le C_{m,p}\Lambda$。可同时为 $2p$ 重做本步。又对 $n=1$ 时的 $E_{ij}$，用证明 (7) 时含两枚单站的累积量估计，(6) 的范数界还可多乘 $\sqrt\chi$，代价是 $P_1$ 使用 $2p$ 阶。于是所有 (8) 的漂移积分及 $E$ 的创新积分在对应的固定一槽范数下至多 $C_{m,p}\chi\Lambda$。

## 恢复随机项

从 $R_i(1)$ 开始迭代 (8)，只继续展开纯 $R$ 创新积分，其余在当步保留为余项。每层的纯创新积分把下一层固定一槽的范数至多乘 $C_p$。到槽数 $2m+3$ 为止，总误差因而至多 $C_{m,p}(\chi\Lambda+\chi^{m+1})$。各初值项为对称确定核的 Itô 迭代积分，正是 Wick 积除迭代次数的阶乘，故得 (2)。

由两份正鞅的均值一，

$$
      1-E\sqrt{U_iV_i}
          =\tfrac12 E\frac{(U_i-V_i)^2}
                              {(\sqrt{U_i}+\sqrt{V_i})^2}.
$$

两值在 $[1/2,3/2]$ 时用 (7) 和 (2) 四阶矩把分母换成四，代价 $O(\chi\Lambda^2)$。其余事件上分式至多 $|U_i-V_i|$，概率由 (7) 取充分高矩可小于任意预设幂。因 $\Lambda\ge\chi^{m+1}$，其贡献也可吸收。Wick 等距及各阶正交给 (3)。

## 范围与版本

同一有序耦合中的两条响应路径可以按[逐对报告 (4)–(5)][reveal]使用亲和度。本页不曾把两层先各自用同一个创新值生成后再声称其边际独立。也没有将 (3) 当成 t16v [可达主值 (1)][attain]里的最优系数。余项允许任意标签数，但须 $\chi$ 对所取固定阶充分小。若全层连续使用已有的重竖键，后续单块不能无条件地重置到本页零场起点。共同均匀伸缩和形变表的额外差异仍待证明，未由此推出 Comparator C。

[树界](cluster.md)、[生成元](generator.md)、[正 Laplace 表示](report.md)、10 端补全、t16v 整胞补全、逐槽投影、逐对报告、可达主值的 Git blob 前缀依次为 `818bbf32281b`、`059a64f518ea`、`552e831daba9`、`9667891a11fc`、`3c521677064e`、`22f57b62765b`、`ee582f86e81c`、`eb56a7124eff`。写作时 atlas 缓存 HEAD 为 `57089d9eca235ac81302c90cc20e61613499c0b5`。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[complete]: ../../20261211-ising-c4-10-replica-coupling/clock/completion.md
[project]: ../../20261211-tangent-uniqueness/transport/bridge/project.md
[projection]: ../../20261211-tangent-uniqueness/transport/skeleton/projection.md
[reveal]: ../../20261211-tangent-uniqueness/transport/reveal.md
[attain]: ../../20261211-tangent-uniqueness/transport/skeleton/attain.md
