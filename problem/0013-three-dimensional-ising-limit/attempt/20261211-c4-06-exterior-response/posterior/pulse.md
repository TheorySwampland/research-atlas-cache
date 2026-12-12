# 两磁窄条配对的全部正时间和零端一阶导数

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 使用[窄条和二次压力势 (1)–(6)](strip.md)、[外入口 (1)–(8)](boundary.md)、[二次压力势 (3)–(8)](potential.md)、[真面法向时间图 (1)–(2)](threshold.md)、t16x [磁端通量的单环上盖 (4)][annulus]与 05 [全记录影响 (1)][osc]及其候选输入。全程固定实际切线。沿用窄条稿的 $f_R=\chi e^{iR x_2},H_R,P_R,\beta$，另取严格壁臂幂 $1<p<3/2$。配对仍按双线性延拓，$R\ge2$。

## 结论

令 $C_R=R(N_X(f_R),P_R)$。对任意充分小 $\epsilon>0$ 和任意固定 $m\ge0$，
$$
 \boxed{\begin{aligned}
   |R(e^{-tA}N_X(f_R),P_R)-e^{-Rt}C_R|
         &\le C_{\epsilon,m}(1+Rt)^{-m}
                     \min(1,Rt)R^{\beta-1+\epsilon}
                           + E_m(t,R),\\
   |\langle A e^{-tA}N_X(f_R),P_R\rangle-e^{-Rt}C_R|
         &\le C_{\epsilon,m}(1+Rt)^{-m}R^{\beta-1+\epsilon}
                           + E_m(t,R).
 \end{aligned}}                                                     \tag{1}
$$
这里 $t\ge0$，$E_m$ 可取 $C_{m,L}R^{-L}\min(1,Rt)$，$L$ 任意固定。若只需 $0\le t\le1$，则可取 $E_m=0$。当 $t=0$，第二行用两槽时间幂约定。$C_R$ 收敛到[窄条稿 (2)](strip.md)的有号线段积分。故若线段内有缺陷，则在合适的固定三窗上，上面两条曲线在时间 $s=Rt$ 单位均趋于同一非零常数乘 $e^{-s}$。这里对整个法向量使用真面正时间传递，没有先将它替换成逆质量平方的低质量部分。

## 正高度的外入口

固定
$$
         \frac{1-\beta}{p-\beta}<\gamma<1 .
$$
记 $V_t=e^{-tA}P_R$，$Z_t=(2t)^{-1}L_{f_R}V_t$。先证
$$
                   \|Z_t\|_2\le C R^{\beta-1},
                       \qquad 0<t\le c R^{-\gamma}.                 \tag{2}
$$
相较于[外入口 (2)](boundary.md)，这里须保留两磁窗仍在正高度 $t$。按该稿乘积展开，先看
$$
            \frac1{2t}\int_I
             u_t^{H_R(x,\cdot)}\, L_{f_R} u_t^x\,d^2x,
           \qquad u_t^\varphi=e^{-tA}\xi(\varphi) .
$$
$u_t^x$ 为水平位置 $x$ 的高度 $t$ 磁点预测。取稍大于 $J$ 且与另两片仍有余量的 $J'$，记 $\Pi$ 为给出 $\xi_{J'}$ 的投影。先以 $B_x=\Pi u_t^{H_R(x,\cdot)}$ 替代积分中的磁窗。有
$$
     \sup_x\|B_x\|_2\le C R^{\beta-3/2},\qquad
     \sup_x\|u_t^{H_R(x,\cdot)}-B_x\|_\infty
                                     \le C R^{-1}t^p g_X(t).        \tag{3}
$$
首式用半群压缩和[窄条稿 (3)](strip.md)。次式在每个磁点周围给一张在 $J'$ 上方的固定小半盒，改变 $J'$ 外的底面时，内读数通过侧顶壁的预测振幅至多 $C t^p g_X(t)$。按[全记录影响 (1)][osc]从尺度 $t$ 的有界清洁壳送至固定半径即可。再用 $\int |H_R(x,z)|d^2z\le C/R$。

带外权 $B_x$ 的部分按[外入口 (8)](boundary.md)仍有 $C R^{1/2}\sup_x\|B_x\|_2$ 上盖。为核实这一推广，该处近对只用 $|B_xB_{x'}|$ 与两份局部底面替身分离。远对中分离二阶型的两次链式先允许 $B_x$ 为 $J'$ 内有界光滑面磁柱函数，因为在给此柱取正高度预测作乘积逼近时，远离支撑的梯度由[离端入口 (2)][enter]趋零。具体地先取柱函数中每枚面磁窗的正高度预测，再取固定光滑有界复合函数。固定 $t,R$ 时的两根法向通量在各自磁点之外有确定上盖，故可用普通二次逼近传到任何只读 $J'$ 的 $B_x$。对此处的参数 $x$ 可先在 $x$ 上作有限片逼近，$x\mapsto B_x$ 二次连续，或按两个位置分别作加权配对再积分。所得上盖正是 $C R^{\beta-1}$。

对替换误差，不必用逐点通量的二次范数。按[单环上盖 (4)][annulus]的加权绝对值证明，
$$
         \left\|\int_I \frac{|L_{f_R}u_t^x|}{2t}\,d^2x
                    \right\|_2\le C(1+R).
                                                                    \tag{4}
$$
确实以有限个固定小片覆盖 $I$，位置在同一片内时，上盖为两端 $C^1$ 权的乘积乘可积的 $1+|x-x'|^{-\rho}$，$\rho<1$。各压力端都与这一片有固定正距，权的一阶费用至多 $C(1+R)$。用于正磁点的清洁盒替换与[外入口稿](boundary.md)相同。由 (3) 次行及 (4)，替换费用至多 $C t^p g_X(t)$。交换两腿得到第二项的同样估计。

余下是除以 $2t$ 的三点截断。先在压力有正高度时，对第二磁点按 (3) 的同一半盒投影，提出 $C t^p g_X(t)$，归一后剩下的读数及其条件均值均有确定上盖。第一磁点仍用自身的局部振幅 $U_x$，不取最坏图样的上确界。求二次范数时对 $x,x'$ 用 $U_x U_{x'}$ 作外权。第二磁点的壁函数与第一归一壁函数的乘积，以及展开三点截断后每个单独的函数，均只读远离压力片的上侧和底面记录。由此[单环上盖 (4) 的逐层证明][annulus]完全保留，只多两端各自的 $C t^p g_X(t)$。对 $z,z'$ 的积分分别只须用 $C/R$，这吸收 (4) 的 $1+R$。先传递固定几何，再按一次守恒积分送压力到零高度，成本至多 $C t^p g_X(t)$。由于 $g_X(t)\le Ct^{-\beta}$，$t^{p-\beta}\le C R^{\beta-1}$，得 (2)。

## 环带和与外质量的时间误差

有
$$
       |(S_t(f_R),P_R)|\le C_\epsilon t R^{\beta-1+\epsilon},
                             \qquad 0<t\le cR^{-\gamma}.           \tag{5}
$$
一方面[外入口稿 (1)](boundary.md)保证 $Z_t$ 在固定某个 $\mathcal H^{s_0}$ 中有 $C R^{C_0}$ 上盖，因各半范数只按固定次增长。与 (2) 插值得 $\|Z_t\|_{\mathcal H^s}\le C_\epsilon R^{\beta-1+\epsilon}$，$s>0$ 足够小。于是[压力势 (5)](potential.md)在任意固定大截断的势项满足所需上盖。

另一方面，该稿 (5) 中的外尾只须验证
$$
         t^{-1}\|\mathbf1_U D V_t\|_{L^2(\pi M)}
                          \le C_\epsilon R^{\beta-1+\epsilon}.
$$
按[窄条 (4) 的证明](strip.md)分解 $H_R$。对单张量，正高度磁预测的梯度在 $U$ 上除以 $t$ 后各固定高矩有界，另一磁窗的预测在略高于二的阶数中仍有该稿磁频率的幂次，因为半群是各阶压缩。三点截断的梯度项按[压力势 (6)](potential.md)的证明，在除以 $t$ 后只付 $C t$，其上盖只用窗的模。对 Fourier 变量积分，另有 $t\le cR^{-\gamma}\le C R^{\beta-1}$，这里可先将 $\gamma$ 额外选为大于 $1-\beta$。这就证明 (5)。

记 $W=\chi_0(M_{\rm phys})\ell_0$ 如[窄条稿 (5)](strip.md)。由 05 [质量截断 (5)–(6)][cut]，对 $0\le t\le cR^{-\gamma}$，
$$
       (2A q_t(f_R),P_R)
          = 2(A e^{-tA}W(f_R),P_R)
                                +O_n(t R^{-n}\|P_R\|_2).
$$
左边在零点按外侧极限解释。两者的差是分离解析核的时间一阶导数，因原核为时间偶函数，该导数在零点为零；在固定小的时间邻域内，二阶导数仍可对 $f_R$ 作任意多次水平分部，故有额外 $t$。又由[窄条 (6)](strip.md)，
$$
    \big\|A(e^{-tA}-e^{-Rt})W(f_R)\big\|_2
        \le t \|A(A-R)W(f_R)\|_2 \le C t\sqrt R .
$$
配 $\|P_R\|_2\le C R^{2\beta-5/2}$ 及 (5)，再用 $e^{-tA}N_X=S_t+2A q_t$、$(N_X(f_R),P_R)=2(A W(f_R),P_R)$，得
$$
 \begin{gathered}
        F_R(t)= R(e^{-tA}N_X(f_R),P_R)-e^{-Rt}C_R,\\
        |F_R(t)|\le C_\epsilon (Rt)R^{\beta-1+\epsilon},
                         \qquad 0\le t\le cR^{-\gamma}.             \tag{6}
 \end{gathered}
$$

## 取时间导数与大端

取 $D_t=t\partial_t$。对每个固定 $j\ge0$，某个与 $j$ 无关的有限 $C_1$ 满足
$$
          |D_t^j F_R(t)|\le C_j (Rt)R^{C_1},\qquad t>0 .           \tag{7}
$$
首项 $j=0$ 时利用 $F_R(0)=0$。相应谱乘子 $e^{-t\lambda}-1$ 及 $(t\partial_t)^j e^{-t\lambda}$，$j\ge1$，绝对值都至多 $C_j t\lambda$。按[真面时间图 (2)](threshold.md)把 $\lambda$ 的幂分给两槽，$\sigma>\beta$，$P_R$ 的 $\mathcal H^{1-\sigma}$ 范数至多为某个固定多项式。$C_R$ 有界。故 (7) 成立。

在 $t\le c R^{-\gamma}$，取 $\log t$ 左侧长度一的区间，(7) 的 $j$ 阶上盖和 (6) 的零阶上盖插值，得
$$
           |D_t F_R(t)|\le C_\epsilon (Rt) R^{\beta-1+\epsilon}.
$$
例如 (6) 先取 $\epsilon/2$，以步长 $c_j R^{-\epsilon/2}$ 作单侧 $j$ 点插值。上盖是零阶界除步长，加 $j$ 阶界乘步长的 $j-1$ 次幂，$j$ 足够大即可。这给 (1) 第二行的无衰减版本，因为 $\partial_t F_R/R$ 是该差的负数。$t=0$ 已有[窄条 (1)](strip.md)。

最后只需处理 $Rt\ge1$。按正能量谱锥，把 $N_X(f_R)$ 的动量在 $|k|=R/2$ 切开。低端按 $\widehat\chi$ 的迅降、[真面时间图 (1)](threshold.md)和 $\Lambda_k\ge |k|$ 得任意 $O_L(R^{-L})$ 的普通二次上盖，作用 $A e^{-tA}$ 时最多再付 $C/t\le C R$。高端则有 $C R^{C_2}e^{-Rt/4}$ 的上盖，两个配对皆同。故 $Rt>C_3\log R$ 时，取 $C_3$ 充分大，得到 (1) 所列两项。在 $1\le Rt\le C_3\log R$，可用 (6) 及刚证的导数界，把 $\epsilon$ 先取小一半，吸收任意固定的对数幂。对有界 $R$ 可调大常数，证明 (1)。$t\le1$ 时任意负幂的低端项可并入前项。

**范围与版本**　这里对每一对给定窄条窗的两个标量配对有共同时间控制。未得出整份真面向量的质量谱集中，也未推得 $C_R\to0$。采用窄条 6b692badbd85、外入口 a69c6f496324、压力势 835ce6eb1587、真面时间图 6c490a234cfe、05 质量截断 539992d3a722。

[annulus]: ../../20261211-ising-kac-fold/generator/annulus.md
[osc]: ../../20261211-ising-c4-05/oscillation.md
[enter]: ../../20261211-ising-c4-07-radial-comparison/shell/entrance.md
[cut]: ../../20261211-ising-c4-05/globe/frequency.md
