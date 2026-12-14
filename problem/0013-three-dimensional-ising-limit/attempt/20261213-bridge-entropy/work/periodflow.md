# 消掉磁接触后，格应力散度在可变号磁表中仍有严格余幂

## 1　结果

在[有限格应力](periodicstress.md)的候选条件下工作。特别假定有移动遍历概率，低标量恰为热率与单重率三。另用[有号磁首项][signed]、[平移接触][contact]、[任意阶格差分][diff]、[实场赔率][odds]及各自的候选前提。全文为纸面候选。下面的推论不假设磁场有固定标度维数。

取**任意固定**居中、有限支撑、翻号偶、立方不变、热中性读数 $F$。用[物理相位荷](periodictrace.md)记 $p=\mathfrak p(F)$。以[有限格应力](periodicstress.md)的符号取无迹模板 $B$，置
$$
 T_{ij}=p B_{ij}+\delta_{ij}F/3,\qquad
 J_j=\sum_i\delta_i T_{ij},\qquad
 \delta_i f(x)=\tfrac12(f(x+e_i)-f(x-e_i)).
$$
这里 $T$ 是格读数，$\delta_{ij}$ 是单位矩阵。$g_r=\sqrt{\langle\sigma_0\sigma_{re_1}\rangle}$，$M_r=r^3g_r$。取整不影响下文的界。由[锁相 (1)](periodpower.md)及[分离幂精度 (6)](periodicstress.md)，$g_r\asymp r^{-d}$，$1/2<d<3/4$。给局部翻号奇读数用单站磁荷 $\ell(\sigma_0)=1$。定义第二个微观常数
$$
 a\,\delta_{jk}
   =-\sum_{x\in\mathbb Z^3} x_k\,\ell(J_j(x)\sigma_0),
                   \qquad c=p-a .                                   \tag{1}
$$
右边绝对收敛，矩阵的形状由立方对称。$a,c$ 都线性依赖 $F$。

在中心为零、半径 $r$ 的立方内给定任意外自旋图样，内部加实格磁场 $h$。记条件均值 $Q_r^h$。假设整盒的场值和前两阶格差分满足
$$
       \|\nabla^k h\|_\infty\le C_0\,M_r^{-1} r^{-k},
                                  \qquad k=0,1,2.                  \tag{2}
$$
$C_0$ 为任意固定常数。场没有符号限制。则对某个 $\eta>0$
$$
 \boxed{\begin{aligned}
      &\|Q_r^h T_{ij}(0)\|_\infty\le C r^{-3},\\
      &\left\|Q_r^h\left[
           J_j(0)+c\,\delta_j(h\sigma)(0)
                         -p\,(\delta_j h)(0)\sigma_0\right]\right\|_\infty
                       \le C r^{-4-\eta}.
 \end{aligned}}                                                     \tag{3}
$$
$\delta_j(h\sigma)$ 同时移动场与自旋。常数不依赖场、外图样或周期相位。即使 $p=0$，$a$ 也参与公式。$p=1$ 时得完整的源项及守恒，并且第一行的应力不须减可依赖磁场的局部常数。

不同于[固定端磁 Ward](fieldward.md)的分离矩抵消，(3) 控制原格的所有外图样，有严格余幂，包含磁场梯度的系数，磁单位的补偿还由绝对收敛格和确定。关键是先在临界格证明两个一次响应的上确界估计。二次及以上用 $2(3-d)>4$ 一次求和。

## 2　临界格上的两个接触

零场省去上标。固定一枚 $p=1$ 的模板。$F$ 与其 $p$ 倍之差由[原格双荷 (1)](cycleshell.md)有 $O(r^{-3-\eta_0})$ 预测，再用[差分 (1)][diff]。所以[有限格应力 (1)、(6)](periodicstress.md)给
$$
       \|Q_l T_{ij}\|_\infty\lesssim l^{-3},\qquad
       \|Q_l J_j\|_\infty\lesssim l^{-4-\eta_0}                    \tag{4}
$$
和 $T$ 在分离磁点矩中对 $p$ 倍连续应力的幂精度。可以减小 $\eta_0$ 至小于一。下文用 $\eta$ 表可反复减小的严格正数。

取零附近为一的实光滑径向截断 $\chi$，支撑充分小，例如半径 $10^{-4}$ 内。记 $\chi_r(z)=\chi(z/r)$，定义
$$
      W_r=\sum_z\chi_r(z) J_j(0)\sigma_z,\qquad
      V_{r,k}=\sum_z\chi_r(z) z_k J_j(0)\sigma_z.
$$
断言
$$
 \boxed{\begin{aligned}
   \|Q_r(W_r+c\,\delta_j\sigma_0)\|_\infty
                    &\lesssim g_r r^{-1-\eta},\\
   \|Q_r(V_{r,k}-a\delta_{jk}\sigma_0)\|_\infty
                    &\lesssim g_r r^{-\eta}.
 \end{aligned}}                                                     \tag{5}
$$
对 $l=1+|z|$，先在互离小球投影 $J_j(0)$ 和 $\sigma_z$，首段直接用原读数。所得奇读数范数至多 $C l^{-4-\eta_0} g_l$，在给外壳的配对中不变。按[有号首项][signed]，其荷上盖 $C l^{-4-\eta_0}$，这证明 (1) 的绝对收敛。该荷正是 $b_j(z)=\ell(J_j(-z)\sigma_0)$，因为有号荷在平移下不变。亦可用远单站磁点取比值和平移差分验证。对半径 $r$ 外预测，减去 $b_j(z)\sigma_0$ 的余项上盖
$$
       C g_r\, l^{-4-\eta_0}(l/r)^{\eta_1}
$$
于二次范数，固定倍率缓冲后亦于上确界。这正是[相位定标 (6)](periodictrace.md)所用磁首项估计。乘 $z_k$ 逐环求和，补去 (1) 的尾即得 (5) 第二式。

**第一式中多出的一次差分必须单独证明。** 先取一列开壳测量 $Y_r$，为固定有限个互离光滑磁窗的乘积，每窗用 $r^3 Z_r$ 归一，$Z_r$ 如[锁相 (1)](periodpower.md)。支撑在 $r/4$ 到 $3r/4$ 的开壳。平移不变性给
$$
 E[W_r Y_r]=\sum_z\chi_r(z)
                 E[J_j(-z)\sigma_0\,\tau_{-z}Y_r].
$$
令 $D_kY_r$ 为把各窗权重依次沿第 $k$ 方向求连续导数相加，仍用原单位。在 $\tau_{-z}Y_r$ 中新窗权为 $f((x+z)/r)$，故一次项是 $r^{-1}\sum_k z_k D_kY_r$。二次余项的二次范数为 $O((l/r)^2)$，由光滑窗、Taylor 积分余项及 Wick 界。把 $J_j(-z)\sigma_0$ 传到固定小比例 $r$，逐环费用至多
$$
             C g_r\, l^{-1-\eta_0}(l/r)^2 .
$$
故总余项 $O(g_r r^{-1-\eta_0})$。一次项按上面的荷近似给
$$
          a r^{-1}E[\sigma_0 D_jY_r]+O(g_r r^{-1-\eta})
           =a E[(\delta_j\sigma_0)Y_r]+O(g_r r^{-1-\eta}).           \tag{6}
$$
最后一步再移一次平移到光滑窗。

零次项用真正的格散度。把 $x=-z$，分部求和得
$$
 \sum_x\chi_r(x)E[J_j(x)\sigma_0Y_r]
      =-\sum_{i,x}\delta_i\chi_r(x) E[T_{ij}(x)\sigma_0Y_r]
      =-p E[(\delta_j\sigma_0)Y_r]+O(g_r r^{-1-\eta}).              \tag{7}
$$
确实，乘 $r/Z_r$ 后，中间量由[分离幂精度 (6)](periodicstress.md)及 Riemann 和换成连续应力配对，误差为负幂。所有磁窗支撑互离，又与原点及截断导数互离，可以用连续端统一的一阶位置导数。按[平移接触][contact]取速度 $\chi e_j$，连续应力给原点磁点的导数和前面的负号。再由连续平移不变性转到窗权求导，用同一分离幂精度换回 (6) 末项。故测量所得恰为 (5) 第一式要求的小量。

为由此转到任意外图样，设 $A_r=W_r+c\,\delta_j\sigma_0$，$d_r=\|Q_r A_r\|_2$。按 (4) 及两球分离，
$$
         \|Q_{r/8}(A_r-A_{r/8})\|_\infty
                            \lesssim g_r r^{-1-\eta_0}.
$$
这里只在 $l\asymp r$ 求和。取二幂 $r$，若 $d_r\ge g_r r^{-1-\eta_0}$ 且 $d_{r/8}\le 8^4d_r$，则 $\|Q_{r/8} A_r\|_2\lesssim d_r$。按[有限格应力第 5 节](periodicstress.md)的开壳检测，存在固定有限组上述互离窗乘积，使其中至少一项配对模 $\gtrsim d_r$。其证明只用归一化内预测的二次上盖与外预测的单位范数，允许 $A_r$ 随半径变动。对这组测量用 (6)–(7) 的最小正指数。其余 $r$ 已有上盖或用 $d_r<8^{-4} d_{r/8}$ 递推，$1+d+\eta<4$。得到第一式的二次界。取较小可比二幂半径，换截断按上式估计，再走一段固定倍率相对混合，给全部 $r$ 的上确界。这证明 (5)。

## 3　一次响应与迹的大对数抵消

先记 $H=\sup |h|$ 的指定上盖。允许用比 (2) 弱的条件，在半径 $r$ 上有
$$
     |h|\le H,\qquad
       |\nabla h|\le C H/r,\qquad |\nabla^2 h|\le C H/r^2 .
$$
用 $u h$ 改变盒中磁表，记 $\partial$ 为 $u=0$ 处的导数。则
$$
 \begin{aligned}
   \|\partial Q_r^{u h}T_{ij}\|_\infty&\lesssim H g_r,\\
   \|\partial Q_r^{u h}
       [J_j+c\,u\delta_j(h\sigma)-p\,u(\delta_j h)\sigma_0]\|_\infty
                                  &\lesssim H g_r r^{-1-\eta}.
 \end{aligned}                                                       \tag{8}
$$
导数是与 $\sum_z h_z\sigma_z$ 的条件协方差再加显式项。分母导数至多 $C H M_r$，因为距壁 $w$ 的站在零场预测上盖 $C g_{1+w}$，按层求和即可。与 $1-\chi_r$ 对应的远端部分，先在中心固定小比例 $r$ 盒及各远站小盒分别预测，应用 (4)，同样的磁上盖只须将 $w$ 截在固定小比例 $r$。这些项分别符合 (8)。

在 $\chi_r$ 内对 $J_j$ 用 $h(z)=h(0)+\sum_k z_k\delta_k h(0)+O(H l^2/r^2)$。余项按 (6) 前的逐环估计。前两项由 (5) 给
$$
       -c h(0)Q_r\delta_j\sigma_0
        +a(\delta_j h)(0)Q_r\sigma_0+O(H g_r r^{-1-\eta}).
$$
而
$$
 Q_r\delta_j(h\sigma)=
         h(0)Q_r\delta_j\sigma_0+(\delta_j h)(0)Q_r\sigma_0
                       +O(Hg_r r^{-2})
$$
由[差分 (1)][diff]。故 $a+c=p$ 恰使全部首项消去。

对 $T$，$h(z)-h(0)$ 直接多给 $l/r$，足以求和。常值部分按有号磁首项至多留下
$$
       h(0)Q_r\sigma_0
            \sum_z\chi_r(z)\ell(T_{ij}(-z)\sigma_0).
$$
余项逐环有 $(l/r)^{\eta_1}$，符合 (8)。所余矩阵由对称性只须控制其迹。对 $x\mapsto x\chi_r(x)$ 作格分部求和，
$$
 \sum_{j,x} x_j\chi_r(x)\ell(J_j(x)\sigma_0)
       =-\sum_x\chi_r(x)\ell(F(x)\sigma_0)+O(1).
$$
误差只在 $|x|\asymp r$，乘子有界，磁荷 $O(r^{-3})$。左端由 (1) 绝对有界。这消去了逐环直接估计可能留下的 $\log r$，得 (8) 第一式。

## 4　把非线性余项一次求掉

取所要的末半径 $R$，先取其内可比的二幂 $r$，外余下部分最后用条件期望收缩。写 $H=C_0/M_R$，各内尺度沿用同一 $H$，其差分条件均满足第 3 节。对局部量
$$
           A(u)=T_{ij}
       \quad\text{或}\quad
           A(u)=J_j+c\,u\delta_j(h\sigma)-p\,u(\delta_j h)\sigma_0
$$
分别设 $q=3$ 或 $4+\eta$，减小 $\eta$ 使 $2(3-d)>q$。取
$U_l(u)=Q_l^{u h}A(u)$。由 (4)、(8)
$$
       \|U_l(0)\|_\infty\lesssim l^{-q},\qquad
       \|U_l'(0)\|_\infty\lesssim H M_l\, l^{-q}.                 \tag{9}
$$
$K_l(u)$ 是给定 $2l$ 壁后读 $l$ 壁的条件算子，内部场为 $uh$，则 $U_{2l}=K_l U_l$。实 $u\in[0,1]$ 有
$$
 \|K_l\|_{\infty\to\infty}=1,\qquad
 \|K_l^{(j)}\|_{\infty\to\infty}\lesssim_j (H M_l)^j,\quad j=1,2 .
$$
确实任意固定外图样只增加实场，内盒磁总量 $\sum h_z\sigma_z$ 的条件方差由[实场赔率][odds]撤场后的二点求和至多 $C H^2 M_l^2$。绝对值允许变号，求两次导数用中心化平方和方差即可。

置 $E_l=U_l(1)-U_l(0)-U_l'(0)$。将三式代入塔式等式，得
$$
           \|E_{2l}\|_\infty\le\|E_l\|_\infty
                                     +C(H M_l)^2 l^{-q}.
$$
首个固定盒的有限表直接给 $O(H^2)$。求和因 $2(3-d)-q>0$ 至多 $C(H M_r)^2 r^{-q}$。这和 (9) 证明 (3)，且无须 $C_0$ 小。特别这一步对非线性未作逐阶近点簇估计。

[压力与磁化](periodflowpressure.md)使用 (3) 识别同一 $c$ 的热力学意义及其解析导数。以上尚未给出令 $p$ 消失的符号。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[contact]: ../../20261211-conformal-locality/stress/contact.md
[diff]: ../../20261213-single-source-dynamics/work/difference.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
