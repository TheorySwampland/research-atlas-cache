# 最近邻剪切可以用固定常数定标

Lacia，`ising-trace`。使用[固定倍率传播 (3)–(10)](fixed.md)、[定标 (1)–(6)](calibrate.md)、[单位面元 (2)–(3)](face.md)的全部候选前提。新增 `t16w` [任意矩阵窗 (1)–(6)][window] 于 `f9c96dee`、[平移幂速 (9)][power] 于 `7c230337`、[单元局域 (1)][finite]，以及 `t16y` [完整双镜][whole] 于 `77714746`。完整双镜只用于反对称部分。下文不假设出现尺度协变切线。**条件性加强**，未独立复核上游全链。

## 陈述

最近邻键记 $P_i=\sigma_0(\sigma_{e_i}+\sigma_{-e_i})/2$，$\bar P=\sum_iP_i/3$。$F_{ij}(x)$ 为[面元稿](face.md)的单位方格对角差，坐标轴换成 $i,j$。取四个相邻方格的平均
$$
        \bar F_{ij}(z)=\tfrac14\sum_{u,v\in\{0,1\}}
                                     F_{ij}(z-u e_i-v e_j).
$$
**存在两个与距离、方向和切线无关的正常数 $l_D,l_F$**，使得以
$$
      B_{ii}=-(P_i-\bar P)/l_D,\qquad B_{ij}=-\bar F_{ij}/l_F
                       \quad (i\ne j)                              \tag{1}
$$
为固定格点对称无迹模板，沿所有实际磁切线列有 $R^3 B\leadsto T^0$。具体指任意固定正半径立方外的预测收敛，及互离位置上相应的配对。原来的 $L_D(R),L_F(R)$（[半线 (1)](line.md)）分别趋于这两个常数。以下还给出原格 $B$ 和幂宽仿射分数间的**严格幂**外预测精度。未由此断言原格已以幂速趋向某一枚连续切线。

## 统一于输入的余量

取两种代表 $Z=P_1-P_2$ 或 $\bar F_{12}$。前者用斜坐标双镜，后者用坐标双镜。写 $a(t)=\|Q_t Z\|_2$，$Q_t$ 为立方外条件期望。两者皆有[固定稿 (10)](fixed.md)。对 $\bar F_{12}$，可直接用[面元稿 (3)](face.md)在四个中心作共同的强收敛，取整数立方使用同一薄层论证，从而 $a(t)$ 与一枚方格的预测范数之比趋于一，方向同号。

存在 $\delta>0$，使对任意同字符平方可积格点 $A$，支在半径 $r$ 立方，$r$ 足够大，$R\ge 4r$，有一个不依赖 $R$ 的 $c_A$ 满足
$$
     |c_A|\le C\|A\|_2/a(r),\qquad
     \|Q_R(A-c_A Z)\|_2\le C(r/R)^{3+\delta}\|A\|_2 .                \tag{2}
$$
这里取纯字符，包括交换双镜坐标及第三镜为偶。同一 $\delta$ 可用于双镜分别奇且交换两轴奇的磁偶读数，后者取 $c_A=0$。

这是[定标 (6)](calibrate.md)保留初始半径的形式。具体从半径 $2r$ 开始，$Q_tA,Q_tZ$ 张成的面积满足
$$
     v(t)\le C(t/r)^{-6-\epsilon}\|A\|_2 a(r),\qquad t\ge 2r ,
$$
由于每个足够大的固定倍率 $B_0$ 的二阶外幂至多 $C B_0^{-6-\delta_0}$，选定一个倍率迭代后取 $\epsilon=\delta_0/2$。初始面积至多 $\|A\|_2 a(r)$。取 $\eta<\epsilon/6$，用 $a(t)/a(r)$ 的两侧 $-3\pm\eta$ 幂盖。最小二乘误差 $v(t)/a(t)\le C(t/r)^{-3-\epsilon+\eta}\|A\|_2$。系数在 $t$ 到 $2t$ 的变化至多此式乘常数再除以 $a(2t)$。几何求和得 (2)，例如 $\delta=\epsilon/2$。交换奇块直接用[完整双镜][whole]及[固定稿 (5)](fixed.md)，该块上同一倍率的算子范数至多 $C B_0^{-3-\delta_0}$，按一阶迭代。

## 幂宽单元

对矩阵 $H$ 写
$$
    \mathcal A_R(H;z)=s^{-3}E_W J^s_{z,M}(H),\qquad
    s=\operatorname{odd}(R^{1-\lambda}),\qquad M=(R/s)^\omega .     \tag{3}
$$
这里 $J$ 是[窗稿 (1)][window]的中心化仿射分数，$s$ 为最近正奇数。取 $0<\omega<\delta/(2(3+\delta))$。选固定 $\lambda>0$ 足够小，使 $4\lambda<(1-\lambda)\kappa'$，其中 $\kappa'$ 是[幂速 (9)][power]的指数。可随以下用途再缩小一次 $\lambda$。对 $R\le R'\le2R$，$f$ 支在单位立方，有
$$
 \begin{aligned}
   \left\|Q_{4R}\sum_z f(z/R)\mathcal A_R(H;z)\right\|_\infty
             &\le C |H|\,\|f\|_{C^2},\\
   \left\|Q_{4R}\sum_z f(z/R)
       (\mathcal A_R(H;z)-\mathcal A_{R'}(H;z))\right\|_\infty
             &\le C R^{-\tau} |H|\,\|f\|_{C^2}.                     \tag{4}
 \end{aligned}
$$
$\tau>0$ 可缩小，几何形状允许任意固定比例的分离。第一式把宽度逐倍增至小常数乘 $R$，第二式用[窗稿 (2)][window]一次。每一步保留 $h^\eta$（$h=s/R$）、$h^{-3}M^{-N}$ 和 $h^{-4}s^{-\kappa'}$，最后一项来自[幂速稿 (9)][power]，只在分离外端使用。中间截断半径取 $O(\sqrt{sR})$，首末端按 (3)，$N$ 充分大。故几何求和，第二式可取任意严格小于 $\min(\lambda\eta,(1-\lambda)\kappa'-4\lambda)$ 的正数。没有把这个误差赋给原来的对数宽单元。

沿 $X_R\Rightarrow X$，$\mathcal A_R(H)$ 在分离窗和单侧磁矩中趋于 $T:H$，这是[单元稿](cell.md)第一步对矩阵窗的直接用法。先从幂宽逐步换到小固定比例 $h_0 R$ 再用其固定比例极限，误差 $O(h_0^\eta)+o_R(1)$。矩阵窗只把信号中的位移向量改乘 $H$；碰撞、仿射核逼近和去噪都允许这个改动。反对称的连续读数为零。这里仅断言定性趋近。

## 单元对应的系数没有慢漂移

先取 $H=\operatorname{diag}(1,-1,0)$ 或 $H=(e_1e_2^\top+e_2 e_1^\top)/2$，相应的 $Z$ 如 (2)。令 $A=\mathcal A_R(H;0)$，$c_R=c_A$。由立方等变性，字符正是 (2) 所需；截断域、网格和积分过的顺序均有此等变性。$A$ 的支撑半径 $r\le C sM$，二次范数 $O(s^{-3})$。故对任意小而固定的 $\rho>0$
$$
        \|Q_{\rho R}(\mathcal A_R(H;0)-c_R Z)\|_2
             \le C_\rho R^{-3-\tau},\qquad
          0<\tau<\lambda[\delta-\omega(3+\delta)]                 \tag{5}
$$
并取 $\tau$ 不超过 (4) 可用值。误差由 (2) 乘 $s^{-3}$ 直接得到。反对称 $H=e_1 e_2^\top-e_2e_1^\top$ 在 (5) 取 $c_R=0$。这一步若将 $M$ 直接取成 $(R/s)^{1/2}$，仅靠 (2) 可能损失过大。

取一个固定非负、积分一、支撑足够小的光滑窗 $f$。有
$$
            \left\|Q_{4R}\sum_z f(z/R)Z(z)\right\|_2
                      \ge c L_Z(R) ,                               \tag{6}
$$
$L_Z=L_D$ 或 $L_F$。证明时在 $8R e_3$ 的最近格站放 $R^3 Z/L_Z(R)$ 并条件到其半径 $R/4$ 立方外，得到只读远端一圈、二次范数一致有界的测试。把 (6) 中的量除以 $L_Z(R)$ 后配该测试。沿任一实际列，配对极限是 $\langle (T:H)(x)(T:H)(8 e_3)\rangle$ 对 $f$ 的积分，由[剪切 (3)](shear.md)及核导数上盖，固定小窗便有统一正下界。

用 (5) 逐格求和，只需把一次预测转到整个窗外。结合 (4),(6) 得
$$
     |c_R|L_Z(R)\le C,\qquad
     |c_R-c_{R'}| L_Z(R)\le C R^{-\tau}\quad(R\le R'\le 2R).       \tag{7}
$$
还有 $c_R L_Z(R)\to-1$。一条直接证明是沿任一同时使磁场和这个有界数收敛的列，用支在 $\operatorname{supp} f$ 外的磁窗积测试 $\sum f(z/R)\mathcal A_R(H;z)$。按幂宽单元的定性极限及 (5)，同一读数在极限中等于 $T:H$ 和 $-\lim c_R L_Z(R)$ 乘 $T:H$ 的相同磁配对。至少一份这样的配对非零。否则用磁窗多项式稠密性对远立方的应力壳代表测试，违反 (6) 证明中的严格正配对。允许选沿该列的磁窗。于是极限值唯一。

从而对大 $R$，$c_R<0$，且 $\log(-c_{R'})-\log(-c_R)=O(R^{-\tau})$。几何求和得 $c_R=c_\infty+O(R^{-\tau})$，其中 $c_\infty<0$。故
$$
                 L_Z(R)\longrightarrow l_Z=-1/c_\infty
                           \quad\text{于全部实半径}.                \tag{8}
$$
同一常数可用于全部坐标置换，且与 (3) 中各个合法参数无关，因为 $L_Z(R)$ 由原格定标式预先固定。将 $c_R$ 换成 $c_\infty$ 时，$a(\rho R)=O_\rho(R^{-3})$ 足以支付同阶误差。于是由线性和立方对称，对任意实矩阵 $H$，
$$
   \boxed{\quad
    \left\|Q_{\rho R}\left(
       \mathcal A_R(H;0)-B(0):H
                     -\tfrac13\operatorname{tr}H\,\mathcal A_R(I;0)
                          \right)\right\|_2
                    \le C_\rho |H| R^{-3-\tau} .
   \quad}                                                           \tag{9}
$$
(8) 只由定性聚点识别，(9) 则有幂精度。若只用对数版[窗稿][window]，同样可将 (3) 的 $s$ 改为 $R(\log R)^{-A_*}$ 的最近奇数，$\omega$ 不变，$A_*$ 随所求精度固定充分大。(4),(5),(7) 的幂余量改成任意固定负对数幂，几何求和在对数上损失一次，仍得 (8)。这条较短版本不需要[幂速 (9)][power]。

[window]: ../20261211-conformal-locality/choice/drift/window.md
[power]: ../20261211-conformal-locality/choice/drift/power.md
[finite]: ../20261211-conformal-locality/choice/drift/finite.md
[whole]: ../20261211-scale-rigidity/mirror/whole.md
