# 充分分离的薄团和按最近间距铺开的质量

ising-c4-01 · Lacia。条件推导，采用[切分稿 (1)–(2)](../terminal/cut.md)、[条件投影稿 (2)–(3)](../terminal/message.md)、[实场小增量](../covariance/increment.md)及[三点能量](../../20261211-ising-c4-09/limit.md)的上游候选。不需要[活动法向估计 (4)](packet.md)中的小幂可和，但本页不含任意未分团背景。

## 结论

取任意实际磁切线及任意正常数单位，按试验可变。记 $g$ 为二点平方根，$F$ 为首根倒数。每次试验有有限多枚非负非零有界紧支体窗 $A_i$，支于最大范数盒 $Q_{r_i}(x_i)$。中心互异，至少两枚。写
$$
 \begin{aligned}
      m_i&=|A_i|,\qquad d_i=\min_{j\ne i}|x_i-x_j|_\infty,\qquad
      f=\sum_i A_i,\\
      \bar h&=\sum_i m_i
                 \frac{{\bf1}_{Q_{d_i}(x_i)}}{|Q_{d_i}|}.
 \end{aligned}
$$
若沿试验列有
$$
      \max_i r_i/d_i\to0,\qquad F(\bar h)\to0,\qquad
                         \sup_i F(A_i)\le H<\infty ,
$$
则
$$
             \boxed{\qquad
                F(f)=\max_i F(A_i)+o(1).
             \qquad}                                                \tag{1}
$$
这里的 $\sup_i$ 上盖对全列统一。$F(\bar h)$ 可按三点直径能量的全部子窗检验。只规定 $g(s)\bar h(Q_s(x))$ 在所有位置和尺度上小，不足以在本证中取代 $F(\bar h)\to0$。团数及半径表的跨度均可趋于无穷。

只须证明固定 $0<\kappa<1/2$，若每份 $F(A_i)\le1-\kappa$，则充分晚时 $F(f)<1$。确实若 (1) 失败，可沿子列把整窗除以 $\max_i F(A_i)$ 加上一个固定正数，得到上述情形的反例，反向由单调性。

## 树和每个中心的安全距离

固定很小的 $\epsilon>0$，最后只依赖 $\kappa$ 及模型。记 $e_i=\epsilon d_i$，并令
$$
        h=\sum_i m_i\,{\bf1}_{Q_{e_i}(x_i)}/|Q_{e_i}|,\qquad
        \zeta=F(h)\le\epsilon^{-3}F(\bar h)\longrightarrow0 .
$$
取根盒使 $\bar h$ 全部支撑位于中心半盒。采用[切分稿](../terminal/cut.md)中沿最长边、在中间三分之一选壁的二叉树，所有切面按 $h$ 计费。保留该稿的 $r_C,g_C,b_C,H_C,K(C,D),a,\eta,\gamma$，尤其 $0<\gamma<1-\beta$，其中 $\beta$ 是滑动上幂，$\gamma$ 还小于有号投影余项的指数。另记
$$
          s_{CD}=r_D+d(D,\partial C),\qquad
          W(C,D)=g(s_{CD})/g_D\quad(D\preceq C).
$$
没有祖先关系时两核都为零。于是 $K(C,D)=W(C,D)(r_D/s_{CD})^\gamma$。两核都不超过固定常数。若 $E\preceq D\preceq C$，则 $W(C,E)\lesssim W(C,D)$ 以及 $K(C,E)\lesssim K(C,D)$，因为 $D$ 邻近 $\partial C$ 时右端有固定下盖，远离时 $s_{CE}\asymp s_{CD}$。对直接父子，固定外祖先 $C$ 的两份 $W$ 还双向可比。

在原稿的切面条件外另加一项。对待切的 $U$ 预先定义正测度
$$
       d\nu_U(x)={\bf1}_U(x)
         \sum_{\substack{s\in2^{\mathbb Z}\\s\le r_U}}
            (s/r_U)^{\gamma/2}
               [g(s)h(Q_{2s}(x)\cap U)]^2\,dh(x).
$$
要求该次切面 $F_U$ 满足
$$
       \int_U g(d(x,F_U))\left(\frac{r_U}{d(x,F_U)}\right)^\gamma
                               d\nu_U(x)
                          \le C_0 g_U\nu_U(U).                       \tag{2}
$$
按切面位置平均及 $\beta+\gamma<1$，增大共同的 $C_0$ 后，两个条件各至少有四分之三的位置可用。取交集上的均匀分布，条件位置密度仍至多 $C/r_U$。本页 $F_U$ 仅在表示切面时用这个记号。

每个盒若含至少两枚原始中心，继续切，否则停作叶。切面碰中心的零概率情形可排除。树有限，每条链在一个二幂尺度只有固定多盒。取 $\theta<1$ 充分接近一，使 $\theta\gamma>(1-\theta)\beta$。沿含中心 $i$ 的链，若在某一步发生
$$
                d(x_i,F_U)< 8e_i(r_U/d_i)^\theta ,
$$
就不保留该团。这不改变树，余下称为保留团。切分时 $r_U\ge d_i$，所以每个单独的 $i$ 被舍弃的概率至多
$$
                    C\epsilon\, E\sum_{U\text{ 切 }i}
                                (d_i/r_U)^{1-\theta}
                       \le C_\theta\epsilon .                      \tag{3}
$$
首步有同样估计。令 $l_{iD}=d(x_i,\partial D)$，当 $i$ 保留且在 $D$ 内时，有
$$
        r_D\ge d_i/3,\qquad
        l_{iD}\ge 4 e_i,\qquad
        l_{iD}\gtrsim e_i(r_D/d_i)^\theta .
$$
叶盒下盖来自父盒仍含另一中心。每个继承面的产生盒都不小于 $D$，且当时含另一中心。根外壁与所有中心的距离至少为根边长的固定倍数，同样符合。充分晚时 $r_i<e_i/4$，故保留团的源和铺开的 $h$ 中对应那份都完整位于同一叶。

## 逐树求和

以下每棵满足条件的树都有
$$
 \boxed{\begin{aligned}
             &\sup_C H_C\lesssim\zeta,\qquad KH\lesssim H,\\
             &(W H^3)_C+(W K H^3)_C+
                       (W[H(K H^2)])_C\lesssim \zeta^2 H_C .
 \end{aligned}}                                                    \tag{4}
$$
大写核相乘表示矩阵复合，$H^j$ 表逐项幂。第一行用[切分稿 (2)](../terminal/cut.md#树和估计)和整盒质量。以下证明第二行。先注意两族收支上盖，对任一节点 $B$ 都有
$$
         \sum_{U\preceq B} \big(b_U^2 h(U)+\nu_U(U)\big)
                                     \le C\zeta^2 h(B).            \tag{5}
$$
首项按三点同盒求和，由滑动下幂把共同祖先的 $g_U^2$ 和上盖到直径处，再用 $h{\bf1}_B$ 的三点能量。次项先将小球质量换成 $h(Q_{2s}(x)\cap B)$。固定 $x,s$，沿含 $x$ 的链求和 $(s/r_U)^{\gamma/2}$ 只有固定费用。最后按三点直径再用相同能量上盖。固定外盒 $C$ 时，可在 (5) 的每项插入 $g(s_{CU})$，右端变成 $C'\zeta^2 H_C$。确实 $g(s_{CU})\lesssim\inf_{x\in U} g(d(x,\partial C))$。按右边这个下确界的超水平集取极大子盒，在各极大盒用 (5) 再按层积分即得。

对 $T=W,K$ 均有
$$
                    (T H^3)_C\lesssim H_C^3+(T b^3)_C .            \tag{6}
$$
将每个 $D\preceq C$ 的 $H_D$ 按最多六张壁的产生处拆开。沿用 $C$ 外壁的部分至多
$(r_D/r_C)^a\int_D g(d_C(x))(r_C/d_C(x))^a\,dh(x)$，$d_C(x)=d(x,\partial C)$。按同代不交、代数的几何衰减求三次幂和至多 $C'H_C^3$。在 $U\preceq C$ 新产生的壁，使用[继承壁 (5)](../terminal/cut.md#继承壁)在其所有后代按代求和，得到至多 $C'T(C,U)b_U^3$，此处用了 $T(C,D)\lesssim T(C,U)$。得 (6)。由加权 (5)，$(W b^3)_C=\sum_U g(s_{CU})b_U^2h(U)\lesssim\zeta^2 H_C$。故只余 $(W K b^3)_C$。

考虑 $E\preceq D\preceq C$。对 $K(D,E)$ 取一枚实现 $d(E,\partial D)$ 的面。若来自 $C$ 的外壁，对 $x\in E$ 有
$$
       K(D,E)g_E\lesssim
          g(d_C(x))\min(1,(r_E/d_C(x))^\gamma).
$$
用 $b_E^3\lesssim\zeta^2 g_E h(E)$、$W(C,D)\lesssim1$，按 $x\in E$ 积分。给定 $E$，中间盒 $D$ 的数目至多 $C'(1+\log(r_C/r_E))$。沿含 $x$ 的盒链按 $E$ 求和，额外费用至多
$$
         C'(1+\log(r_C/d_C(x)))^2
                             \lesssim (r_C/d_C(x))^a .
$$
故这类面总费用至多 $C'\zeta^2 H_C$。

若该面在 $U\preceq C$ 产生，则 $D\preceq U$，$W(C,D)\lesssim W(C,U)$。记 $d=d(x,F_U)$。对所有 $x\in E$ 有
$$
           K(D,E)g_E\lesssim
               g(d)(r_U/d)^\gamma (r_E/r_U)^\gamma .
$$
固定 $U,E$，可能的 $D$ 至多 $C'(1+\log(r_U/r_E))$，由 $(r_E/r_U)^{\gamma/2}$ 吸收。将 $b_E^3=g_E b_E^2 h(E)$ 写为对 $x\in E$ 的积分，给每个 $E$ 取 $s\le r_E<2s$。则 $b_E\lesssim g(s)h(Q_{2s}(x)\cap U)$。固定 $s,x$ 只有固定多个 $E$。故按 $U$ 汇总，(2) 将这批费用上盖为
$$
            C'\sum_{U\preceq C} W(C,U)g_U\nu_U(U)
                     =C'\sum_{U\preceq C} g(s_{CU})\nu_U(U)
                     \lesssim \zeta^2 H_C ,
$$
用加权 (5) 即成。两类面给 $(W K b^3)_C$ 所需界。由 (6) 得 $(W K H^3)_C$ 的上盖。最后 $(KH^2)_D\le[(K H)_D(K H^3)_D]^{1/2}$，先用 $KH\lesssim H$ 再用 Cauchy 得 (4) 末项。整个加权估计是逐树的，不必对任一祖先的切面重新抽样。

## 保留团的首个小壁

令 $v$ 为全部保留团之和，固定 $0\le t\le t_0=(1-\kappa/2)^{-1}$。以下按[条件消息](../terminal/message.md#从格上读取消息)先在实现切线的无限自由原格工作。每份已保留的 $A_i$ 在 $Q_{e_i}(x_i)$ 内给定最外层壁，记条件复指数除以**全格**配分为
$$
         1+E_i+i O_i=
               \frac{E[e^{it Z(A_i)}\mid\text{该小壁}]}
                          {M(t A_i)} .
$$
这里暂用连续记号表示对应的格胞读数。两部分均居中，$E_i$ 为偶，$O_i$ 为奇。有
$$
      \|O_i\|_\infty+\|E_i\|_\infty
                            \le C_\kappa g(e_i)m_i .                \tag{7}
$$
确实，$g(e_i)m_i\lesssim\zeta$ 由 $h$ 的整盒质量给出。固定每张表，充分晚时 $t_0F(A_i)$ 与一有只依赖 $\kappa$ 的正距，删域仍成立。小壁钉正后对内窗的磁化费用至多 $C g(e_i)m_i$，因为源离壁至少固定倍 $e_i$，用[远壁 (1)](hole.md#增域和远壁)。按[实场小增量的伸缩式](../covariance/increment.md#伸缩和系数)，在比 $t_0$ 略大的盘内，任意壁图样条件配分除内区自由配分的对数模至多 $C_\kappa g(e_i)m_i$。把条件配分对无场壁边际平均后再归一，即得 (7)。

对每个 $C$ 以 $\mathcal P_C$ 表给定 $C$ 壁的条件期望。记 $i\in C$ 表在 $C$ 内的保留中心。由[有号投影 (2)](../terminal/message.md#跨盒投影)，
$$
 \begin{aligned}
        \sum_{i\in C}\|\mathcal P_C O_i\|_\infty
             &\lesssim_\kappa\sum_{i\in C}g(l_{iC})m_i
                                     \lesssim_\kappa H_C,\\
        \sum_{i\in C}\|\mathcal P_C E_i\|_\infty
             &\lesssim_\kappa L_C,\qquad
       L_C=\sum_{i\in C}g(l_{iC})(e_i/l_{iC})^\gamma m_i .
 \end{aligned}                                                       \tag{8}
$$
第一行只用普通相对混合，第二行利用偶消息的磁荷为零。给定小壁再投影至较大的壁与直接向较大壁投影相同，最近邻性保证此点。因为 $Q_{e_i}(x_i)$ 完整留在 $C$，在该小盒内到 $C$ 壁的距离与 $l_{iC}$ 可比，故上述质量比较成立。若投影所需距离倍率在某处不够大，用条件期望的收缩性即可，损失固定倍数。

有两条逐树估计
$$
             L_C\lesssim H_C,\qquad
                  (W L)_C\le C_\epsilon H_C .                       \tag{9}
$$
首项由 (8) 的质量比较。第二项对固定 $i\in D\preceq C$，用 $s_{CD}\asymp r_D+l_{iC}$ 和安全距离得
$$
 \begin{aligned}
  W(C,D)g(l_{iD})(e_i/l_{iD})^\gamma
     &\lesssim g(l_{iC})(r_D/l_{iD})^\beta
                                      (e_i/l_{iD})^\gamma\\
     &\lesssim_\epsilon
            g(l_{iC})(d_i/r_D)^{\theta\gamma-(1-\theta)\beta}.
 \end{aligned}
$$
沿 $D$ 求和用 $r_D\ge d_i/3$ 及所选正指数。再乘 $m_i$ 对 $i$ 求和即得 (9)。这一步允许初始偶项只与 $m_i$ 一次成比例，不要求它被 $(g(e_i)m_i)^2$ 上盖。

## 自底向上保持配分非零

在每个 $C$ 计算
$$
       1+e_C+i o_C=
                \frac{E[e^{it Z(v{\bf1}_C)}\mid\text{$C$ 壁}]}
                          {M(t v{\bf1}_C)} .
$$
分母总取全格配分。每个叶中至多有一个保留团，故起步有正分母。设某个内部节点 $D$ 的两子盒 $A,B$ 都已算好。用[条件消息稿 (3)](../terminal/message.md#逐点合并)的 $k_D,I_D^o,I_D^e$。一旦 $|k_D|\le1/2$，由
$$
         M(t v{\bf1}_D)=
             M(t v{\bf1}_A)M(t v{\bf1}_B)(1+k_D)
$$
可知父盒分母为正，并可用该稿的两条精确递推。在当前子树内望远镜相加，得到
$$
 \begin{aligned}
       o_C&=\sum_{i\in C}\mathcal P_C O_i+
          \sum_{D\preceq C\ \text{非叶}}\mathcal P_C I_D^o,\\
       e_C&=\sum_{i\in C}\mathcal P_C E_i+
          \sum_{D\preceq C\ \text{非叶}}\mathcal P_C I_D^e .
 \end{aligned}                                                       \tag{10}
$$
两个和的每项都居中。投影非叶增量的范数，奇部至多付 $C'W(C,D)$，偶部至多付 $C'K(C,D)$。

取 $A_0$ 为只依赖 $\kappa$ 和投影常数的充分大常数。证明全树
$$
              \|o_C\|_\infty,\ \|e_C\|_\infty\le A_0 H_C .
$$
假设当前 $C$ 的真后代已有此界。对 $D\preceq C$ 的任何非叶，按 $H_A+H_B\lesssim H_D$，得 $|k_D|\lesssim A_0^2 H_D^2\le1/2$，故当前父配分也可定义。递推给
$$
 \begin{aligned}
     \|I_D^e\|_\infty&\lesssim A_0^2 H_D^2,\\
     \|I_D^o\|_\infty&\lesssim
            A_0 H_D(\|e_A\|_\infty+\|e_B\|_\infty)+A_0^3 H_D^3 .
 \end{aligned}
$$
由 (8)、(10)，所有 $D\preceq C$ 的偶部有
$$
        \|e_D\|_\infty
             \le C_\kappa L_D+C' A_0^2 (K H^2)_D
             \le (C_\kappa'+C'' A_0^2\zeta) H_D .
$$
将第一项上盖代入奇部时，由 (9) 及直接父子的 $W$ 可比，
$$
      \sum_{D\preceq C\ \text{非叶}}
                W(C,D)H_D(L_A+L_B)
                                     \lesssim_\epsilon\zeta H_C .
$$
对第二项，子盒 $A$ 满足
$$
    H_D (K H^2)_A\lesssim
                 H_D^{3/2}[(K H^3)_A]^{1/2}
$$
因为 $(K H)_A\lesssim H_A\lesssim H_D$。子盒 $B$ 同样。仍用直接父子的 $W$ 可比，再用 Cauchy 和 (4)，总和至多 $C'\zeta^2 H_C$。故
$$
       \|o_C\|_\infty
          \le (C_\kappa+C_{\epsilon,\kappa} A_0\zeta+
                                   C' A_0^3\zeta^2)H_C .
$$
先固定 $A_0$ 使初始两份常数合用，再对固定 $\epsilon$ 取 $\zeta$ 充分小，归纳闭合。

每次试验固定后，树和保留集合固定，在这一有限表上取充分晚的格距。所有保留源到所有所需壁都有正距，按格点取整切面及盒即可。空盒无源时消息严格为零。所有用到的单盒和双盒几何估计只在有限多个固定尺度比较格上与连续的 $g$，常数允许预留固定余量。格上可对 $0\le t\le t_0$ 一致操作，必要时先取有限自由宿主，再通至无限自由原格。由整条线的非零性和 Lee–Yang 及根的紧开传递，得 $F(v)\le1/t_0=1-\kappa/2$。这里只把整窗首根传到连续极限，未将连续场当作具有给壁 Markov 性的随机场。

## 恢复全部团

保留集合只有有限多种可能。按 (3)，$E_{\rm tree}v\ge (1-C_\theta\epsilon)f$ 逐点成立。因此由首根的凸性、单调性及齐次性，
$$
       (1-C_\theta\epsilon) F(f)\le F(E_{\rm tree}v)
                        \le E_{\rm tree} F(v)\le1-\kappa/2 .
$$
取 $\epsilon$ 使 $C_\theta\epsilon<\kappa/2$ 即证 (1)。不需要一次树实现同时完全避开每个团，也不会用团数乘舍弃概率。

若在共同短距比较的首根最优列上满足 (1) 的几何条件及铺开后首根趋零，则可选一枚原团保留极限最优值。只需在较小一侧 $Z$ 选近最大单团，较大一侧 $W$ 由同窗序和单调性自动夹住。若每枚团按自身尺度重标度后都有[单侧局部余量](../walk/budget.md#单侧局部余量给出首根的统一严格性)，此种列随即排除。本页并未涵盖铺开窗本身仍有正首根倒数的集体作用。
