# 有号背景下真实高斯报告的相对外响应与对数下尾

ising-06 内部 selection，Lacia，2026-12-12 UTC。原格条件证明。沿用[相对稿 (1)–(8)](relative.md)的原格输入。对照 t16v [纯噪声整胞集中](../../20261211-tangent-uniqueness/transport/bridge/uniform.md)与[临界稀疏表](../../20261211-tangent-uniqueness/transport/bridge/critical.md)。本页控制任意外部递增函数的真实后验响应，保留可能任意小的原始振幅。单点结论只要求一行的总精度小，不要求整份似然与纯噪声接近。

## 陈述

几何、先验场和外部递增函数 $F$ 如[相对稿](relative.md)。设 $I=Q_R$，$u_i=\operatorname{Cov}(\sigma_i,F)>0$，$i\in I$。对 $I$ 中各站给定非负精度 $t_j$，作独立标准高斯报告

$$
        W_j=\sqrt{t_j}\sigma_j+N_j,\qquad
        u_i^W=\operatorname{Cov}(\sigma_i,F\mid W),\qquad
        r_i(W)=u_i^W/u_i .
$$

本页概率、期望均用真实报告边际。令

$$
        \epsilon=\max_{i\in I}\sum_{j\in I}t_j g_{1\vee|i-j|}^2.
$$

存在只依赖模型与[相对稿 (1)](relative.md)参数的 $c,C,\epsilon_0>0$，使 $0<\epsilon\le\epsilon_0$、$v\ge1$ 时

$$
      \boxed{\quad
        \Pr\left(|\log r_i|> C(\sqrt\epsilon\,v+\epsilon v^2)\right)
                            \le C e^{-c v^2} .
      \quad}                                                       \tag{1}
$$

特别地，每个固定 $p\ge1$，取 $\epsilon$ 充分小，有

$$
        E(r_i^p+r_i^{-p})\le C_p,\qquad
        \|r_i-1\|_p\le C_p\sqrt\epsilon.                            \tag{2}
$$

常数不依赖 $F$、原始响应的下界、格宽、外部实场或报告数。若 $u_i$ 为零，则由相对稿整盒同时为零，真后验也同时为零。此时只使用不除以 $u_i$ 的等价估计。

若另有某个 $\omega>0,C_0<\infty$ 满足

$$
   \max_i\sum_{j\in I\cap Q_s(i)}t_jg_{1\vee|i-j|}^2
                       \le C_0\epsilon(s/R)^\omega
                           \qquad (1\le s\le R),                   \tag{3}
$$

则存在 $\zeta>0$，对任意固定 $p\ge1,\ 0<\theta<1/2$ 与充分小的 $\epsilon$ 有

$$
       \boxed{\qquad
       E\left[(\min_I r_i)^{-p}\right]\le C_p,
       \qquad
       \left\|\|r-1\|_{C^\zeta(I/R)}\right\|_p
                         \le C_{p,\theta}\epsilon^\theta .
       \qquad}                                                     \tag{4}
$$

这里 $\zeta$ 可依赖 $\theta,\omega$ 及原格参数。精度在三维整盒均为 $\epsilon'/(R^3g_R^2)$ 时有 $\epsilon\asymp\epsilon'$，可用 $\omega=3-2b$。在一张完整中心面片上用 $\epsilon'/(R^2g_R^2)$，其余为零，则可用 $\omega=2-2b$。这些由二幂求和直接得到。

## 真实观测的微分

先在有限宿主进行。用 $W^{(s)}_j=s\sqrt{t_j}\sigma_j+B_j(s)$，$0\le s\le1$，其中 $B_j$ 是独立标准布朗运动。给定至 $s$ 的观测，后验恰是原先验加实场 $\sqrt{t_j} W^{(s)}_j$，因为每枚自旋平方为一。记 $m_i,C_{ij},U_i,T_{ij}$ 为当前后验的均值、协方差、与 $F$ 的协方差、以及三阶累积量 $\kappa_3(\sigma_i,\sigma_j,F)$。用 $d\widehat B_j=dW^{(s)}_j-\sqrt{t_j}m_j ds$，有

$$
 d U_i=\sum_j\sqrt{t_j}T_{ij}\,d\widehat B_j
                       -\sum_j t_j C_{ij} U_j\,ds .                \tag{5}
$$

确实 $\widehat B$ 在观测资料下是连续鞅，二次协变为单位阵乘时间。任一后验均值也是鞅，用有限指数和的商求一阶导，鞅系数就是各站协方差乘 $\sqrt{t_j}$。对 $E[\sigma_i F\mid W^{(s)}]-m_i E[F\mid W^{(s)}]$ 使用乘积公式即得 (5)。该论证也允许仅新增某一子集的报告，其余已给定。

任意报告值下，正关联和[相对稿 (4)](relative.md)给出

$$
 U_i\ge0,\qquad 0\le C_{ij}\le C g_{ij}^2,\qquad
             |T_{ij}|\le C g_{ij}(U_i+U_j),
       \qquad g_{ij}=g_{1\vee|i-j|}.                                \tag{6}
$$

协方差上盖可将两点各投到间距小倍盒的壁，再用实场下的单点振幅。初值 $u_i$ 在 $I$ 上互相可比，以下择一为 $u_*$。

对 $p\ge2$ 应用 Itô 公式，(5) 漂移非正，且 $U_i^{p-2}U_j^2\le U_i^p+U_j^p$，故

$$
  \max_i E U_i(s)^p\le (\max_i u_i)^p
                            \exp(Cp^2 s\epsilon).                   \tag{7}
$$

这里先对每个坐标写积分式，再取最大值并用 Gronwall 即可。特别是固定 $p$ 时任意观测子表均有同一上盖。

有一项局部版本。若先揭示任意子表，随后再独立加入一份新报告，令 $U_i',U_i''$ 分别为前后响应，$e_i=\sum_{j\text{ 新增}}t_jg_{ij}^2$。对固定 $p\ge2$，取完整两阶段的期望，

$$
                \|U_i''-U_i'\|_p\le C_p\sqrt{e_i}\,u_* .             \tag{8}
$$

第二段中 (7) 可先对所有初值的 $p$ 阶矩取最大值，因为第一段的期望已包含在同一概率中。于是漂移按 Minkowski 至多 $C_p e_i u_*$。对第二段鞅 $M_i$，由 (6)–(7) 其二次变差速率的 $p/2$ 范数至多 $C_p e_i u_*^2$。对 $|M_i|^p$ 再用 Itô 公式并作 Hölder 比较得 $\sup_s\|M_i(s)\|_p^2\le C_p e_i u_*^2$，证得 (8)。这个步骤没有在给定第一段的任意数值后假定剩余响应仍可比。

## 正 Laplace 表示与对数半凸性

对标准高斯参考，真实报告密度为

$$
        L(w)=E\exp\left(\sum_j\sqrt{t_j}w_j\sigma_j-\tfrac12\sum_jt_j\right).
$$

$L(w)^2 u_i^w$ 是正测度的 Laplace 变换。为证，取两份独立先验 $\sigma,\tau$，在两份似然乘积下插入

$$
               \tfrac12(\sigma_i-\tau_i)(F(\sigma)-F(\tau)).
$$

给定逐站和 $\sigma+\tau$，似然乘积已知。两份不一致的站上，第一份符号是零场倍键铁磁，第二份为其相反数，原有实场全部消去。$F(\sigma)-F(\tau)$ 对这些第一份符号递增。若 $i$ 为一致站，插入为零，否则由零场翻号和正关联，其条件均值非负。这证明所述表示，因 $u_i>0$ 还保证 $u_i^w$ 处处严格正。

令 $D_t=\operatorname{diag}(\sqrt{t_j})$。按 (6) 有

$$
  0\preceq\nabla^2\log L=D_t C D_t\preceq C_1\epsilon I .
$$

只须在正精度坐标上用 $\sqrt{t_j}$ 为权的行和比较，零精度坐标无贡献。因而

$$
                \nabla^2 \log r_i(w)\succeq-2C_1\epsilon I .         \tag{9}
$$

真实报告的 Lebesgue 密度为常数乘 $e^{-V(w)}$，其中 $V=|w|^2/2-\log L$。当 $\epsilon$ 足够小时 $\tfrac12 I\preceq\nabla^2 V\preceq I$，无须估计 $L$ 在纯噪声下的二次矩。

## 从一块典型区域到下尾

先由 (8) 全表一次加入，及 $\partial_{w_j}U_i=\sqrt{t_j}T_{ij}$ 和 (6)–(7)，得

$$
         E|r_i-1|^2+E|\nabla r_i|^2\le C\epsilon.
$$

故概率至少 $3/4$ 的集合 $A$ 上有 $|r_i-1|+|\nabla r_i|\le C'\sqrt\epsilon$。缩小 $\epsilon_0$ 后，在 $A$ 上 $\log r_i\ge-C''\sqrt\epsilon$，$|\nabla\log r_i|\le C''\sqrt\epsilon$。从 $A$ 上一点用 (9) 作切平面下盖，得到

$$
       \log r_i(w)\ge-C\sqrt\epsilon(1+\operatorname{dist}(w,A))
                               -C\epsilon\operatorname{dist}(w,A)^2. \tag{10}
$$

这里用欧氏距离。记录所需的无维数浓度论证。对生成元 $\Delta-\nabla V\cdot\nabla$ 的扩散半群 $P_s$，同一布朗噪声下的两起点距离至多为原距乘 $e^{-s/2}$，由强凸性直接对距离平方求导。其平稳概率为 $e^{-V}$ 的归一，由分部积分可验，漂移全局 Lipschitz。故对一 Lipschitz 函数 $f$，$P_s f$ 的 Lipschitz 常数至多为 $e^{-s/2}$。沿从固定一点出发的扩散 $X_s$，$P_{T-s}f(X_s)$ 为鞅，二次变差至多 $2\int_0^T e^{-(T-s)}ds\le2$。用指数鞅得终值两侧尾至多 $2e^{-l^2/4}$，中心为 $P_T f(X_0)$。可先作有界光滑近似。与平稳起点同步耦合，送 $T$ 至无穷得平稳律下同样的界。用于 $f=\operatorname{dist}(\cdot,A)$，因 $f$ 有至少 $3/4$ 的零质量，均值有常数上盖。由 (10) 得到 (1) 所需下尾。

上尾可直接由 (7) 得到。更精确地，对所有 $p\ge2$，$\|r_i\|_p\le C\exp(Cp\epsilon)$，其中首个 $C$ 来自各初值可比。为去掉首个常数，用 (5) 的 $p$ 阶公式保持指定初值，写 $Y_i(s)=\|U_i(s)\|_p$。Hölder 给

$$
    (Y_i^2)'\le C p\sum_j t_jg_{ij}^2(Y_i^2+Y_j^2).
$$

由 (7) 代入右边积分，$Y_i(1)^2\le u_i^2+C(\max u_j)^2(e^{Cp\epsilon}-1)$。初值可比，故 $E r_i^p\le e^{C'p^2\epsilon}$。取 $p\asymp v/\sqrt\epsilon$ 用 Markov 不等式即得上尾。由 (1) 积分得 (2)，正次矩位移也直接由 (8) 得到。

## 同时控制所有点

假设 (3)。给 $i,j\in I$，令 $d=|i-j|/R$，先只揭示 $Q_s(i)$ 外的报告，$s/R$ 取 $d^{1/2}$ 附近的格尺度。若 $d$ 小，盒内保留原实场，按[相对稿 (2)](relative.md)在稍小固定倍盒上得

$$
           |U_i'-U_j'|\le C(dR/s)^\eta U_i'.
$$

外部报告只形成固定实场，完整先验的 (1) 在小盒上按本地单位仍有共同常数。用 (7) 取 $p$ 阶范数，再用 (8) 加回盒内报告。对 $j$ 所需的 $e_j$ 可用 $Q_{2s}(j)$ 的 (3)。由原始响应的同一相对模，

$$
       \|r_i-r_j\|_p\le C_p d^\delta,\qquad
                 \delta=\min(\eta/2,\omega/4)>0 .
$$

大 $d$ 直接用矩上盖。对任意 $0<\theta<1/2$，和 (8) 的 $C_p\sqrt\epsilon$ 取小，得 $\|r_i-r_j\|_p\le C_p\epsilon^\theta d^{(1-2\theta)\delta}$。在格盒各级二幂分割的非空小块中各选一枚代表，每个代表连向父代表及同层相邻块的代表。第 $l$ 级至多 $C2^{3l}$ 条边，边长至多 $C2^{-l}$。故只须先用足够大的矩阶 $q\ge p$，在每层用 $2^{3l/q}$ 乘单边的 $q$ 阶范数上盖最大边差，再乘 $2^{l\zeta}$ 求和，$0<\zeta<(1-2\theta)\delta-3/q$。沿父链及一条邻边望远镜，得 (4) 第二式。

最后对 $m\ge1$ 取网宽 $e^{-2m/\zeta}$，每个非空网盒保留一枚格站，共至多 $C e^{6m/\zeta}$ 枚。若 $\min r_i<e^{-m}$，则某个代表的 $r_i<2e^{-m}$，或者 $C^\zeta$ 范数超过 $c e^m$。后者用已证上盖取任意高阶矩。前者用 (1) 及并集界，至多 $C e^{6m/\zeta-cm/\epsilon}$，允许调整常数覆盖小 $m$。固定目标矩阶，先令 $\epsilon_0$ 足够小即可求和。可固定一枚 $\theta$ 如 $1/4$ 证明逆矩项，故其常数不随 (4) 第二式选择的 $\theta$ 变动。

各项在外钉极限及自由耗尽下传递。对有限格宽的外部柱函数和有限表，先验只用有限边际，报告密度和各报告条件均值都按有限和取极限。对零响应，$L(w)^2u_i^w$ 的正测度表示在 $w=0$ 处总质量为零，故处处为零。

## 适用边界与版本

这里的 $F$ 和外部实场在作报告前固定。上盖一致并不表示同一个报告事件能对任意事后选择的 $F$ 成立。对逐站精度较大的多档报告，也没有证明误差可无损地跨档累积。尚未由此得到 Comparator C。

参照的 t16v 整胞与临界稀疏稿 Git blob 前缀为 `609aa0ad497c` 和 `cf1b3b1d9fc7`，[相对稿](relative.md)的版本为 `1886acff82b5`。写作时 atlas 缓存 HEAD 为 `13cb212fef3ba73457bc43630912bda81df4bc9d`。
