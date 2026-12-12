# 分离团的有效磁荷与首根余量

ising-01 · Lacia。候选。采用[组底退薄条](trimming.md)、[真实子窗放大](amplification.md)、[随机切分](cut.md)、[消息传递](message.md)和 05 端[清环 (1)–(2)](../../20261211-ising-c4-05/zero/barrier.md)及各自上游。这里用清环的无源区版本。各团可有任意小的首根余量，团数与尺度跨度可变。为使余量估计不损失切穿概率，切分矩形在每个团心附近略作变形。

## 结论

沿用[放大稿 (1)](amplification.md#条件与结论)的两场 $Z,W$ 和共同二点根 $g=g_W\asymp g_Z$，先只要求
$$
      T_Z(u)\le\gamma T_W(u),\qquad
      J_Z(u)\le J_W(u)\quad(\max(F_Z(u),F_W(u))<1),\qquad
                    0<\gamma<1 .
$$
首项仍为条件。固定 $1<\Theta<1/\sqrt\gamma$，$a=1+c_0\kappa,\ b=1-c_0\kappa$，$c_0$ 如[放大稿 (4)](amplification.md#两种首次接触)。取 $0<\kappa<1$，非空非负有界体窗 $A_i$ 有限多枚，$f=\sum_i A_i$。给定中心 $x_i$ 和长度 $l_i>0$，满足
$$
        |x_i-x_j|_\infty\ge\max(l_i,l_j)\quad(i\ne j),\qquad
        \operatorname{supp} A_i\subset Q_{c_*l_i}(x_i).
$$
这里 $c_*>0$ 为足够小的固定数。可取 $l_i$ 是最近中心距，或任何较小正数。设
$$
     F_W(f)\le1,\qquad \max_i F_Z(A_i)\le1-\kappa,\qquad
     m_i=|A_i|,\quad p_i=J_Z(a A_i).
$$
对任意非负表 $P=(P_i)$，置
$$
    d(P)=\sup_{y\in\mathbb R^3,\ s>0}g(s)\!\!
            \sum_{\substack{|x_i-y|_\infty\le s\\ l_i\le s}} P_i ,
              \qquad d=d(m),\quad d_p=d(p).
$$
上确界中 $y$ 遍历全空间。$d(P)$ 与[薄团稿](../audit/coarse.md#结论)中把 $P_i$ 铺到 $Q_{l_i}(x_i)$ 后的单球上确界一致双向可比。一个方向把满足条件的团全部收入 $Q_{2s}(y)$。反向只需另计 $l_i>s$ 的团，按 $l_i\asymp L$ 每层碰到的个数有固定上盖，单团费用至多 $C d(P)(s/L)^{3-\beta}$。

存在 $c,C>0$，只依赖模型与上述共同常数。取任意 $0<\rho\le1$，若
$$
 \boxed{\quad
           d_p+\rho d/\kappa\le
                   c\,\rho^{1/3}(1+|\log\rho|)^{-C},
 \quad}                                                            \tag{1}
$$
则
$$
 \boxed{\qquad
                F_Z(af)<1,\qquad
             J_Z(a h)<\Theta J_W(bh)
           \quad\text{对 }h=s\sum_{i\in I}A_i,\quad
                    I\ne\varnothing,\quad 0<s\le1 .
 \qquad}                                                           \tag{2}
$$
此处 (2) 只要求整团子表。没有加任意未分团的背景。这里 $d$ 可大于线性门槛中的 $\kappa$，真正计入的是加速后的各团磁荷 $p_i$。

## 团心和切面同时选择

取任意试验子表，长度仍用原来的 $l_i$。记 $\chi=10^{-3}$，取 $c_*<\chi/100$。在以最长边计长的虚拟矩形盒中作[切分稿的树](cut.md#树和估计)。根包含所有中心于中心半盒内，且边长至少 $16\max_i l_i$。初始虚拟中心为 $x_i$。空盒不再切。只有一枚中心且边长 $r_D\le l_i$ 的盒停成叶，其余盒继续切。每刀仍在最长坐标的中间三分之一。若当前中心离新切面不足 $\chi l_i$，就在这一坐标上朝自身所在的一侧移到距离 $\chi l_i$ 处。正碰中心的切面可去掉。此法有以下性质。

* 每枚中心在每个坐标至多移动一次。当前每个中心离盒面至少 $\chi l_i$，实际中心与最终虚拟中心 $y_i$ 的最大范数距离至多 $\chi l_i$。
* 每次被切的盒 $C$ 内有 $r_C\ge (1-2\chi)l_i$ 对其中每枚中心成立。叶有 $l_i/4\le r_D\le l_i$，树有限。

确实若是多中心盒，取其中任意另一中心，移动界和原间距给第二项的切前下界。单中心盒按停树规则即可。新切面距旧平行面至少 $r_C/3$，故新推移保持全部原面距离的下盖。沿一次坐标推移后，该侧距新面为 $\chi l_i$。只要这个坐标再作切分时仍有 $r_C\ge(1-2\chi)l_i$，所推的中心始终留在靠该面的儿子，距下一张平行新面都大于 $\chi l_i$。这给同步归纳。叶长下界用父盒。所有常数都与表长无关。

树结束后，将虚拟坐标变回实际坐标。取映射
$$
          \Psi(y)=y+\sum_i (x_i-y_i)
                          \varphi((y-y_i)/l_i),
$$
其中 $\varphi$ 在 $Q_{1/32}$ 内为一，支在 $Q_{1/8}$，取值在 $[0,1]$，Lipschitz 常数至多 $16$。各支撑互不交。位移项整体 Lipschitz 常数至多 $32\chi<1/2$，故 $\Psi$ 双向 Lipschitz 且满射，满射也可固定目标后用压缩映射。各团支撑在其叶的像内，离任一祖先壁的距离至少是虚拟中心到该壁距离的固定倍数。各盒之后都用像盒上的条件消息。树的 $g_C,K(C,D)$ 仍按虚拟矩形计算。

说明格上壁的用法。固定整棵有限树，取每张像面在原格的两格宽邻域作分隔记录。父子相接的面沿用同一记录，公共边处也可一并取邻域。具体可取距几何盒壁至多两个格宽的全部站，两个儿子壁的并覆盖父壁，两儿子离壁超过该宽度的内部无相连键，父壁也不入任一儿子的开内部。后者由嵌套以及内点到小盒补集的距离至多为到大盒补集的距离。故[消息稿的条件独立及递推 (3)](message.md#逐点合并)和跨级投影仍成立。固定树送格距至零时，所有团、中心代理与自身壁都有正距离。像盒直径与壁距保留固定倍比较，[同稿投影 (2)](message.md#跨盒投影)只用相隔盒的包含和距离，故不变。代理 $\rho_D$ 取支在像盒内、以 $\Psi$ 作用在虚拟中心点所得位置为中心的小光滑概率窗，尺度为 $r_D$ 的充分小固定倍。

## 只用磁荷计费

在非空表 $I$ 上令 $h=s\sum_{i\in I} A_i$，$0<s\le1$，$F_Z(ah)<1$。对标签子集 $E\subset I$ 记 $h_E=s\sum_{i\in E}A_i$，
$$
       q_E=J_Z(ah_E),\quad w_E=J_W(bh_E),\quad
          P_i=p_i+\rho m_i/\kappa,\quad P(E)=\sum_{i\in E}P_i .
$$
假设有 $B\ge2$ 使 $q_E\le B P(E)$ 对全部标签子集成立。此处 $q_{\{i\}}\le p_i$。每个盒 $C$ 按其所含的标签集读数，记 $Q=q_I$。以 $Z$ 侧定义[薄条稿的磁荷测度](trimming.md#记号)，把每一团当作不可分的一个变量。故 $\mu_C(C)=q_C$，$D\preceq C$ 有 $\mu_D\le\mu_C|_D$。从原间距与 $l_i\le4r_C$ 得
$$
         g_C q_C\le\Delta,\qquad
                      \Delta=C_1 B d(P).
$$
切盒 $C$ 时给定此前选择和当前中心 $z_i$。要求切面 $F_C$ 满足
$$
      \sum_{i\in C}g(d(z_i,F_C)+\chi l_i)
          \left(\frac{r_C}{d(z_i,F_C)+\chi l_i}\right)^\eta
                         \mu_C(i)\le C_2 g_C q_C ,
$$
$\eta$ 按[切分稿](cut.md#树和估计)选择。平均及 $\beta+\eta<1$ 给至少一半位置合用，故保留的切面条件密度仍至多 $C/r_C$。最终 $y_i$ 到这张面的距离与 $d(z_i,F_C)+\chi l_i$ 可比，故相同上盖也可用最终位置。置
$$
       X_C=\sum_{i\in C} g(d(y_i,\partial C))
               (r_C/d(y_i,\partial C))^{a_0}\mu_C(i),\qquad
       S=E\sum_C g_C^2 q_C^3 .
$$
这里 $\partial C$ 表虚拟盒面。则
$$
 \begin{aligned}
       &g_C q_C\lesssim X_C\lesssim\Delta,\qquad KX\lesssim X,\qquad
                                  X_{C_1}+X_{C_2}\lesssim X_C,\\
       &E\sum_C X_C(K^j X^2)_C/g_C\lesssim_j S .
 \end{aligned}                                                      \tag{3}
$$
第一行直接用[继承壁](cut.md#继承壁)及[磁荷测度版](threshold.md#证明加权树估计)，$y_i$ 已固定在整棵实现树上。第二行中先用 $g_C q_C$ 代 $X_C$ 再按产生壁收链。下段补足因 $y_i$ 随树变化而需改动的随机壁证明。

### 以原中心作锚点

沿含标签 $i$ 的链，每盒有 $d(y_i,\partial C)\ge \chi l_i$，故 $d(x_i,\partial C)\le2 d(y_i,\partial C)$。实际上原中心始终在该盒闭包内，因为每坐标只推一次且推向自己所在的儿子。用[切分稿 (7)–(8)](cut.md#随机壁的乘积估计)时，所有距离分式均可换成原中心的分式上盖。链按标签选择，指定产生尺度和次序的盒在下一刀之前已知，条件密度界足够。

对二幂 $s$ 与边长 $s$ 的确定网格 $A$，令 $P_A$ 代表所有 $x_i$ 落在同心九倍格且 $l_i\le8s$ 的标签。只取 $s\le2r_{\rm root}$。有
$$
                  \sum_{s,A}g(s)^2 q_{P_A}^3\lesssim S.
                                                                    \tag{4}
$$
确实沿 $P_A$ 中任一标签到首次进入 $r_C\le M s$ 的盒，取 $M$ 充分大。进入前若所有这些标签还同盒，分开它们的概率至多 $C s/r_C$，因为位置只移了 $O(s)$。这一段不会停在叶，且总分开概率小于一半。故至少一半概率有 $r_C\asymp_M s$ 的盒含全部标签，根已经够小时也可用根。固定节点和固定尺度只能为固定多格付费，得 (4)。对 $r_D\le s<2r_D$，若 $x_i\in A,\ i\in D$，则 $D$ 的标签全部属于 $P_A$。把 $q_D^2\mu_D(i)$ 换成 $q_{P_A}^2\mu_{P_A}(i)$ 后，就有与树无关的积分权。故[磁荷稿 (4)](threshold.md#证明加权树估计)的随机链证明给 (3)。

同样，[薄条损失 (1)](trimming.md#记号)对本树成立。底盒 $D$ 的内核保留 $d(y_i,\partial D)\ge\delta r_D$ 的整团，物理叶仍取零。其余证明把积分换成标签和，三盒并集的直径取虚拟长度，代理点在实际像盒中，直径仍有同样的比较。条带事件蕴涵 $d(x_i,\partial D)\le4\delta r_D$，对固定 $x_i$ 用同一条件密度证明。物理叶的尺寸由 $l_i$ 固定，祖先最小尺寸至少 $l_i/4$。因而 (4) 和每个截面 $1/m$ 的概率照常支付。

## 两侧的组估计

取 $\tau_0=1/\Theta,\ \Gamma=1/\gamma$。固定 $\xi>0$ 充分小。以下取固定 $\delta$ 足够小，再取固定组宽 $m$ 足够大。若 $\tau\ge\tau_0$ 且 $\tau\Delta\le c_3$，$c_3$ 在 $\delta,m$ 后取小，则可用[放大稿 (8)–(12)](amplification.md#一次放大)的结论。对保留组 $\mathcal B$、最终叶 $\mathcal P$，写 $P_q=E\sum_{D\in\mathcal P}q_D$。若内核的磁荷为 $t_D$，在任何保留组底盒 $D$ 上 $w_{D^-}<\tau t_D$ 都蕴涵 $t_D\le\theta q_D$，则
$$
        w_I\ \ge\ E\sum_{D\in\mathcal P} w_D
                   +\tau^3\{\Gamma(Q-P_q)-(\xi+C\theta)Q\}.
                                                                    \tag{5}
$$
当部分提前停止的底盒不满足蕴涵时，可在花括号内另减 $C_m\Delta^2$ 乘这些底盒的 $q_D$ 总和的期望。具体地，对这些盒只用[薄条稿 (2) 后](trimming.md#分开两种损失)的固定一腿上盖。

核对所需两项改动。

* 对任一像盒，若源距几何壁至少 $\omega r_D$ 且 $g_D J(v)$ 足够小，则在给定此壁的格上消息有
    $$
         \|o_D\|_\infty+\|e_D\|_\infty^{1/2}
                                      \le C_\omega g_D J(v).
                                                                    \tag{6}
    $$
    用固定多枚半宽为小倍 $\omega r_D$ 的盒覆盖整张壁及其两格宽邻域，在每盒应用 05 端[清环 (1)](../../20261211-ising-c4-05/zero/barrier.md#结论)。具体将环心从小盒心沿一坐标移动 $\omega r_D/8$，以此位移为环半径，小盒取半径不超过环半径的 $1/8$。整个环离源有正距。分片后按[正钉覆盖 (1)](../../20261211-ising-c4-05/zero/cover.md#结论)合并。全正相位小后用[小相位递增 (4)](monotone.md#条件虚场的奇部本身递增)的模振荡及居中，给 (6)。物理叶用 $\omega$ 为 $\chi$ 的固定小倍。$W$ 侧在每组内用[放大稿 (10)](amplification.md#每组重新选取真实子窗)选择真实的删减源，距像盒壁至少 $c\delta r_D$，故 (6) 即其 (11)。其余估计直接用 (3)，误差为 $\tau^3(C_\delta/m+C_{m,\delta}(\tau\Delta)^2) S$。
* $Z$ 侧物理叶按真实磁荷取 (6)。任何组底盒的真实消息满足 $\|o_D\|_\infty+\|e_D\|_\infty^{1/2}\lesssim X_D$。确实由[磁荷稿 (6)](threshold.md#只对偶部使用一次范数)的归纳以 $X$ 单独计费，奇部主项用 $\mu_C$，$KX^2\lesssim\Delta X$。全段小相位再给偶部平方上盖。应用[放大稿的组内证明](amplification.md#组内估计)取 $\tau=1$，唯一不同是物理叶的底部误差不为零。可把每组内物理叶对应的真实源和代理都临时改成零。在该组内向上至多 $m$ 层，两次计算的奇部差至多为 $C_m Z_B$，偶部差至多为 $C_m\Delta Z_B$，其中 $Z_B=\sum_{D\text{ 为本组物理底叶}}g_D q_D$。这是由叶上 (6) 和[消息递推 (3)](message.md#逐点合并)的逐层相减，各奇部为 $O_m(\Delta)$，各偶部为 $O_m(\Delta^2)$。分母余量有固定下界，归一因子 $k_C$ 的改动为 $O_m(\Delta Z_B)$。故每处奇增量的变化至多为 $C_m\Delta^2 Z_B$。用[远端上盖 (2)](message.md#跨盒投影)除以所在盒的 $g_C$，与 $g_D$ 比较并求和，得到全树真实增量的改动至多 $C_m\Delta^2 Q$。代理项的改动由固定一腿估计有同一上盖。将物理叶置零后的底盒误差可完全按偏移平均，因仅非物理底盒会出费。故 $Z$ 侧的绝对误差总上盖为
    $$
                  (C/m+C_m\Delta^2)S+C_m\Delta^2 Q .
    $$
    这里 $v_B$ 仍用原始 $q_D$ 定义。由[放大稿 (8)–(9)](amplification.md#用较小一侧统一计价)同样得 $S\lesssim Q$ 及任意截断上的三次近似。

因此以小于 $\xi$ 的适当固定倍为上述各处相对误差上盖，按放大稿的三次比较得 (5)。估计对固定 $c_3$ 门槛统一，**无需** $\kappa$ 与 $\Delta$ 间的相对大小。若一张试验表只含一团，可直接使用[终端比较 (4)](stopping.md#选取第一枚接触子窗)，或取根充分大按相同方式切分。

## 量化放大次数

取
$$
             P_i=p_i+\rho m_i/\kappa,\qquad
             B=B_0(1+|\log\rho|)^{C_4}.
$$
下文固定 $B_0,C_4$。对固定 $f$ 同时增大 $s$，比较所有整团子表的 $q_E,w_E$ 和 $B P(E)$。若 (2) 或 $q_E<B P(E)$ 对某一非空表失效，取最早接触的非空表 $I$ 和时刻 $s$，则
$$
     F_Z(ah)<1,\qquad q_E\le\Theta w_E,\quad q_E\le B P(E)
                              \quad(E\subseteq I),\qquad
               Q=\min(\Theta w_I, B P(I)).
                                                                    \tag{7}
$$
表数有限，起点有严格余量，若遇首根，先有磁荷发散，见[终端稿 (5)](stopping.md#选取第一枚接触子窗)。叶上 $q_{\{i\}}\le\Theta_0 w_{\{i\}}$，其中 $\Theta_0<\Theta$，由局部余量与[放大稿 (4)](amplification.md#两种首次接触)第一式。$q_{\{i\}}\le p_i$ 由正系数。

固定小 $\xi>0$ 和接近一的 $0<\sigma<1$，使
$$
      H_0=(\Gamma-2\xi)\sigma^3,\qquad
       \sigma H_0\tau_0^2>1,\qquad
           \xi\tau_0^3<1/\Theta_0-\tau_0 .
$$
选 $K_0>1/\sigma$ 充分大，$t_*=K_0\rho^{-1/3}$。要求 $t_*\Delta\le c_3$，稍后由 (1) 保证。取 $\tau=\tau_0$、全部组，因 (7) 在各内核成立，(5) 取 $\theta=0$，给 $w_I>\tau_0 Q$，如[放大稿末步](amplification.md#放大到超过总质量上盖)。因此 $Q=B P(I)$。

所有子表均继承 (7) 的两个上盖，以下对每一非空子表重作树，仍用相同 $l_i$。从 $t_0=\tau_0,\ R_0=0$ 起，若
$$
           w_E\ge t_j(q_E-R_j P(E))\qquad(E\subseteq I)
                                                                    \tag{8}
$$
且 $t_j\le t_*$，则 (8) 在下列更新后仍成立，
$$
                   t_{j+1}=H_0 t_j^3,\qquad
                          R_{j+1}=C_5(1+R_j).
                                                                    \tag{9}
$$
$C_5$ 固定，与 $B,\rho,\kappa$ 无关。首步直接用 $\tau_0$ 以及 $P_q\le P(E)$。以下有 $\sigma t_j\ge\tau_0$，取 $\tau=\sigma t_j$。到组底 $D$ 时，若 $q_D\le A_0 R_j P(D)$ 就不再向下保留。对其余组底，若 $w_{D^-}<\tau t_D$，则 (8) 给
$$
            t_D\le R_j P(D)/(1-\sigma)\le q_D/[A_0(1-\sigma)] .
$$
取固定 $A_0$ 使 (5) 中 $C\theta\le\xi$。提前停下的底盒互不交，故其 $q_D$ 总和至多 $A_0 R_j P(E)$，最终叶总量 $P_q\le(1+A_0 R_j)P(E)$。用 (5) 含提前停止费用的版本，去掉最终叶的非负项，得到
$$
        w_E\ge(\sigma t_j)^3\big[
             (\Gamma-2\xi)q_E-C_6(1+R_j)P(E)\big].
$$
这里 $C_6$ 只依赖固定参数，$C_m\Delta^2$ 用固定上盖。故取 $C_5$ 充分大得 (9)。

首次达到或越过 $t_*$ 时，在 (8) 中可把系数降回 $t_*$，因为 $w_E\ge0$。再作一次放大，得到 $t=H_0K_0^3/\rho$。所用次数至多为
$$
              C_7+\log_3(1+|\log\rho|),
$$
由 $\log(\sqrt{H_0}t_{j+1})=3\log(\sqrt{H_0}t_j)$ 及首项严格正。故先取 $C_4$、再取 $B_0$ 足够大，便可使末次的 $R\le B/2$。在接触表上有
$$
               w_I\ge \frac{H_0 K_0^3 B}{2\rho}\,P(I),
        \qquad
               w_I\le C_b\sum_{i\in I}m_i/\kappa
                            \le\frac{C_b}{\rho}\,P(I).
$$
第二式为正分式上盖。预取 $H_0 K_0^3>2C_b$ 即矛盾。最后 (1) 取 $C\ge C_4$ 且 $c$ 充分小，使 $t_*\Delta=C_1 K_0 \rho^{-1/3} B d(P)\le c_3$。至此各常数无循环，证得 (2)。

## 与总质量无原子合用

令 $r(\kappa)$ 表[放大稿 (4)](amplification.md#两种首次接触)的第二项上盖系数，可取 $\kappa$ 与[总质量谱端稿 (2)](../rank/mass.md#量词与结论)所给上确界乘固定常数之和，趋于零。于是 $d_p\le r(\kappa)d/\kappa$。在 (1) 取 $\rho=r(\kappa)$，充分小的 $\kappa$ 下，只需
$$
         d\le c'\,\kappa\,
                r(\kappa)^{-2/3}(1+|\log r(\kappa)|)^{-C}
                                                                    \tag{10}
$$
就有 (2)。若直接掌握了 $d_p$，也可取 $\rho=\kappa d_p/d\le1$，此时 (1) 等价于
$$
           d_p^2 d \le (c/2)^3 \kappa
                        (1+|\log(\kappa d_p/d)|)^{-3C}.
$$
这给出从原始单球质量到有效磁荷密度的过渡。没有得到 $r(\kappa)$ 的具体衰减速率。也没有处理未分离的背景、略大于该门槛的有效密度或所有尺度共同趋向首根的情形。
