# 两个时刻的正关联消去远处记录

目标是[二次权底态的局部问题](../ground/cone.md)中内片和任意远处记录的联合逼近。取[递增类][order]在面二次空间的闭包。用[任意实场赔率 (3)][odds]、[滑动幂 (2)][upper]、[片迹投影 (2)][patch]及[整面强逼近 (7)][sharp]。下列结论对所有实际切线统一，允许只对二次范数有上盖。

## 一条不等式

$P_t=e^{-tA}$ 为真实面半群，$\Pi_E$ 为条件到面片 $E$ 的投影。固定有界开矩形或有限个此类矩形的并 $S$。$O_R$ 为半宽 $R$ 的原点方片外部，$R$ 充分大。令 $G$ 属于递增类闭包，$\|G\|_2\le M$。取 $t>0$，设
$$
        H=\Pi_{S\cup O_R}G,\qquad
        d_t(G)^2=\langle G,(1-P_t)G\rangle .
$$
则有
$$
 \boxed{\quad
  \|G-\Pi_S G\|_2^2
       \le 3\|G-H\|_2^2+2d_t(G)^2
            +C_{S,t}\big(\operatorname{Var}(\Pi_{O_R}G)+R^{-\alpha} M^2\big).
       \quad}                                                       \tag{1}
$$
这里 $\alpha>1/2$ 取磁滑动幂下端。常数允许随 $t$ 趋零而变坏。**无需** $G$ 的上确界与参数无关。$O_R$ 没有被换成相距有限的几个小片。

## 在原格分开两组记录

先在原格，时间 $t$ 取相应格层。可先用有界递增格面柱函数。记 $a,a'$ 为 $S$ 在时刻 $0,t$ 的记录，$b,b'$ 为 $O_R$ 在相应两层的记录。$H=H(a,b)$ 可取逐位递增版本，因为给出这些记录后其余自旋的条件律随机递增。$H(a',b')$ 是同一函数的时间平移。

用 $\mu_2,\nu_2$ 分别表 $(a,a')$、$(b,b')$ 的联合律，单层边际记作 $\mu,\nu$。记 $\mathsf P$ 为四张表的实际联合律。由[任意实场赔率 (3)][odds]及[滑动幂][upper]，
$$
    \left|\frac{d\mathsf P}{d(\mu_2\otimes\nu_2)}-1\right|
                       \le C_{S,t} R^{-\alpha}=:\epsilon_R,\qquad
               \mu_2\le C_{S,t}\,\mu\otimes\mu .
                                                                    \tag{2}
$$
第一式将两个时刻的整份内片作为一组，远处两个时刻全部合为另一组。第二式因内片的两个副本隔着时间距 $t$，其直径与间距之比固定。常数对充分细原格一致。无穷外表先用有限子表再用条件鞅收敛。以下取 $\epsilon_R\le1/2$。单层的联合律与 $\mu\otimes\nu$ 同样满足第一式。

在单层边际积下定义
$$
          m(a)=\int H(a,b)\,d\nu(b),\qquad
          n(b)=\int H(a,b)\,d\mu(a).
$$
故
$$
       \|H\|_{L^2(\mu\otimes\nu)}^2\le2M^2,\qquad
       \|n-\Pi_{O_R}G\|_{L^2(\nu)}\le \sqrt2\epsilon_R M .           \tag{3}
$$
后式先用 $\Pi_{O_R}H=\Pi_{O_R}G$，再用条件密度与一之差的上盖及 Cauchy。

## 只对内片的联合律作一次上盖

固定任意两份 $a,a'$，令
$$
       C(a,a')=\int H(a,b)H(a',b')\,d\nu_2(b,b')-m(a)m(a').
$$
由于两函数分别是各自远表的递增函数，对原来两个时刻的联合边际 $\nu_2$ 用 FKG，得 $C(a,a')\ge0$。两份内片参数可以不同。由 (2) 的第二式，
$$
 \begin{aligned}
   \int C(a,a')\,d\mu_2
       &\le C_{S,t}\int C(a,a')\,d\mu(a)d\mu(a')\\
       &=C_{S,t}\operatorname{Cov}_{\nu_2}(n(b),n(b'))
                       \le C_{S,t}\operatorname{Var}_{\nu}n .
 \end{aligned}                                                       \tag{4}
$$
这里不必把 $H$ 在内片变量上作有限秩近似。把 $m(a)m(a')$ 积回 $\mu_2$ 用 Cauchy 得至多 $\|m\|_{L^2(\mu)}^2$。再用 (2) 的第一式及 (3) 转回实际联合律，误差至多 $2\epsilon_R M^2$，故
$$
          \langle H,P_t H\rangle
            \le \|m\|_{L^2(\mu)}^2+
                 C_{S,t}\big(\operatorname{Var}(\Pi_{O_R}G)
                                           + R^{-\alpha}M^2\big).   \tag{5}
$$
同样地 $\|m-\Pi_S H\|_{L^2(\mu)}\le\sqrt2\epsilon_R M$。用 $\Pi_S H=\Pi_S G$ 代回 (5)，得到
$$
         \|H-\Pi_S G\|_2^2
            \le d_t(H)^2+C_{S,t}\big(\operatorname{Var}(\Pi_{O_R}G)
                                            +R^{-\alpha} M^2\big).
$$
最后用 $d_t(H)\le d_t(G)+\|G-H\|_2$，因 $0\le P_t\le1$。与 $\|G-H\|_2^2$ 作正交加法，得到 (1)。以上原格式只需有限个有界递增柱读数时可先在有限图作实际条件 FKG，再取无限格。也可对给定无限格记录用保序 Gibbs 核，或先对 $O_R$ 取有限穷尽；(2) 的上盖在此穷尽中不变。

## 切线及变化的切线

对固定 $S,t,R$ 和每一条切线，沿相应的实现列传递 (1)。$G$ 先取[递增类][order]中的有界强逼近读数。格上的不等式可对有界递增整层函数用有限片条件平均和二次鞅收敛得到。再按[片迹投影 (2)][patch]及投影压缩传递 $\Pi_{O_R},\Pi_{S\cup O_R},\Pi_S$，按[整面强逼近][sharp]传递正时间差。只传最后的不等式，无需给异层的任意外表选择共同的单调版本。最后以二次连续性取递增类闭包，即得 (1)。

因此对 $X_j\to X$ 上二次一致有界的此类 $G_j$，若
$$
 \begin{gathered}
      \lim_{t\downarrow0}\limsup_j d_t(G_j)=0,\qquad
      \lim_{R\to\infty}\limsup_j\operatorname{Var}(\Pi_{O_R}G_j)=0,\\
      \lim_{j\to\infty}\|G_j-\Pi_{S\cup O_R}G_j\|_2=0
                       \qquad(R\text{ 固定且充分大}),
 \end{gathered}
$$
则
$$
                       \boxed{\quad \|G_j-\Pi_S G_j\|_2\to0 .\quad} \tag{6}
$$
取极限时先送 $j\to\infty$，再送 $R\to\infty$，最后送 $t\downarrow0$。$d_t(G_j)^2\le M\|(1-P_t)G_j\|_2$。以上上极限对有任意充分大的 $R$ 的一列成立也足够。

再说明 (6) 如何给共同面柱的强预紧。取 $V_j=\Pi_S G_j$。对每个固定 $t>0$，$P_tV_j$ 强预紧。可沿每个 $X_j$ 的原格实现列作对角选取，约定见[底态稿的跨切线次序][diagonal]。在原格，对支持于固定 $S$ 的有界输入，用[整面强逼近 (7)][sharp]将高度 $t$ 的该输入传至零层预测，取联合收敛的子列。对只有二次上盖的输入，截掉幅度 $>k$ 的余项 $W_j$，则
$$
     \|P_t W_j\|_2^2=\langle W_j,P_{2t}W_j\rangle
                   \le C_{S,t}(E|W_j|)^2\le C_{S,t}M^4/k^2
$$
由 (2) 的第二式。这与[局部预紧稿][compact]的正时间步骤相同。对角时 $V_j$ 可先在各自的 $S$ 内用有界连续面柱逼近，再选实现列中的格距，保留输入二次上盖、预测的范数和前 $j$ 个共同测试的配对。由 $d_t(V_j)\le d_t(G_j)+\|V_j-G_j\|_2$ 和 $\|V_j-P_t V_j\|_2\le d_t(V_j)$，对趋零时间依次取子列，得到 $G_j$ 的二次强预紧。若原列已有同一弱极限，即为强收敛。由[片迹强逼近][patch]，所得极限仅由 $S$ 内的面资料决定。

本页的局部结论要求每个固定中间环都可略去。未单由能量的一致上盖推出此条件。

[order]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/strict.md
[odds]: ../../box/posterior.md
[upper]: ../../rigidity/upper.md
[patch]: ../../fk/subplane.md
[sharp]: ../../fk/sharp.md
[diagonal]: ../../harnack/rotation/ground.md
[compact]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/patch.md
