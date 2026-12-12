# 终端半径判据的三分之二次方误差

`ising-01` · Lacia。候选。使用[终端判据 (1)–(5)](stopping.md)、[随机切分](cut.md)、[盒壁消息](message.md)、[给壁偶部 (2)](../rank/wall.md)及其上游。以下给出依赖 $\kappa$ 的显式幂次，使高首根和正质量的尺度选择可定量迭代。关键为切分时同时计入 $W$ 侧当前盒的磁荷，只有接近终端时才再付原始质量的 $\kappa^{-1}$ 倍。

## 结论

沿用[终端稿 (1)](stopping.md#局部半径判据)的场对、$g,\omega,\Theta$ 和全部假设。固定 $0<\kappa<1$，若 $F_W(f)\le1$，$f$ 几乎每点 $x$ 有半径 $r_x>0$ 使

$$
 \boxed{\qquad
      F_Z(f\mathbf1_{Q_{r_x}(x)})\le1-\kappa,\qquad
      \sup_{s\ge r_x} g(s) f(Q_s(x))\le d=c\kappa^{3/2},
 \qquad}                                                            \tag{1}
$$

则 $F_Z(f)<(1+c'\kappa)^{-1}$，并有[终端稿 (3)](stopping.md#局部半径判据)的子窗序，$\epsilon=c'\kappa$。$c,c'>0$ 只依赖 $\omega$、模型及共同二点比较常数。特别地，对[薄团粗化](../audit/coarse.md)那样的有限多团，若 $F_W(f)\le1$，$\max_i u_i/l_i\le1/16$（记号见终端稿），则

$$
        1-F_Z(f)\ \ge\
          c_1(1-\max_i F_Z(A_i))-C_1 b_*(\bar f)^{2/3}.
        \tag{2}
$$

事实上取 $\kappa=1-\max_i F_Z(A_i)>0$。若 $C b_*(\bar f)\le c\kappa^{3/2}$，按终端稿的几何比较及 (1) 即得。否则放大 $C_1$，右端非正。此处 $F_Z(f)\le F_W(f)$ 也可从 (1) 所用的首根前 $J$ 序和首根有严格极点直接得到。

## 用每盒的磁荷计费

假设 (1) 成立但结论失败。$a=1+c'\kappa,\ b=1-c'\kappa$，$c'$ 如[终端稿 (4)](stopping.md#选取第一枚接触子窗)固定得足够小。取该稿 (5) 的首次接触子窗 $h$。写

$$
   M=|h|,\quad q_C=J_W(b h\mathbf1_C),\quad Q=J_W(bh),\qquad
   q_{C,Z}=J_Z(a h\mathbf1_C)\le\Theta q_C,\quad
   \delta=d/\kappa .
$$

空窗贡献零。定义在任意可测集 $C$ 内的正测度

$$
          \mu_C(E)=\int_0^1 DJ_W(tb h\mathbf1_C)
                                    [b h\mathbf1_{C\cap E}]\,dt .
$$

由[非负系数](../../20261211-conformal-locality/choice/magnetic/delete.md)及首根前绝对收敛，

$$
       \mu_C(C)=q_C\le C_0\kappa^{-1} h(C),\qquad
       D\subset C\ \Longrightarrow\ \mu_D\le\mu_C|_D .
       \tag{3}
$$

固定 $h$ 时导数按方向的二点范数连续，故对递减到空的指示权收敛到零，$t$ 积分用取整盒方向的导数作上盖。由此有可数可加性及 $\mu_C\ll h$。各盒端点的可测性也由固定有界密度下的二点范数连续性得到。注意 (3) 的首项只给总质量上盖，未假设 $\mu_C\le C_0\kappa^{-1}h$ 逐点成立。

用[终端稿的 Lipschitz 半径](stopping.md#按局部半径停树) $R(x)$、相同的停树规则。记 $a_0,\eta,\gamma$ 为[切分稿](cut.md)定义壁距积分、可用切面及投影核的三个小指数。固定 $0<\sigma<\min(a_0,\eta-a_0,\gamma)$。切 $C$ 时给该盒指定权

$$
  d\nu_C(x)=d\mu_C(x)+
       \kappa^{-1}\mathbf1_C(x)(R(x)/r_C)^\sigma\,dh(x),\qquad
  b_C=g_C|\nu_C|,\qquad
  H_C=\int_C g(d_C(x))(r_C/d_C(x))^{a_0}\,d\nu_C(x).
$$

$d_C(x)$ 是壁距。只在该次切面上用 $\nu_C$ 作[切分稿 (1)](cut.md#树和估计)的费用测度。故条件位置密度仍至多 $C_0/r_C$。对任何 $D\preceq C$ 有 $\nu_D\le(r_C/r_D)^\sigma\nu_C|_D$。所有正质量节点上 $R(x)\le6r_C$ 对 $h$ 几乎每点成立，$g_C h(C)\lesssim d$，故 $\sup b_C\lesssim\delta$。

沿用切分稿的 $K$，则

$$
 \begin{aligned}
      & b_C\lesssim H_C\lesssim\delta,\qquad
          H_{C_1}+H_{C_2}\lesssim H_C,\qquad KH\lesssim H,\\
      & S=\mathbb E\sum_C g_C^2 q_C^3,\qquad
                  N=S+\delta^2 M/\kappa,\\
      & \mathbb E\sum_C
          \frac{(K^j H^3)_C+ H_C(K^j H^2)_C}{g_C}\lesssim_j N
                      \qquad(j\ge0\text{ 固定整数}).
 \end{aligned}                                                       \tag{4}
$$

隐含常数均与 $\kappa$ 无关。另置

$$
          L_D=\mathbf1_{\{D\text{ 为叶}\}}\,
             \kappa^{-1}\int_D
                 g(d_D(x))(r_D/d_D(x))^{a_0}\,dh(x).
$$

由 $r_D\le R(x)$ 在正质量叶成立及[终端稿 (7)](stopping.md#终端一次项的可和性)的同一随机壁证明，

$$
       L_D\le H_D,\qquad
              \mathbb E\sum_C(K^j L)_C/g_C\lesssim_j M/\kappa .
       \tag{5}
$$

## 证明加权树估计

对 (4) 第一行，用[继承壁](cut.md#继承壁)的原证明，把每个产生盒 $E$ 的壁对后代 $D$ 的幂 $\eta-a_0$ 换成 $\eta-a_0-\sigma>0$。在固定盒 $C$ 下，来自 $C$ 自身旧外壁的贡献沿每点的链求和，以指数 $a_0-\sigma>0$ 几何衰减。新壁贡献按产生处归并后，只需控制 $\sum_{E\preceq C}K(C,E)b_E$。将 $\nu_E$ 换为 $(r_C/r_E)^\sigma \nu_C|_E$，沿含 $x$ 的链求和

$$
 \sum_E g(s_E)(r_E/s_E)^\gamma (r_C/r_E)^\sigma
               \lesssim g(d_C(x))(r_C/d_C(x))^\sigma,\qquad
                   s_E=r_E+d(E,\partial C).
$$

用 $s_E\asymp r_E+d_C(x)$，小尺度的指数为 $\gamma-\sigma>0$。积分得第一行。

现证最后一行。先处理 $(K^j b^3)_C$。链 $C=C_0\succeq\cdots\succeq C_j=D$ 的末权是 $b_D^3/g_D$。其中附加项 $\kappa^{-1}g_D\int_D (R/r_D)^\sigma dh$ 的立方除以 $g_D$ 由

$$
               C\delta^2\kappa^{-1}
                           \int_D(R(x)/r_D)^\sigma\,dh(x)
$$

上盖。按[随机壁乘积 (7)–(8)](cut.md#随机壁的乘积估计)固定 $x$，在所有上方尺度求和只有固定费用。末尺度 $r_D\ge R(x)/6$，由正幂 $\sigma$ 求和，得 $C_j\delta^2 M/\kappa$。

对 $g_D^2 q_D^3$ 的部分，需注意 $q_D$ 随树变化。取每个二幂 $s$ 的一套边长 $s$ 的确定立方网格。每个格 $A$ 记同心三倍格 $P_A$，只保留 $P_A$ 中有点 $x$ 满足 $R(x)\le 6s$ 的格。置

$$
          S_0=\sum_{s,A} g(s)^2 q_{P_A}^3 .
$$

只用 $s$ 不超过根最长边二倍的层。对 $r_D\le s<2r_D$，有

$$
        q_D^3=\int_D q_D^2 d\mu_D
            \le \sum_{A\text{ 保留}}\int_{D\cap A}
                                      q_{P_A}^2\,d\mu_{P_A}.
$$

因为 $A$ 碰 $D$ 即有 $D\subset P_A$，用 (3)。固定 $s,A$ 时右侧积分权与随机树无关。故再用切分稿的同一随机壁乘积估计，先沿积分点上方各尺度求和，得到这部分至多 $C_j S_0$。

反向 $S_0\lesssim S$。固定保留格 $A$，若 $q_{P_A}>0$，在其与 $h$ 的支撑交内取一个固定点 $x$，$R(x)\le9s$。沿含 $x$ 的盒链到首次进入边长至多 $B s$ 的节点，$B$ 为充分大绝对常数。进入前不会停树，因为 $R(x)\le9s$，若所在节点停树则其边长至多 $R(x)$。每刀碰 $P_A$ 的条件概率至多 $C s/r_C$，总计 $O(1/B)$。因此概率至少二分之一时有 $r_C\asymp_B s$ 的节点包含 $P_A$ 的整份 $h$ 质量。若根已经够小直接取根。按 (3) 有 $q_C\ge q_{P_A}$。每一给定节点可为固定个尺度及每层固定个格提供此见证，故求和取期望即证。

最后从 $b^3$ 换为 $H^3$，照[切分稿末段](cut.md#从盒质量换回壁积分)按原生成壁收链，幂次只需 $3(\eta-a_0-\sigma)>0$。确切地，深于产生处 $E$ 的尾链全收成 $E$，核用 $K(C,D)\lesssim K(C,E)$ 于跨越 $E$ 的一步，之后各核均有固定上盖。固定深度差时尾链选法只有多项式多个，同代各后代的壁积分立方和由 $C b_E^3$ 乘上述几何衰减上盖。由已证的全部较短链上盖得到 (4) 的 $K^j H^3$ 项。再由 $K^jH\lesssim_j H$ 和 Cauchy 得 $H_C(K^j H^2)_C$ 的上盖。

## 只对偶部使用一次范数

记 $R_C^*=(KH^2)_C$。按[终端稿的叶消息](stopping.md#叶消息与组内误差)取 $U=Z,W$，沿用该稿的消息、增量和格极限约定。$\delta$ 充分小时有

$$
 \begin{aligned}
    &\|o_C\|_\infty+\|e_C\|_\infty\lesssim H_C,\qquad
                            \|e_C\|_1\lesssim R_C^*,\\
    &\|I_C^o\|_\infty+\|I_C^e\|_\infty\lesssim H_C^2,\qquad
                  \|I_C^o\|_1\lesssim H_C R_C^*
                                  \quad (C\text{ 非叶}).
 \end{aligned}                                                       \tag{6}
$$

叶有 $Z,W$ 两侧首根余量至少 $c_0\kappa$。用[给壁偶部 (2)](../rank/wall.md#有限图)分别给出两种一致范数之和至多 $C L_D$、偶部一次范数至多 $C L_D^2$。这是此处在终端上使用一次范数改进的地方。对固定 $C$ 的远端主项，由 (3) 及 $q_{D,Z}\le\Theta q_D$，按[盒壁消息 (4)](message.md#逐点合并)用 $\Theta\mu_C$ 在各个 $D\preceq C$ 内自下向上支付相应的增量。因为 $q_D\le\mu_C(D)$，此预算足够。格上固定有限树比较可留固定倍余量。

于是如终端稿 (8) 对一致范数归纳，非叶增量均为 $O(H_C^2)$，$KH^2\lesssim\delta H$ 支付余项，得 (6) 的一致范数上盖。对居中偶函数 $V$，若只读 $D$ 及其壁，另有 $\|\mathcal P_C V\|_1\lesssim K(C,D)\|V\|_1$。远壁用[有号投影 (2)](../../20261211-tangent-uniqueness/higher/signed.md)，近壁用条件期望收缩。故叶的偶部及非叶的偶增量投影相加，得到 $\|e_C\|_1\lesssim R_C^*$。再在奇增量中每项让奇部付一致范数、偶部付一次范数，得最后一式。此处也用了 $K(C,C_i)\gtrsim1$ 和 $R_C^*\ge H_C^2$。

沿用[终端稿 (9)](stopping.md#叶消息与组内误差)的分组及代理窗，但置 $d_C^e=\|e_C-u_C\|_1$，$d_C^o$ 仍取一致范数。对所有在父合并中使用的儿子 $C$，

$$
 \begin{aligned}
   E_u d_C^o&\lesssim \zeta_m H_C+(K L)_C,\qquad
                                  \zeta_m=1/m+C_m\delta,\\
   E_u d_C^e&\lesssim \zeta_m(K^2 H^2)_C+\delta(K^2 L)_C.
 \end{aligned}                                                       \tag{7}
$$

代理消息满足[盒壁稿 (7)](message.md#在一组后代上改用线性与二次项)的同型上盖。底盒的 $q_{D,U}\le\Theta q_D$ 由 (3) 付给 $\Theta\mu_C$ 的对应部分，故线性消息由 $C H_C$ 控制，二次消息用 $K H^2$。终端叶自身的代理消息则分别由 $C L_D,C L_D^2$ 控制，因为 $g_D q_D\lesssim g_D h(D)/\kappa\lesssim L_D$。

奇差证明与终端稿相同。偶差的底盒费用为非叶底盒的 $R_D^*$ 及终端叶的 $L_D^2$，按偏移平均后由 $(K^2H^2)_C/m+C\delta(KL)_C$ 控制。非叶 $D$ 的偶增量差只用一次范数，至多

$$
          C'\big[H_D(d_{D_1}^o+d_{D_2}^o)+\delta R_D^*\big].
$$

其中 $e_{D_1}e_{D_2}$ 用一致范数乘一次范数，分母余项用 (6)。向上用偶部投影估计，再用 (7) 第一行，即得第二行。

比较真实三次增量和代理三次增量。远端读数对父盒内部的居中函数由一次范数乘 $C/g_C$ 上盖，仍用有号投影。故

$$
      g_C|p_{C,U}-p_{C,U}^0|
        \lesssim H_C\sum_i d_{C_i}^e+R_C^*\sum_i d_{C_i}^o
                                           +\delta H_C R_C^* .
$$

事实上 $k_C+E[l_{C_1}l_{C_2}]$ 只需 $C H_C(\sum_i d_{C_i}^o+R_C^*)$，再乘一枚奇消息。分母改动用 $H_C^2\|I_C^o\|_1$。代入 (7)，$H_C\lesssim\delta$ 及 $R_C^*\lesssim\delta^2$，经 (4)–(5) 求和，得

$$
   \boxed{\qquad
       \mathbb E\sum_{C\text{ 非叶}} |p_{C,U}-p_{C,U}^0|
                 \le C_2\zeta_m N+C_3\delta^2 M/\kappa .
   \qquad}                                                         \tag{8}
$$

## 用组顶三次项支付局部磁荷的三次和

令 $A$ 为所有组顶端的 $W$ 侧代理三次项总和的期望。则

$$
           S\le C_4 A+C_5(m+1)\delta^2 Q .
           \tag{9}
$$

在一组内部，对非底盒 $C$ 写 $s_C$ 为本组中 $C$ 下方各底盒 $D$ 的 $q_D$ 之和。代理窗给 $C$ 的质量就是 $s_C$。由[三次核的直径下盖](../rank/cubic.md#三点核的两项输入)和相同三点的祖先权几何和，$\sum_C g_C^2 s_C^3$ 由组顶 $T_W(v_{\rm top,W})$ 的固定倍上盖。另一方面 $g_C q_C\lesssim\delta$，故

$$
              g_C^2(q_C^3-s_C^3)\le C\delta^2(q_C-s_C).
$$

$q_C-s_C$ 恰是这组在 $C$ 及其后代上的 $W$ 侧真实合并增量之和。每项最多被 $m$ 个祖先计入，全树这些增量之和至多 $Q$。最后终端叶的三次和至多 $C\delta^2\sum_D q_D\le C\delta^2 Q$。得 (9)。

由 (5) 的接触关系（[终端稿](stopping.md#选取第一枚接触子窗)的编号），每组顶端有 $T_Z(v_{\rm top,Z})\le(1-\omega)\Theta^3 T_W(v_{\rm top,W})$。故在 $\Theta J_W-J_Z$ 的总差中可保留 $c_2 A$，$c_2=\Theta-(1-\omega)\Theta^3>0$。全部组底盒自身费的期望由 $C S/m+C\delta^2 Q$ 支付。令 $P$ 为终端叶的 $q_D$ 之和的期望。终端叶的真实磁荷贡献至少 $(\Theta-\Theta_0)P$，$P\ge b M$。由 (8) 及仅在 $W$ 侧再作一次望远镜，得到

$$
 \begin{aligned}
      0&\ge c_3(P+A)-C_6\zeta_m S-C_7\delta^2(Q+M/\kappa),\\
      Q&\le P+A+C_6\zeta_m S+C_7\delta^2 M/\kappa .
 \end{aligned}                                                       \tag{10}
$$

此处可要求 $\zeta_m\le1$，$c_3>0$ 固定。因为 $d=c\kappa^{3/2}$，有 $\delta^2/\kappa=c^2$。先固定 $m$ 使 (9) 代入 (10) 后所有 $1/m$ 费用至多 $c_3(P+A)/8$。再取 $c$ 充分小，使 $\delta\le c$，其余 $C_m\delta$、$(m+1)\delta^2$ 及 $c^2$ 的费用足够小。第二行先给 $Q\le 2(P+A)$，第一行即矛盾，证得 (1)。

## 推论及限制

固定 $F_W(f)\le1$，若 $1-F_Z(f)<c_4\kappa$，可在[终端稿 (11)](stopping.md#尚存的尺度问题)取 $d(\kappa)=c\kappa^{3/2}$。此时有一球同时满足

$$
         F_Z(f\mathbf1_{Q_s(x)})\ge1-\kappa,\qquad
                      g(s)f(Q_s(x))>c\kappa^{3/2}.
$$

亦可把 (1) 写成条件误差 $O(d^{2/3})$。该尺度选择仍允许首根逼近一时归一质量趋零，且大球的高首根可能全部来自一枚更小的球。尚未从统一同窗三次间隙推出一般窗的首根统一间隙。
