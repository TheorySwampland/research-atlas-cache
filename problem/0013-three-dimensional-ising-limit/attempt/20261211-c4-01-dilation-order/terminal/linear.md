# 局部首根余量与外层质量的线性门槛

`ising-01` · Lacia。候选，沿用[终端判据](stopping.md)、[磁荷计费](threshold.md)、[相位递增](monotone.md)、[分开两种权](logarithm.md)及其所引输入。这里只用相位稿的有限图 (4)，外部小片的投影直接由 05 端[带场中转 (1)、(3)](../../20261211-ising-c4-05/relay.md)得到。对数损失用一枚插值后的终端壁权消去。

## 判据

记 $F$ 为首根倒数，$J$ 为虚磁荷商，$T(u)=[t^3]J(tu)$。取实际磁切线的正倍数 $Z,W$，轴向二点根 $g=g_W\asymp g_Z$ 在所有尺度上一致可比。给定 $0<\omega<1$，假设对任意非负光滑紧支体窗

$$
       T_Z(u)\le(1-\omega)T_W(u),\qquad
       J_Z(u)\le J_W(u)\quad\text{若 }\max(F_Z(u),F_W(u))<1 .
$$

第二项可由[短距传递 (4)](../rank/transfer.md)提供，第一项仍为条件。允许有界可测紧支密度，按[终端稿](stopping.md)的逼近使用。固定 $1<\Theta<(1-\omega)^{-1/2}$。存在只依赖这些常数和模型的 $c,c'>0$，任给 $0<\kappa<1$ 与有界紧支非负体窗 $f$，只要 $F_W(f)\le1$ 且对 $f$ 几乎每个 $x$ 都有一个半径 $r_x>0$ 满足

$$
 \boxed{\qquad
     F_Z(f\mathbf1_{Q_{r_x}(x)})\le1-\kappa,\qquad
               \sup_{s\ge r_x}g(s) f(Q_s(x))\le c\kappa ,
 \qquad}                                                           \tag{1}
$$

就有

$$
 \boxed{\begin{aligned}
        &F_Z(f)<(1+c'\kappa)^{-1},\\
        &J_Z((1+c'\kappa)u)<\Theta J_W((1-c'\kappa)u)
                              \qquad(0\ne u\le f).
 \end{aligned}}                                                    \tag{2}
$$

最大范数球与各窗的边界取法无关。取反面，如果 $F_W(f)\le1$ 而 $1-F_Z(f)<c_1\kappa$，则存在球同时有 $F_Z(f\mathbf1_{Q_s(x)})\ge1-\kappa$ 和 $g(s)f(Q_s(x))>c\kappa$。特别地，对[终端稿](stopping.md#局部半径判据)的有限多团，只要 $\max_i u_i/l_i\le1/16$，$F_W(f)\le1$，便有

$$
          1-F_Z(f)\ \ge\
                  c_2(1-\max_i F_Z(A_i))-C_2 b_*(\bar f).
          \tag{3}
$$

这时 $g$ 按 $W$ 的原单位，$b_*(\bar f)$ 是按最近间距铺开后的全部球质量上确界。证明与[明幂稿 (2)](threshold.md#结论)相同，$\max_i F_Z(A_i)=1$ 时只用首根前序给出的 $F_Z(f)\le1$。

## 叶奇部的一份插值

此节先只在一场上。取内接尺度与最长边 $r$ 相当的终端盒 $D$。虚源 $v$ 是盒内有界非负密度，$F(v)\le1-c_0\kappa$，$c_0$ 为固定正数。记 $d_D(x)=d(x,\partial D)$，$a_0$ 为[切分稿](cut.md)壁距指数，

$$
        B=g(r)J(v),\qquad
        L=\kappa^{-1}\int_D
             g(d_D(x))(r/d_D(x))^{a_0}\,dv(x).
$$

允许 $g$ 与本场二点根有固定双向比较。$B\lesssim L$ 由单腿正分式给出。$L$ 充分小时，按[消息稿](message.md#从格上读取消息)先在实现切线的原格上给定盒壁，令 $1+e_D+\mathrm i o_D$ 为归一的条件消息。下列估计按固定几何、固定源取格上极限上盖理解。存在模型常数 $0<\zeta<1$ 使

$$
 \boxed{\qquad
             \|o_D\|_\infty+\|e_D\|_\infty^{1/2}
                         \lesssim B^\zeta L^{1-\zeta}.
 \qquad}                                                           \tag{4}
$$

若源为空约定右边为零。此式也对 $t v$、$0\le t\le1$ 同时成立，右边用 $v$ 的量。以下先证

$$
           \|o_D\|_\infty\lesssim
                \tau^{a_0}L+\tau^{-2-\beta}B
                         \qquad (0<\tau\le1/100).
           \tag{5}
$$

$\beta<3/4$ 是滑动上幂。若 $B/L$ 充分小，取 $\tau=(B/L)^{1/(2+\beta+a_0)}$。其余情形直接用[给壁上盖 (2)](../rank/wall.md#有限图)的 $C L$。这样可取 $\zeta=a_0/(2+\beta+a_0)$。

### 薄层

在 $[2\tau r,3\tau r]$ 内选 $t_0$，以 $d_D=t_0$ 为内壁，内部称 $I$，外薄层称 $N$。可使

$$
           \int_D g(|d_D(x)-t_0|)\,dv(x)\lesssim\kappa L,\qquad
           \int_N g(d(x,\partial N))\,dv(x)
                         \lesssim \tau^{a_0}\kappa L .
           \tag{6}
$$

确实 $d_D(x)\le6\tau r$ 的部分第一项的平均至多是 $C g(\tau r)$ 乘该部质量，由 $\beta<1$。原定义中的额外正幂使此费用至多 $C\tau^{a_0}\kappa L$，薄层外壁的同类费用也如此。$d_D>6\tau r$ 时直接用 $d_D-t_0\ge d_D/2$。可分别对近壁和远壁相加取一处合用值。矩形盒内侧点到内壁的距离正是 $d_D-t_0$，外侧点到内壁的距离至少 $t_0-d_D$。

记 $\Omega_I,\Omega_N$ 为相应的归一条件消息减一，内区先给定内壁，薄层给定两张壁。共同归一的意思是分别除以各自**全格**零场特征函数。由删域首根单调性、全正壁磁化上盖和给壁稿 (2)，有

$$
             \|\Omega_I\|_\infty\lesssim L,\qquad
                       \|\Omega_N\|_\infty\lesssim \tau^{a_0}L .
$$

薄层给定两壁时的全正费用可用到最近壁的距离，内图缺站不会增加单臂。连续端先固定 $D,v,\tau,t_0$，格上取整壁并去掉壁站，边界格胞费用按[消息稿的叶估计](message.md#最下面的叶)传递。共用有限个盒时可留固定倍余量。

给定两壁后精确条件独立。记 $\mathcal P_D$ 为给定外壁，合并消息为

$$
      \frac{\mathcal P_D[(1+\Omega_I)(1+\Omega_N)]}
                        {1+E[\Omega_I\Omega_N]} .
$$

它与 $\mathcal P_D(1+\Omega_I)$ 在一致范数下的误差至多 $C\tau^{a_0} L$。只需估计内源对外壁的虚部。

### 外壁小片

令 $U=\Im\Omega_I$，它读内壁，中心化，且对内壁图样递增。确实上述界在整段剂量上成立，全正相位始终至多 $C L$，故用[相位稿 (4)](monotone.md#条件虚场的奇部本身递增)。原格磁荷 $\ell(U)$ 为内源自己的 $J$，按格单位计。

把外壁分成 $O(\tau^{-2})$ 枚直径至多 $c_3\tau r$ 的片，$c_3$ 为充分小固定常数。对其中任何一片 $P$，有

$$
         0\le E[U\mid P\text{ 全正}]
                          \lesssim g_{\rm lat}(\tau r)\,\ell(U).
         \tag{7}
$$

右边的长度按该步实际格长计，$g_{\rm lat}$ 取原格单位。以下在原格说明。设 $z$ 在该片中心附近，取半径 $R\asymp\tau r$ 的完整无场盒，盒内无 $U$ 的支撑。用[中转稿 (3)](../../20261211-ising-c4-05/relay.md#清洁中转盒)对 $U$ 和该片图样事件，必要时将包含该片的完整小盒内图样相加，得到上盖 $C\operatorname{Cov}(U,\sigma_z)/g_R$。再取 $y$ 趋无穷，按同稿 (1)，

$$
             E[U\sigma_y]
                 \gtrsim \operatorname{Cov}(U,\sigma_z)
                                       G(z,y)/g_R^2 .
$$

两式合并给 (7)。这一步将本题的内壁信号当成起于该小片之外的递增函数来用。$P$ 只在零场下作为条件，没有把整张硬壁的低概率付进常数。

取内源作虚部，$P$ 全正条件对应外片加无穷正实场。记此相位为 $\phi(P)$。因为内源归一化后条件复值在整段都与一相差至多 $C L$，故 $0\le\phi(P)\lesssim E[U\mid P\text{ 全正}]$。再用[相位中点 (3)](../../20261211-ising-c4-09/tube.md#结论)逐片加入，得到

$$
           \phi(\partial D)\le 2\sum_P\phi(P).
$$

确实，对一片先取有限强度 $b_P$，在已有正实场 $h$ 上增加它，取中点 $h+b_P/2$ 和半增量 $b_P/2$，相位增量至多 $2\phi(b_P/2)\le2\phi(P)$。相位的单调性与共同小量保证这些中点比较可用。先在充分大有限自由宿主做，再传无限格，对于每个固定格距只有有限多张壁图样。全正图样给 $\mathcal P_D U$ 的最大值，全负取相反数，由 FKG 及 $U$ 的递增性。全正条件复值的模有固定上盖。由 (7) 及上述相位和，取格极限，$g_{\rm lat}(\tau r)\ell(U)$ 对应连续单位的 $g(\tau r) J(v|_I)$，故

$$
          \|\mathcal P_D U\|_\infty
               \lesssim \tau^{-2}g(\tau r)J(v|_I)
               \lesssim \tau^{-2-\beta} B .
$$

加上薄层即为 (5)。同样的证明可让剂量从零变到一，磁荷用正系数在最终剂量上盖。外壁条件复值全程与一相差至多 $C L$，故全正实相位也由改进后的奇部上盖。再次用[相位稿 (4)](monotone.md#条件虚场的奇部本身递增)，偶部振荡至多是统一相位上盖乘奇部振荡的固定倍。由偶部居中，得 (4) 的偶部估计。

## 终端使用第三份壁权

回到 (1)。假设 (2) 失败，按[终端稿 (4)–(5)](stopping.md#选取第一枚接触子窗)取出首次接触 $h$。沿用[对数稿](logarithm.md)的 $a,b,\Theta$，$Q=J_W(bh)$，$q_C=J_W(b h\mathbf1_C)$，$q_{C,Z}=J_Z(a h\mathbf1_C)\le\Theta q_C$。现在 $d=c\kappa,\ \delta=d/\kappa=c$。同样的停树半径 $R(x)$ 和规则。使用[明幂稿 (3)](threshold.md#用每盒的磁荷计费)中 $\mu_C$，在每个盒 $C$ 计入三种权，依序记其壁积分为 $X_C,Y_C,U_C$，

$$
          d\mu_C,\qquad
          \kappa^{-1}\mathbf1_C(R(x)/r_C)^\sigma\,dh,\qquad
                          (R(x)/r_C)^\sigma\,d\mu_C .
$$

这里 $\sigma$ 如明幂稿。选取使三份[切面条件 (1)](cut.md#树和估计)同时成立的位置，常数放大到每项有至少四分之三可用。各次条件位置密度仍有同型上盖。对后代 $D\preceq C$，由 $\mu_D\le\mu_C|_D$，第三份在 $D$ 的权至多是 $C$ 中对应权限制后乘 $(r_C/r_D)^\sigma$。故按[明幂稿 (4)](threshold.md#证明加权树估计)的第一行证明，三种壁积分均至多为 $C\delta$，且分别满足 $KX\lesssim X$ 及父盒对儿子的上盖。置

$$
             V_C=U_C^\zeta Y_C^{1-\zeta},\qquad
                              H_C^*=X_C+V_C .
$$

逐行 Hölder 得 $K V\lesssim V$，$V_{C_1}+V_{C_2}\lesssim V_C$。因此 $H^*$ 也满足这两式，$\sup H^*\lesssim\delta$。而[对数稿 (3)](logarithm.md#分开的两种壁权)中 $X$ 单独的求和上盖不变。

在物理叶 $D$，$R(x)/r_D\ge1$，故 $g_D q_D\lesssim U_D$，且 $g_D q_D\lesssim g_D h(D)/\kappa\lesssim Y_D$。实际 $Z,W$ 两侧磁荷均至多为 $\Theta q_D$。叶内两侧首根余量至少 $c_0\kappa$，因而 (4) 给真实消息

$$
        \|o_D\|_\infty+\|e_D\|_\infty^{1/2}\lesssim V_D.
        \tag{8}
$$

相应的代理消息也分别至多是 $C V_D$ 和 $C V_D^2$，因为 $g_D q_D\lesssim V_D$。这些界同时覆盖接触前全段，右边始终在接触剂量上计价。内部节点的奇主项仍由 $\Theta\mu_C$ 支付，只用 $X_C$，详见[明幂稿 (6)](threshold.md#只对偶部使用一次范数)。因此该稿 (6)–(7) 的逐盒估计原样成立，将 $H$ 换为 $H^*$，并将其中 $L_D$ 换为 $V_D\mathbf1_{\{D\text{ 为叶}\}}$。内盒的有限组代理可继续用 $X$ 的上盖，因为任一组底盒的 $q_D$ 都不超过 $\mu_C(D)$。

## 按当前磁荷比例分组

关键的收支上盖改为

$$
                 \boxed{\qquad
                  \sum_C q_C V_C\lesssim\delta Q .
                 \qquad}                                           \tag{9}
$$

它对每棵树成立。对 $Y$ 沿用[对数稿 (5)](logarithm.md#每棵树上的对数费用)，

$$
                   \sum_{C\preceq B}h(C)Y_C
                                       \lesssim\delta h(B).
                   \tag{10}
$$

对 $U$ 则有

$$
                   \sum_C h(C)U_C\lesssim d Q .
                   \tag{11}
$$

照同一证明按生成壁求和。$E$ 产生的壁，全部后代费用上盖为

$$
          C h(E) g_E \int_E (R(x)/r_E)^\sigma\,d\mu_E(x).
$$

这是[继承壁估计](cut.md#继承壁)把 $\eta-a_0$ 换为 $\eta-a_0-\sigma>0$ 后的几何和。根外壁的同式也成立，因为支撑在根的中心半盒。用 $h(E)g_E\lesssim d$，$\mu_E\le\mu_{\rm root}|_E$，再沿点用 $r_E\ge R(x)/6$ 及 $\sigma>0$ 求和。根磁荷测度总量恰为 $Q$，得 (11)。

按 $q_C\lesssim h(C)/\kappa$，可取模型及余量常数 $C_0$ 使非空盒的 $\kappa q_C/(C_0 h(C))\le1$。对每个 $n\ge0$，令 $\mathcal C_n$ 为该比例处在 $(2^{-n-1},2^{-n}]$ 的盒。则

$$
    \begin{aligned}
       \sum_{C\in\mathcal C_n}q_C U_C
                &\lesssim 2^{-n}\kappa^{-1} d Q
                                = 2^{-n}\delta Q,\\
       \sum_{C\in\mathcal C_n}q_C Y_C
                &\lesssim \delta Q .
    \end{aligned}
$$

首行直接用 (11)。次行在该档每个按包含极大的盒 $B$ 下用 (10)，得到至多 $C\delta\,2^{-n}h(B)/\kappa\le C'\delta q_B$。极大盒互不相交，$q_B$ 的和至多 $Q$。故本档的 $\sum q_C V_C$ 由 Hölder 至多 $C 2^{-n\zeta}\delta Q$，叠加各档即得 (9)。这里没有要求同档在一条链上只出现一段。

## 结论的传递

[对数稿 (6)](logarithm.md#单次合并按真实磁荷支付)用 $H^*$ 成立，所需的全段一致上盖已由 (8) 及其后的逐盒估计给出。按[该稿最后一节合并](logarithm.md#分两类盒处理组内误差)，将 $Y_C$ 换为 $V_C$，大常数另记为 $L_0$。在 $X_C^2\le L_0\delta V_C$ 上用 $p_{C,Z},p_{C,W}\lesssim (H_C^*)^2q_C$，代理项至多 $C_m X_C^2 q_C$。按 (9)，总误差至多 $C_m L_0\delta^2 Q$。在其余节点，由 $K V\lesssim V$ 和 $\delta V_C<X_C^2/L_0$，该稿的第二类误差仍为 $C(\zeta_m+1/L_0)S$，$\zeta_m=1/m+C_m\delta$，$S=\mathbb E\sum_C g_C^2 q_C^3$。

因此[对数稿 (8)](logarithm.md#分两类盒处理组内误差)及它后面的望远镜式中，全部 $\delta^2\log(2/\kappa)$ 均可换为 $\delta^2$，其余式子不变。先取 $m,L_0$ 充分大，再取 $c=\delta$ 充分小，便得矛盾，证得 (2)。

## 量词边界

此稿把 $d$ 的门槛改到与 $\kappa$ 相同的量级。反面给高首根与高质量的同一个球，仍允许 $\kappa\downarrow0$ 时两个下盖中的质量门槛也下降。公式 (3) 允许铺开后首根倒数不小。尚需处理任意层厚球同时接近各自首根的情形。除首次接触和终端各盒的 $Z$ 侧余量外，证明没有使用另一侧的局部首根余量。
