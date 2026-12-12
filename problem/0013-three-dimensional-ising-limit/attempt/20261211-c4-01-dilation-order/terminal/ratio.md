# 只在磁荷比值越界的窗上测量密度

ising-01 · Lacia。候选。沿用[穿源树稿](general.md)、[两盒小荷合并 (2)](../rank/join.md)、[组底退薄条](trimming.md)及其上游。这里的停树条件不必对子窗封闭。与[加性权门槛 (10)](feedback.md#用于有效磁荷门槛)相比，只看同一枚子窗的两场磁荷。代价是要在实际接触剂量上读取小侧的荷。

## 结论

沿用[穿源树稿](general.md#结论)的两场 $Z,W$，共同二点平方根 $g=g_W\asymp g_Z$，以及 $T_Z\le\gamma T_W$、首根前 $J_Z\le J_W$ 两项条件。取 $1<\Theta<\gamma^{-1/2}$、$\Theta_0=(1+\Theta)/2$、$0<\kappa<1$，按[终端比较 (4)](stopping.md#选取第一枚接触子窗)取 $a=1+c_0\kappa,\ b=1-c_0\kappa$。记
$$
          q(u)=J_Z(au),\qquad w(u)=J_W(bu).
$$
给定非负有界紧支体窗 $f$，$F_W(f)\le1$。若 $F_Z(af)\ge1$ 或某枚非空子窗在 $Z$ 首根前已有 $q(u)\ge\Theta w(u)$，则可取[第一次接触 (5)](stopping.md#选取第一枚接触子窗)的 $0<h\le f$，
$$
       F_Z(ah)<1,\qquad q(u)\le\Theta w(u)\quad(0\le u\le h),
                      \qquad Q=q(h)=\Theta w(h)>0 .                \tag{1}
$$
对每枚满足 (1) 的 $h$，任给 $0<\xi<1$，存在常数 $c_1,C_1>0$ 和 $d_*>0$，使每个 $0<d\le d_*$ 都可以取有限多枚内部不交的矩形 $D$，最长边 $r_D$，长宽比至多三。用 $u_D=h\mathbf1_D$，有
$$
 \boxed{\begin{aligned}
       &\Theta_0 w(u_D)<q(u_D)\le\Theta w(u_D),\qquad
             c_1 d\le g(r_D)q(u_D)\le C_1 d,\\
       &F_Z(u_D)>1-\kappa,\qquad
             \sum_D q(u_D)\ge (1-\xi)Q .
 \end{aligned}}                                                     \tag{2}
$$
$c_1,C_1$ 只依赖共同常数，$d_*$ 还允许依赖 $\xi$，均与 $\kappa,f,h$ 无关。因而在 (1) 中只要
$$
     \sup_{\substack{0<u\le h\\ q(u)>\Theta_0 w(u)}}
                     g(\operatorname{diam}_\infty\operatorname{supp}u)\,q(u)
$$
充分小，就能排除这份接触。上确界中不用任何其它子窗的邻近性条件。若将此小量假设加在 $0<u\le f,\ F_Z(au)<1,\ q(u)>\Theta_0 w(u)$ 上，便得 $F_Z(af)<1$ 和全部子窗的严格比值上盖。

还有一条只需在原窗的球限制上读首根前大侧磁荷的充分条件。写 $f_B=f\mathbf1_B$，取 $\xi=1/2$ 并固定 (2) 中一枚可用的 $d$。有一枚共同 $c_*>0$ 使
$$
 \boxed{\begin{gathered}
    \sup_{\substack{B=Q_r(x)\\F_Z(f_B)>1-\kappa}}
                 g(r) J_W(b f_B)\le c_*\\
    \Longrightarrow \quad F_Z(af)<1,\qquad
                   q(u)<\Theta w(u)\quad(0<u\le f).
 \end{gathered}}                                                     \tag{2a}
$$
确实在 (2) 每个 $D$ 中任选一枚支撑点作心，以 $r_D$ 为半宽，则该球含 $u_D$ 的全部源。由首根与大侧磁荷的单调性，左侧上确界至少为 $c_1 d/\Theta$。因此 (2a) 不用预先读加速后的 $q$，也不用构造可加权。

## 任意小荷树的三次和

先只用一个场 $Z$，$F_Z(ah)<1$。在[矩形二分树](cut.md#树和估计)上作任意有限停树，记 $q_C=q(h\mathbf1_C)$、$g_C=g(r_C)$，有
$$
       \max_C g_C q_C\le d_0
         \quad\Longrightarrow\quad
                \sum_C g_C^2 q_C^3\le C Q                         \tag{3}
$$
于充分小的固定 $d_0$。这是逐树上盖。根包含全部支撑，空盒可省略。按[薄条稿 (2)](trimming.md#分开两种损失)，非叶置 $p_C=q_C-\sum_{\rm 儿子}q_D$，叶置 $p_C=q_C$，则 $p_C\ge0$ 且 $\sum p_C=Q$。

固定 $\lambda>0$ 充分小，稍后取固定大整数 $k$。在每个 $C$ 看其下恰好 $k$ 代的后代，早停叶不补入。若这些后代的荷之和少于 $3q_C/4$，则 $g_C^2 q_C^3$ 由代差小于 $k$ 的全部 $4d_0^2 p_E$ 支付。否则在每个非空后代取一点，以其荷作权。$k$ 大到使后代直径不超过 $\lambda r_C$ 的任意预定小倍。

* 若某个半宽 $\lambda r_C$ 的球含至少 $q_C/2$ 的权，沿相应分支取首次进入 $r_B\le\lambda r_C$ 的中间节点 $B$。这些节点两两内部不交，最长边在 $[\lambda r_C/3,\lambda r_C]$ 内，均碰该球，个数有独立于 $\lambda$ 的上盖。由超可加及滑动下幂，
    $$
              g_C^2 q_C^3\le C\lambda^{2\alpha}
                                     \sum_B g_B^2 q_B^3 .
    $$
    对固定 $B$，可对应的 $C$ 都是其祖先，$r_C$ 只在一个固定倍程中，故重数上盖也与 $\lambda$ 无关。先取 $\lambda$ 使总系数小于 $1/2$。
* 否则取荷最大的后代，再取以该点为心的上述球外荷最大的后代。两者各有至少 $2^{-k-2}q_C$ 的荷，中心距在 $[\lambda r_C,r_C]$。取 $k$ 足够大，再取 $d_0$ 足够小，使[两盒小荷合并 (2)](../rank/join.md#两盒的合并)成立。这两份的合并增量至少为 $c_k g_C^2q_C^3$，而全部跨后代项非负，因此由代差小于 $k$ 的 $p_E$ 之和上盖。

对所有 $C$ 相加，浅层增量各至多出现 $k$ 次，吸收第一种集中项得到 (3)。相近的二分法见 05 端[摊平磁荷 (6)–(8)](../../20261211-ising-c4-05/zero/carleson.md#其余节点的倒数差)，该处用外加的可加权处理原荷可很大的层。

## 按高磁荷球停树

设 $\mu_C$ 为[薄条稿](trimming.md#记号)用 $a h\mathbf1_C$ 定义的均分磁荷。给定 $0<d\le d_*$，把满足
$$
                  g(r)q(h\mathbf1_{Q_r(x)})\ge d                  \tag{4}
$$
的球称为高荷球。中心限在 $h$ 的闭支撑内。其半径在每份固定试验内有有限上盖，因为 $g(r)Q\to0$。根盒取足够大，包含全部这些球在内，且根边长远大于下文 $K$ 倍的最大球半宽。每次切面按[切分条件 (1)](cut.md#树和估计)以 $\mu_C$ 为权选取。取大常数 $K$。在以下两种情形首次满足其一时停止。

* $C$ 的闭包内有某枚高荷球的中心 $x$，且 $r_C\le K r$。
* $r_C\le t$。这里 $t>0$ 为固定试验中充分小的截断尺度，使这类叶都有 $F_Z(h\mathbf1_C)\le1-\kappa$。

第一条的 $r$ 是该球半宽。可以用所有半径，因固定有界密度下 $q(h\mathbf1_{Q_r(x)})$ 对正半径和中心连续，存在性可在有界闭集上检验。第二条可用方差上盖。非叶 $C$ 若有质量，取其中支撑点作心、半宽 $r_C$ 的球，得 $g_C q_C<d$。因此由父子尺度及单调性，整树有 $\Delta=\sup_C g_C q_C\le C_1 d$。

凡因第一条停止的 $D$，相应的 $Q_r(x)$ 没被此前任一刀切穿。确实若 $E$ 为首次切到该球的祖先，$r_E>K r$，且该球的源仍全部在 $E$。以 $F_E$ 表切面，$\eta$ 为切分条件中的幂，左侧壁费至少为
$$
       \int_{Q_r(x)} g(d(y,F_E))
               (r_E/d(y,F_E))^\eta\,d\mu_E(y)
          \ge c K^\eta g(r)q(h\mathbf1_{Q_r(x)})\ge c K^\eta d .
$$
这里 $d(y,F_E)$ 是点面距离，用了 $\mu_E$ 在该球上的限制支配该球自己的磁荷测度。壁费却至多 $C g_E q_E\le C d$。取固定大 $K$ 得矛盾，同理可排除切面恰碰中心。故 $D$ 含球中全部源，$K r/3<r_D\le K r$，得 $g_D q_D\ge c_1 d$。两个停止条件同时成立时仍可按第一条计算。

## 另取一棵树支付确定网格

对二幂 $s\le2r_o$ 取边长 $s$ 的网格，$o$ 为根，$P_A$ 表格 $A$ 的同心十三倍格。只保留如下格子。存在 $x\in\overline A\cap\operatorname{supp}h$，使以 $x$ 为中心的所有半宽 $r\ge s$ 的球均不满足 (4)。则
$$
                \sum_{s,A\text{ 保留}} g(s)^2 q_{P_A}^3\le C Q .   \tag{5}
$$
确实另取同一根的随机切分，只在 $g_C q_C\ge d$ 或达到充分小的共同边长时停。它的全树上盖仍为 $C_1 d$，取 $d_*$ 充分小可用 (3)。为证 (5) 可先只看有限批 $s$，共同截断边长低于所有这些 $s$。沿见证点 $x$ 的链到首次进入 $r_C\le M s$，其中 $M$ 充分大。在此之前不会停，因为 $C\subset Q_{r_C}(x)$，而这些球的荷受控。每一步切面碰 $P_A$ 的条件概率至多 $C s/r_C$，总计 $O(1/M)$。因此至少一半概率有 $r_C\asymp_M s$ 的盒含 $P_A$ 中全部源，根已足够小时也可用根。同一盒可见证的格子与尺度数均有固定上盖。按期望用 (3) 得 (5)，再增加有限批尺度即可。此处更换树只为估计确定和。

回到原停树。若 $D$ 是任意非根节点，$x\in\overline D\cap\operatorname{supp}h$，由父盒未停知以 $x$ 为心的每枚高荷球都满足 $K r<3r_D$。因此 $s\ge r_D$ 时含 $x$ 的格必保留。根则由预选尺寸满足同一保留条件。于是可在[穿源树稿 (6)–(8)](general.md#辅助网格仍可反向覆盖)及[退薄条稿 (1)–(3)](trimming.md#以三点直径选取确定网格)中用 (5) 替代原确定网格上盖。

具体地，用 $X_C$ 记以 $\mu_C$ 计算的带幂壁距积分，用 $\mathcal K$ 记[投影核](cut.md#树和估计)。仍有
$$
 \begin{aligned}
     &\sup_C X_C\lesssim d,\qquad
              \mathcal K X\lesssim X,\qquad
            X_{C_1}+X_{C_2}\lesssim X_C,\\
     &\mathbb E\sum_C X_C(\mathcal K^j X^2)_C/g_C\lesssim_j Q,\qquad
              \mathbb E\sum_{D\text{ 物理叶}} X_D/g_D\lesssim Q .
 \end{aligned}                                                       \tag{6}
$$
第一行只用继承壁。第二行首项按[磁荷稿的随机估计](threshold.md#证明加权树估计)，把 $r_D\le s<2r_D$ 时的 $q_D^2\,d\mu_D$ 换为对应 $q_{P_A}^2\,d\mu_{P_A}$，用 (5) 即可。末项对第一类叶由 $X_D\le C d\le C' g_D q_D$ 和超可加得到。对第二类叶 $t/3<r_D\le t$，把 $\mu_D$ 换成 $\mu_o|_D$，固定点 $x$ 后用切面条件密度知该叶壁距小于 $u t$ 的概率至多 $C u$，因为所有祖先的 $t/r_C$ 几何可和。壁积分除以 $g_D$ 后按滑动上幂只付距离比的 $\beta+a_0<1$ 次负幂，$a_0$ 为该壁积分的附加幂。对 $\mu_o$ 积分得证。

对于退薄条，物理底叶的损失已由[浅层增量 (2)](trimming.md#分开两种损失)中的 $p_D=q_D$ 付清。余下每个涉及条带的非叶 $D$ 满足上述保留性质。用三点直径选 $s\ge r_D$，组底的偏移概率仍至多 $1/m$，$m$ 为组宽。因此按同一退薄条证明，此次损失上盖为 $C\delta Q+C_{m,\delta}d^2 Q$，$\delta$ 是退条比例。

## 叶上的比值

令 $\tau=1/\Theta,\ \Gamma=1/\gamma$。对任意 $\zeta>0$，先取 $\delta$ 小再取 $m$ 大，最后取 $d_*$ 小，有
$$
        w(h)\ge\mathbb E\sum_{D\text{ 物理叶}} w(u_D)
                    +\tau^3\{\Gamma(Q-P)-\zeta Q\},\qquad
              P=\mathbb E\sum_{D\text{ 物理叶}} q_D .               \tag{7}
$$
这是[分离团稿 (5)](packet.md#两侧的组估计)在[穿源消息 (8)](general.md#穿源消息)下的全组形式。逐项核对所用费用。由 (1)，各组底内核都能在 $W$ 侧选取荷为 $\tau q_{D^-}$ 的删减源。物理底叶在该组暂置零。两场在组内的偏移误差按 (6) 受 $(C_\delta/m+C_{m,\delta}d^2)Q$ 上盖，真实 $Z$ 叶临时改零时，只需把原证明中一组的 $\sum_{D\text{ 物理底叶}}g_D q_D$ 换为 $\sum_{D\text{ 物理底叶}}X_D$，因至多 $m$ 代，第二行末项使总误差仍为 $C_m d^2 Q$。各组底自身三次费用由 (3) 和偏移概率上盖为 $(C/m+C d^2)Q$。退条费用见上段。同窗三次序给 (7)。没有使用传回的代理密度比代替真实叶的两场读数。

令 $P_0$ 为物理叶中 $q_D\le\Theta_0 w(u_D)$ 的荷之和的期望。由 (1) 和 (7)，
$$
      (\Gamma\tau^3-\tau)(Q-P)
                   +(1/\Theta_0-\tau)P_0\le\tau^3\zeta Q .
$$
两个系数都严格正。取 $\zeta$ 足够小，使 $P-P_0>(1-\xi)Q$，故某棵树上仅保留 $q_D>\Theta_0 w(u_D)$ 的叶已有 (2) 的总量。这些叶由[终端比较 (4)](stopping.md#选取第一枚接触子窗)必有 $F_Z(u_D)>1-\kappa$，排除了第二类微尺度截断。故每一枚都满足第一类的两面荷界，完成证明。

## 余量与实际谱带

在 (2) 中可将 $\Theta_0$ 换成任一固定的 $\Theta_1\in[\Theta_0,\Theta)$，只需在最后一步把 $P_0$ 的定义和系数一起换掉，并相应缩小 $d_*$。由 (1) 及超可加，所选叶还满足
$$
             \sum_D w(u_D)\ge(1-\xi)w(h).
$$
故在这些叶上两场都保留了任意指定比例的原荷。

固定其中一枚叶，略去下标，写 $m=g(r_D)|u|$、$\rho=1-F_Z(au)>0$。令 $\eta_{U,u}$ 为[单腿正分式](../../20261211-conformal-locality/choice/magnetic/odd.md)中用倒根 $\lambda$ 记的谱测度，即
$$
     J_U(tu)=\int\frac{t}{1-t^2\lambda^2}\,d\eta_{U,u}(\lambda),
              \qquad\eta_{U,u}([0,F_U(u)])=|u| .
$$
对充分小 $\kappa$，有共同常数 $L,c>0$ 使
$$
 \boxed{\qquad
          m\ge c d\kappa,\qquad
       g(r_D)\eta_{Z,u}([1-L\kappa,1])\ge c d\,\rho,\qquad
       \left.\kappa\frac{d}{dt}\log J_Z(tu)\right|_{t=a}\ge c .
       \qquad}                                                     \tag{8}
$$
首项用 $q(u)\le\Theta w(u)\le C |u|/\kappa$。另有
$J_Z(bu)\le w(u)<q(u)/\Theta_0$。当 $\lambda\le1-L\kappa$ 时，正分式的 $a$、$b$ 两剂量核比至多为 $(1+\Theta_0)/2$，只需先取 $L$ 大再取 $\kappa$ 小。故高谱带对 $q(u)$ 的贡献至少为 $(\Theta_0-1)q(u)/(2\Theta_0)$。该带的核上盖为 $C/\rho$，给第二项。最后对 $t\mapsto J_Z(tu)$ 用凸性，以 $a,b$ 间的割线作导数下盖。

若另有[总质量谱端 (2)](../rank/mass.md#量词与结论)，取其第一行在 $L\kappa$ 处的上确界为 $\omega(\kappa)\to0$，则
$$
               \frac{m}{d\kappa}\,\frac{\kappa}{\rho}
                                      \ge c/\omega(\kappa).
$$
特别在 $m\le H d\kappa$ 的叶上，$H$ 为任意固定常数，必有 $\rho=o(\kappa)$，且存在只依赖 $H$ 和共同常数的 $L_H,c_H>0$ 使
$$
               \eta_{W,u}([1-L_H\kappa,1])\ge c_H |u| .           \tag{9}
$$
确实 $\kappa w(u)/|u|\ge c/H$，而 $b$ 剂量正分式乘 $\kappa$ 后在该带外至多为 $C/L_H$，在带内有固定上盖。故 (9) 成立。这里仍允许大侧有正谱端质量，也允许 $m/(d\kappa)$ 无界。此判据未给一般正窗的一致首根间隙。
