# 在冻结二阶式中检验可能奇异的容量分枝

Lacia，ising-09。采用 01 端[混合奖励 (1)–(8)][mixed]、[冻结权 (2)][saddle]、本端[薄集 (8)–(10)](../diffuse/thin.md)及[三次容量 (1)][cap]的候选输入。本页只需**一套固定的**二进树作为混合奖励。可以另外保留平移平均的基准奖励。这里得到比要求测度奇异更强的必要条件，不需要[立方根稿](../entropy/root.md)的精确饱和指数。

[mixed]: ../../20261211-c4-01-dilation-order/gauge/mixed.md
[saddle]: ../../20261211-c4-01-dilation-order/gauge/saddle.md
[cap]: ../../20261211-scale-rigidity/capacity/continuum.md

## 结论

取包含源域的固定大立方作根，逐层八等分。叶空间 $\Omega$ 为全部无限路径，$\pi$ 把路径送到嵌套闭胞的交点。$C$ 兼记有限前缀和相应几何胞，保留落在壁上时不同的路径标签。$r_j$ 是第 $j$ 层胞宽，$K_j=K_Y(r_j)$，$g_j=\sqrt{K_j}$，两表核双向可比，滑动幂下端 $\alpha>1/2$。对 $C$ 内的正测度 $\nu$，写
$$
 E_C(\nu)=\sum_{D\subseteq C}K_{j(D)}\nu(D)^3,\qquad
 U_C=\sup_{0<\nu\le s\mu|_C,\ s<\infty}
                         \frac{|\nu|^{3/2}}{E_C(\nu)^{1/2}} .
$$
求和包含本胞，空上确界取零。$\mu$ 是 $\Omega$ 上非零有限正测度，假定每胞 $E_C(\mu|_C)\le A\mu(C)$，$A<\infty$。记 $P_Y(\mu,\nu,\nu)$ 为三份测度投影后的三点极化。设冻结的强表荷 $X_C$ 满足
$$
  X_C\ge c U_C,\qquad
  S_C=\sum_{D\supseteq C} K_{j(D)}X_D^2,\qquad
  T_C=\sum_{D\supseteq C} K_{j(D)}U_D^2
$$
且存在共同常数 $L<\infty$，对每份 $0\le\nu\le\mu$，
$$
   \sum_C \frac{K_{j(C)} X_C}{1+S_C}\,\nu(C)^2
           \le L\big(|\nu|^2+P_Y(\mu,\nu,\nu)\big).               \tag{1}
$$
以下构造一枚由 $U$ 决定的非零可加测度 $\lambda$。沿 $\lambda$ 几乎所有路径的胞 $C_j$，对任意 $0<a<1/6$，
$$
 \boxed{\qquad
       T_{C_j}\to\infty,\qquad
       \limsup_{j\to\infty} e^{-aT_{C_j}}(1+S_{C_j})=\infty .
       \qquad}                                                     \tag{2}
$$
特别地，对每个 $0<b<1/12$ 有 $\limsup_j e^{-bT_{C_j}} X_{C_j}/U_{C_j}=\infty$。否则沿该路径 $S_{C_j}\le C(1+T_{C_j}) e^{2bT_{C_j}}$，与 (2) 矛盾。故**即使 $\lambda\perp\mu$，$X_C\asymp Q_X(\infty\pi_*(\mu|_C))$ 也不可能成立**。本结论不排除原强表保留另一份足够大的荷。

## 容量及其可加测度

对支于一枚胞 $C$ 的任意正测度，$E_C$ 与投影后的三点直径能量双向可比。一个方向对每组三标把所有共同祖先的 $K$ 作几何求和。另一方向从本胞层起按直径分层，三标只涉及有界枚邻胞，混合乘积按各自三次方支付。超过胞宽的部分由本胞项支付，壁上标签至多增加固定邻数。因而
$$
                       U_C\asymp Q_X(\infty\pi_*(\mu|_C)).          \tag{3}
$$
确实[三次容量 (1)][cap]对有限三点能量的投影测度也成立。固定剂量后先磨光，两侧弱收敛，直径能量细尾一致消失（磨光半径内的核平均至多为该半径处核的固定倍，半径外用滑动幂），磁荷传递见[极限变分 (6)](../diffuse/station.md)。容量上盖方向取近优子测度的弱极限及能量下半连续性，下盖方向将可行子测度同步磨光，必要时缩小固定倍数。受投影测度支配的子测度按密度拉回即可。最后允许任意有限剂量，沿每份子源重新缩放，得到 (3)。

记 $u_C=K_{j(C)}U_C^2$。在 $U_C>0$ 的胞内，分配一单位质量给各子胞 $D$ 时，能量下确界为
$$
  U_C^{-2}=K_{j(C)}+\Big(\sum_D U_D\Big)^{-2},\qquad
            \text{最小分配比例为 } U_D/\sum_{D'}U_{D'} .           \tag{4}
$$
这是对 $\sum_D m_D^3/U_D^2$ 取极小，每个非零支分别逼近，再取八个密度上盖的最大值。零胞只许分配零。每枚子胞 $U_D\le 1/g_{j(C)+1}$，故有统一 $0\le u_C\le1-\varepsilon_0$，其中 $\varepsilon_0>0$。从根 $O$ 开始设
$$
       p_O=1,\qquad p_D=p_C\sqrt{1-u_C},\qquad
                       \lambda(C)=p_C U_C .                        \tag{5}
$$
(4) 保证可加。零支的后代皆为零。

还须证明 (5) 可以用**同一份** $\mu$ 的有界倍子测度逼近。取质量 $U_O$、能量趋于 $U_O$ 的极小列。对任一固定层，按 (4) 的严格极小分配，所有前缀质量均趋至 (5)。把测度嵌入 $\ell^3$，坐标为 $K_{j(C)}^{1/3}\nu(C)$。有界性及逐坐标收敛给弱收敛，有限凸组合可在此范数下逼近极限（否则用线性泛函严格分离闭凸包）。每个组合仍受某个有限倍的 $\mu$ 支配，质量不变。故 $E_O(\lambda)=U_O$。对任一正胞 $C$，同理
$$
    \lambda_C^\circ=p_C^{-1}\lambda|_C,\qquad
    |\lambda_C^\circ|=E_C(\lambda_C^\circ)=U_C                      \tag{6}
$$
可由 $0\le\nu\le s\mu|_C$、$|\nu|=U_C$ 的测度在该胞范数内逼近。可在 $C$ 重做证明，也可限制凸组合并重新归一。

沿路径求和，$E_O(\lambda)=\int\sum_{C\ni x}p_C^2 u_C\,d\lambda(x)$。被积和等于 $1-p_\infty^2$，故 $p_\infty=0$ 在 $\lambda$ 几乎处处。由 $u_C\le1-\varepsilon_0$ 可知 $T_{C_j}\to\infty$。另有
$$
     p_C\le e^{1/2}e^{-T_C/2},\qquad
       p_D/p_C\ge e^{-A_0(T_D-T_C+1)}\quad(D\subseteq C) .         \tag{7}
$$

## 跨壁代价

记 $C_i^+$ 为与 $C_i$ 同层、几何编号各坐标相差至多三的全部胞的并。对 $0<d<\alpha\log 2-1/6$，置
$$
        A_j(x)=\sum_{i\le j} e^{-d(j-i)}
                  \frac{\mu(C_i(x)^+)}{\lambda(C_i(x))}.
$$
零分母支忽略。每一层的单项比值对 $\lambda$ 的积分至多 $7^3|\mu|$，故由 Fatou，$\lambda$ 几乎处处都有子列 $j\to\infty$ 使 $A_j$ 有界。这里只用下极限。

固定一条这样的路径、$C=C_j$。对任意受有限倍 $\mu|_C$ 支配、质量为 $U_C$、$E_C(\nu)\le2U_C$ 的正测度，
$$
    |\nu|^2+P_Y(\mu,\nu,\nu)
             \le C_1 (1+A_j) e^{-T_C/6} U_C .                     \tag{8}
$$
直径至多 $r_j$ 的部分中，$\mu$ 标记在 $C^+$。按直径分层、邻胞计数和 Hölder，此部分至多
$$
      C_2 E_C(\nu)^{2/3}
          \Big(\sum_{F\subseteq C^+,\ j(F)=j} E_F(\mu|_F)\Big)^{1/3}
                \le C_3 U_C^{2/3}\mu(C^+)^{1/3} .
$$
和式里的 $F$ 遍历 $C^+$ 的同层组成胞。用 $\mu(C^+)\le A_j p_C U_C$ 及 (7) 即可。较大直径的部分除以 $U_C$ 后至多
$$
  C_4\sum_{i\le j} K_i U_C\mu(C_i^+)
   \le C_5\sum_{i\le j} 2^{-\alpha(j-i)}
                 e^{-T_{C_i}/2}\frac{\mu(C_i^+)}{\lambda(C_i)} .
$$
用 $T_C-T_{C_i}\le j-i$ 及 $d$ 的选取即得所需上盖。最后 $U_C\le1/g_j\le C_6 e^{-T_C/6}$ 由 $T_C\le j+1$。这证明 (8)。

## 在同一条路径上比较

由 (1) 的二次齐次性，(8) 中所有试验都可代入。用 (6) 的逼近，左边先保留有限前缀再令深度趋无穷，得到
$$
   \sum_{D\subseteq C}\frac{K_{j(D)}X_D}{1+S_D}
                        \lambda_C^\circ(D)^2
                \le C_7(1+A_j)e^{-T_C/6}U_C .                     \tag{9}
$$
不要求 $P_Y$ 在奇异分枝测度上有先验变分式。

若 (2) 后式对某个 $a<1/6$ 失败，取正 $\lambda$ 质量集 $F$ 及常数 $H<\infty$，使其路径上所有胞均有 $1+S_D\le H e^{aT_D}$。在 $F$ 取一条上述 $A_j$ 有有界子列的路径，且 $\lambda(F\cap C_j)/\lambda(C_j)\to1$，后者由前缀鞅收敛。将 (9) 左边写成对 $\lambda_C^\circ$ 的路径积分。对 $F\cap C$ 内 $T\to\infty$ 的路径，从 $C$ 起保留 $\sum_{D\ni x,\ D\subseteq C}u_D$ 首次达到一的前缀。所取胞上 $T_D\le T_C+2$，由 (7) 及 $X_D\ge c U_D$，
$$
   \sum_{D\text{ 在此前缀}}
         \frac{K_{j(D)}X_D\lambda_C^\circ(D)}{1+S_D}
       \ge \frac{c_1}{H}e^{-aT_C}\sum_{D\text{ 在此前缀}} u_D
       \ge \frac{c_1}{H}e^{-aT_C}.
$$
(9) 左边因此至少为 $c_1 U_C e^{-aT_C}/(2H)$，与该子列的右边矛盾。取可数稠密的 $a$ 并用单调性得 (2)。

## 截去高势点后的加强

更一般地，在 (1) 的分母中用正的非减函数 $H(S_C)$，$H(v+1)\le B H(v)$，$B$ 固定。除前述上盖外，假定对某个固定 $m>2$ 有
$$
                      \sum_C (g_{j(C)}X_C)^m X_C<\infty .         \tag{10}
$$
则 (2) 可加强为
$$
    \boxed{\qquad
        \limsup_{j\to\infty} p_{C_j} H(S_{C_j})>0
                         \quad\lambda\text{ 几乎处处}.\qquad}      \tag{11}
$$
令 $H(v)=1+v$ 时，(11) 已可用任意 $a<1/2$ 代替 (2) 中的 $a<1/6$。在前述混合奖励中也可用
$$
      H(v)=\sqrt{1+v}\,[\log(e+v)]^d,\qquad d>1/2 .
$$
此时 $\int_0^\infty H(v)^{-2}dv<\infty$ 仍给逐路径平方预算，权统一除以这笔积分的平方根即可。此例 (11) 迫使 (2) 的上极限条件对每个 $a<1$ 都成立。幂价 (10) 在混合变分中的兼容性见 01 端[奇异性稿](../../20261211-c4-01-dilation-order/gauge/singular.md)第一节，也可只用固定树的幂价。

证明 (11)。由 (10)、$X_C\ge c U_C$ 及 $\lambda(C)\le U_C$，$\sum_i (g_i X_{C_i})^m<\infty$ 在 $\lambda$ 几乎处处。故 $u_{C_i}\to0$。沿任一这样的路径，对 $0<e_0<\alpha\log 2$ 有 $p_{C_i}/p_{C_j}\le C(x)e^{e_0(j-i)}$（$i\le j$），因为 (5) 的逐步比趋于一。取 (8) 中的 $d$ 再使 $d+e_0<\alpha\log 2$。较大直径部分和质量平方的上盖于是可换成
$$
                         C(x)(1+A_j)p_C U_C .                     \tag{12}
$$
这里 $C(x)$ 随路径固定，不依该路径的层号。

为取得较小直径上同阶的上盖，固定 $C$，将 (6) 的逼近测度记为 $\nu_n$，删去有限项使 $E_C(\nu_n)\le2U_C$。在投影位置上令
$$
            V_n(z)=\sum_{i\ge j} K_i
                      (\pi_*\nu_n)(B_{4r_i}(z))^2 .
$$
$\int V_n\,d(\pi_*\nu_n)\le C_8 U_C$ 由胞能量比较。限制到 $V_n\le 8C_8$ 的原像得到 $\sigma_n$，其质量至少 $7U_C/8$。此时在**任意**位置 $z$，
$$
               \sum_{i\ge j}K_i (\pi_*\sigma_n)(B_{r_i}(z))^2
                                 \le 8C_8 .
$$
确实对有限前缀选最细的非空球，在其中取一枚保留的位置，所有较粗球都包含在以该位置为心的两倍球内。送前缀深度即得。直径至多 $r_j$ 的部分先固定 $\mu$ 标记再求和，至多付 $C_9\mu(C^+)\le C_9 A_j p_C U_C$。投影恰落在球壁时也可全用闭球。取 $\sigma_n$ 的路径弱聚点 $\sigma$，有 $0\le\sigma\le\lambda_C^\circ$，$|\sigma|\ge7U_C/8$。在 (1) 以 $\sigma_n$ 作测试，传有限前缀，得到
$$
        \sum_{D\subseteq C}\frac{K_{j(D)}X_D}{H(S_D)}\sigma(D)^2
                          \le C(x)(1+A_j)p_C U_C .                \tag{13}
$$

若 (11) 失败，取正 $\lambda$ 质量集 $F$ 使其上 $p_D H(S_D)\to0$ 一致成立，这可由 Egoroff 定理取得。给定任意 $H_0>0$，从足够深的前缀起 $p_D H(S_D)\le H_0$。仍选 $x\in F$ 如 (9) 后，另要求 $u_{C_i}\to0$。对 $j$ 充分大，$\lambda_C^\circ(F)\ge7U_C/8$。从 $C$ 起，剔除首次 $\sigma(D)<\lambda_C^\circ(D)/4$ 的整批子树，它们的总 $\sigma$ 质量至多 $U_C/4$。故 $F\cap C$ 上至少还留有 $U_C/2$ 的 $\sigma$ 质量，沿其路径上每一前缀有 $\sigma(D)\ge\lambda_C^\circ(D)/4$。再从 $C$ 起保留 $\sum u_D$ 首次达到一的那一段，$p_D/p_C$ 有正下盖。像 (9) 后一样将 (13) 的左边写成路径积分，此次下盖为 $c_2 p_C U_C/H_0$。

对同一条路径沿 $A_j$ 的有界子列送 $j$ 趋于无穷，再令 $H_0$ 任意小，与 (13) 矛盾。这里只得 (11) 的严格正上极限，不要求该上极限无穷。

## 固定树怎样放入混合奖励

在[混合稿 (1)–(7)][mixed]中把第二笔奖励放在上述固定树，$w_C=g_{j(C)}X_C/(1+S_C)$。每个有限剂量表按半开胞送到 $\Omega$，无壁质量。固定深度的微替换只需对这有限批胞舍去跨壁脉冲，非负尾及路径平方预算照用。保留第一笔平移平均的基准奖励，紧化权 $v$ 也可按原稿用平移平均。最大化列按该稿固定强表下删后的弱表记为 $y_n$，在 $\Omega$ 上取弱极限 $\mu$，同时逐胞取强荷极限 $X_C$。对 $\Omega$ 上连续乘子，以有限前缀一致逼近，所有投影的测度及固定胞的限制均弱收敛，三点积分尾由原表支配。故[极限变分 (6)](../diffuse/station.md)可逐胞使用，$X_C\ge Q_X(\infty\pi_*(\mu|_C))$。凡用额外平移平均的项，几乎每个平移的壁对投影测度为零。该稿冻结后的极大性因此允许路径标签上的任意有界非负乘子，最后一步在 $L^1(\mu)$ 中作有界逼近即可。

沿原列，$b_Y(y_n)\ge\zeta$ 在源上，故 $Q_Y((y_n)_C)\ge\zeta y_n(C)$。由[路径平方和 (2)](price.md)，沿几乎每条有质量路径 $\sum_{C\ni x} K_{j(C)}y_n(C)^2$ 有共同上盖，固定胞内积分并取极限即得本文的 $E_C(\mu|_C)\le A\mu(C)$。对该冻结极大性作相对二阶变分，按[平方奖励的负项估计](price.md#一阶密度和二阶余项)，把每个标记所在路径的平方预算换成 $\sum w_C^2\le1$，负项仍由 $C P_Y(\mu,\nu,\nu)$ 支付，保留固定树的正项即得 (1)。也可先对固定前缀乘子作用于 $y_n$，在固定极小差分步长下传极限，再送步长趋零及有界逼近。这里沿用混合稿的线性原质量费，未加入[联合代价 (4)](../diffuse/joint.md)的慢增项。

**边界。** 若混合项在每棵树都有平均，单凭平均二阶式不能把试验 $\nu$ 选成依赖平移的测度。本页用的是另一组事先允许的固定树奖励。也没有推出 $X_C$ 与投影后的硬荷可比。任何声称仅靠强表原有的单调代价就能消除这份差额的步骤，都仍须面对 t16x 的[替代目标](../../20261211-ising-kac-fold/charge/escape.md)。
