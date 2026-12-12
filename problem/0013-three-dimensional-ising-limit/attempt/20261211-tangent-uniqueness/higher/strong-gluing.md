# 强黏合的正响应与稠密降温的界限

这里问[两格宽稀疏黏合](sparse-gluing.md)在强度送大后能否仍保留两张原临界边际。采用该页的 $\lambda_i,b,K,p$ 和全部记号。

**结论。** 只要磁系数为正且两层作用相当，即使强度缓慢送大，两层各自都有一张远处磁窗的方差比原值至少大一个固定常数。任意局部调节在维持同样的磁系数后，无法消掉这笔增量。进一步在固定格宽比、格点接线的情形，将其中一层或两层在整个固定物理盒内的原键降低至多 $R^\zeta/\chi_R$，$\zeta>0$ 足够小，同一增量仍在。本页没有排除更强的降温或非局部归一。

## 任意格宽比的边际方差增量

设 $b\to0$，且有固定 $c_*>0$ 使
$$
    K\ge1,\quad
    N q(R_\ell)/q(r_\ell)\ge c_* K\quad(\ell=1,2),\qquad
    \lambda_i\sqrt{q(r_1)q(r_2)}\ge c_*\quad(1\le i\le N).
$$
允许 $K$ 有界或 $(1+K)^{1/(1-p/3)}=o(\log(1/b))$。记 $P_D$ 为在原两独立层上乘 $\prod_iD_i$ 再归一的概率律。对每层均有一个固定的非负光滑紧支函数 $f$，支撑与单位立方有正距离，令
$$
        X_\ell=\frac{\sum_z f(z/R_\ell)\sigma_z^{(\ell)}}
                          {R_\ell^3\sqrt{q(R_\ell)}} .
$$
有与格宽及强度无关的 $c>0$ 使
$$
                   E_{P_D} X_\ell^2\ge E X_\ell^2+c.                 \tag{1}
$$
两边均值由同时翻号为零。这里比较同一临界规范下的二阶矩。

用[稀疏黏合 (2)](sparse-gluing.md)将 $D_i$ 替换成全接线代表
$$
              W_i(t_i)=1-t_i+t_i\,\mathbf1_{A_i}/\Pr(A_i),
              \qquad t_i=\lambda_i/(M_1M_2)\in[c_0,1] ,
$$
其中 $A_i$ 指该接点的两盒全部同号，$M_\ell$ 为对应全正磁系数。$E X_\ell^2$ 一致有界，故原分母和含 $X_\ell^2$ 的分子都只变 $o(1)$。代表的分母至少一。若代表的分子除以分母已有 $E X_\ell^2+2c$ 的下界，则将这个固定有界目标乘分母再比较，便得 (1)，不必事先上盖强黏合分子。

对代表，二阶矩随各 $t_i$ 非减。因为 $t_i<1$ 时 $W_i(t_i)$ 正比于 $\exp(v_i\mathbf1_{A_i})$，其中 $v_i\ge0$ 递增，$\mathbf1_{A_i}$ 展开为非负系数的自旋单项式之和。铁磁多自旋相互作用的 GKS 即可。具体地，对任意这种相互作用，协方差用独立两副本的两个差的乘积表示，改用 $(\sigma+\tau)/2,(\sigma-\tau)/2$。每个单项式的和与差在这两组变量中均有非负展开，公平独立先验下各单项均值非负，因此协方差非负。$t_i=1$ 由极限。将所有 $t_i$ 降至 $u=v/K$，$0<v<c_0/2$ 稍后固定，此时配分分母至多固定常数，因为[稀疏黏合的逐子集估计](sparse-gluing.md)在大小 $k$ 的项多一个 $u^k$，有效参数为 $u K$。

以下只看第一层，第二层相同。令 $E_{i\ell}$ 表第 $\ell$ 层小盒全同号，写
$$
    A_{i\ell}^0=\mathbf1_{E_{i\ell}}/\Pr(E_{i\ell}),\qquad
    A_{i\ell}^1=\sigma^{(\ell)}_{o_{i\ell}} A_{i\ell}^0 .
$$
两者均有非负自旋单项式展开，且
$$
             \mathbf1_{A_i}/\Pr(A_i)=
                   A_{i1}^0 A_{i2}^0 + A_{i1}^1 A_{i2}^1 .
$$
在单位立方的一张面上取相距固定正数的两点。在这两点各自内侧距离 $\delta$ 附近取边长 $\delta/4$ 的小接点立方 $P,P'$，外侧对称位置取同样小的测试立方 $V,V'$。取 $f$ 支撑在两个外立方中，在两者各有一块固定正体积的区域为正。$\delta>0$ 固定充分小，各内立方含至少 $c_\delta N$ 枚接点，因 $K\ge1,\ b\to0$ 强制 $n\to\infty$。

若 $i\in P,j\in P'$，$x/R_1\in V,\ y/R_1\in V'$，则
$$
 \begin{aligned}
   E[\sigma_x^{(1)} A_{i1}^1]&\ge c q(\lfloor C\delta R_1\rfloor)/\sqrt{q(r_1)},\\
   E[A_{i\ell}^1 A_{j\ell}^1]&\asymp q(R_\ell)/q(r_\ell).
 \end{aligned}                                                       \tag{2}
$$
第一式是该盒全正时的磁化，由[单端系数逼近](corridor.md)和 $M_1\asymp1/\sqrt{q(r_1)}$。第二式的上界用[两盒相对混合](../fk/mixing.md)。下界需保留两段磁腿的大小。两盒分别收缩为自由点，二点至少为两盒分别单独钉正所产生的磁腿在中间体盒的二访下界。具体取一块含 $\asymp R_\ell^3$ 个站、与两盒均距 $\asymp R_\ell$ 的中间盒。由 GKS，两条腿在此各处均至少 $c q(R_\ell)/\sqrt{q(r_\ell)}$，由[两接线比较 (4)](../core/hit.md)均至多对应上界。中间盒内部二点行和至多 $C R_\ell^3 q(R_\ell)$，在每个点周围取小固定倍 $R_\ell$ 的完整盒用[外部延拓 (2)](../harnack/extension.md)，远点部分也可由全正钉两盒、GHS 后的全格二点加磁化积上盖。代入[二访式 (4)](../harnack/local.md)即得接线二点至少 $c q(R_\ell)/q(r_\ell)$。乘两盒全同号事件的联合密度比（由 GKS 至少一）给所需下盖。

在 $\operatorname{Cov}(X_1^2,\prod_i W_i(u))$ 中按 $u$ 展开，三阶及以上项的绝对值之和由[逐子集界 (4)–(5)](sparse-gluing.md)至多 $C_\delta v^3$。一次项由 GKS 非负。对于二次项，写
$$
             W_i(u)-1=u\,[A_{i1}^0 A_{i2}^0-1+A_{i1}^1 A_{i2}^1].
$$
混合奇偶项由第二层翻号为零。两个偶括号贡献的总绝对值至多 $C_\delta v^2 b^\gamma$，由[稀疏黏合 (4)](sparse-gluing.md) 对权 $A_{i1}^0 A_{i2}^0$ 与一作比较，仅取 $k=2$。两个奇乘积的贡献由 GKS 全部非负。只在其中保留 $i\in P,j\in P'$ 和 $x/R_1\in V,y/R_1\in V'$。用 (2)
$$
 \begin{aligned}
  &\operatorname{Cov}
      (\sigma_x^{(1)}\sigma_y^{(1)}, A_{i1}^1 A_{j1}^1)\\
  &\quad\ge E[\sigma_x^{(1)}A_{i1}^1] E[\sigma_y^{(1)}A_{j1}^1]
                     -G(x,y)E[A_{i1}^1 A_{j1}^1]\\
  &\quad\ge (c\delta^{-2}-C)\,\frac{q(R_1)^2}{q(r_1)} .
 \end{aligned}
$$
末步用 $q(\lfloor C\delta R_1\rfloor)\gtrsim\delta^{-1} q(R_1)$，两内立方的相互距离有与 $\delta$ 无关的正下界。选定足够小的 $\delta$ 后，乘第二层 $E[A_{i2}^1 A_{j2}^1]$，按测试窗求和并乘 $u^2$，得到至少
$$
     c_\delta u^2 N^2\,\frac{q(R_1)}{q(r_1)}
                            \frac{q(R_2)}{q(r_2)}\ge c'_\delta v^2 .
$$
固定 $v>0$ 足够小使高阶误差低于一半，再令 $b\to0$。除以有界正分母得到 (1)。

## 固定格宽比时的全体热键

这里取 $r_1=r_2=1$，两层格宽比在固定紧子区间内，记 $R=R_1$。仍取 $K\ge1$，$b\to0$，$K$ 可按首节条件缓慢送大。先用全接线代表 $W_i(t_i)$ 定义 $P_W$。在任意固定物理盒中，每条原格最近邻键可各自降低 $\delta_e\ge0$，写
$$
                  0\le\delta_e\le R^\zeta/\chi_R,\qquad
                  \chi_R\asymp R^3 q(R).
$$
两层都允许改动。以 $P_W^-$ 表按这些键倾斜后的黏合法，即在 $P_W$ 上乘 $\exp(-\sum_e\delta_e\sigma_e)$ 再归一，其中 $\sigma_e$ 是该层相邻自旋乘积。则某个固定 $\zeta>0$ 下有
$$
                   \mathsf D(P_W\Vert P_W^-)\longrightarrow0.        \tag{3}
$$
还可在保留远窗平方响应的意义下把 (1) 传给 $P_W^-$，见末节。该结论允许热改动与接点同处一个物理盒，热键的数目可为 $O(R^3)$。

### 仅热键的指数矩

取 $\alpha>0$ 足够小，使
$$
         p+\alpha<3/2
$$
且 $\alpha$ 不大于[偶融合](../fk/fusion.md)的幂。令 $e$ 是任一层的一条原键，$B_e=\sigma_e-E\sigma_e$。对该键周围距离至少 $l$ 的全部报告作条件化时，因层独立，
$$
           |E[B_e\mid\text{外部}]|\le C q(l)\,l^{-\alpha}
                                    \qquad(l\ge1).                  \tag{4}
$$
有限小 $l$ 直接用常数。这只需一盒对任意外部图样的偶估计。

取 $a_e$ 为任意有号实系数，$|a_e|\le C_0R^\zeta/\chi_R$，记 $\Delta=\max_e |a_e|$。若 $0<\zeta<\alpha$，有
$$
                       E\exp(\sum_e a_e B_e)=1+o(1).                \tag{5}
$$
先按层、键方向及键首站坐标模固定整数 $m_0$ 分为固定个数的组，用 Hölder 逐组证明上盖，组数乘系数只改 $C_0$。同一组的键首站互距至少 $m_0$，取 $m_0$ 足够大。因 $B_e$ 是二值中心化变量，可写
$$
       e^{a_e B_e}=E[e^{a_e B_e}](1+c_e B_e),\qquad |c_e|\le C\Delta .
$$
前因子总对数至多 $C R^3\Delta^2\to0$，由 $q(R)\gtrsim R^{-p}$ 及 $p+\zeta<3/2$。展开剩下乘积，取 $k$ 枚键，按首站间物理最近邻距离 $\rho_e$（截在一）取不交缓冲。给定外部，$k$ 处独立。用[稀疏黏合 (1)](sparse-gluing.md)的二点比较和 (4)，每一处费用至多
$$
            C \Delta\, q(R) R^{-\alpha}\rho_e^{-p-\alpha}.
$$
用[最近邻乘积求和 (5)](sparse-gluing.md)，网格扩至固定物理盒只改常数，且 $p+\alpha<3/2$。全部非空子集的费用至多
$$
        \sum_{k\ge1}\frac{(C R^3\Delta q(R) R^{-\alpha})^k}
                                {(k!)^{1-(p+\alpha)/3}}=o(1).
$$
Jensen 给下界一，证明 (5)。

### 黏合后插入一条热键

令 $\Psi(K)=\exp(C(1+K)^{1/(1-p/3)})$，各次使用可增大 $C$。对所取物理盒有
$$
             \sum_e |E_{P_W}\sigma_e-E\sigma_e|
                   \le C\,\chi_R R^{-\alpha}\Psi(K) .              \tag{6}
$$
展开 $\prod W_i$，取非空接点子集 $I$，$k=|I|$，沿用[稀疏黏合](sparse-gluing.md)的 $\rho_i$。取 $e$ 的首站物理位置 $x$，离它最近的所选接点为 $i_0$，令
$$
   z=\max(R^{-1},\min(1,\min_{i\in I}|x_i-x|_\infty)).
$$
除 $i_0$ 以外的接点与 $x$ 距离至少 $\rho_i/2$（取整只损害固定常数），可保持原不交小盒。$z\ge C_0/R$ 时对热键取物理半径 $c z$ 的缓冲，对 $i_0$ 取 $c\min(z,\rho_{i_0})$，$c$ 固定充分小，$C_0$ 足够大。按层给定所有缓冲以外报告，(4) 使热键费用至多 $C q(R)R^{-\alpha}z^{-p-\alpha}$。接点 $i_0$ 由[单接点估计 (3)](sparse-gluing.md)至多比原先的 $C(K/N)\rho_{i_0}^{-p}$ 多付 $C z^{-p}$。

若 $z<C_0/R$，将热键与 $i_0$ 放在同一固定格宽的盒内，给这一整组付常数。$W_i$ 在 $r_\ell=1$ 时一致有界，因为全同号事件至少有固定正概率。上段所给两项费用乘积在此范围至少为固定正数，由 $q(R)R^p\gtrsim1$ 及 $K/N\gtrsim q(R)$，故两个情形均有
$$
  \left|E[B_e\prod_{i\in I}(W_i-1)]\right|
       \le C q(R) R^{-\alpha} z^{-2p-\alpha}
                         (C K/N)^k\prod_{i\in I}\rho_i^{-p}.
$$
在固定物理盒中 $\sum_e z^{-2p-\alpha}\le C k R^3$，按每枚可能的最近接点分别求和即可，因 $2p+\alpha<3$。再用[最近邻乘积求和](sparse-gluing.md)及分母至少一，证明 (6)。

### 降温的相对熵

记 $Y=\sum_e\delta_e\sigma_e$，$Z_W=E\prod W_i\ge1$。因降温后仍是铁磁原键，且 $\prod W_i$ 展开系数非负，GKS 给 $E_{P_W}e^{-Y}\le E e^{-Y}$。于是
$$
 \begin{aligned}
   0\le\mathsf D(P_W\Vert P_W^-)
         &= E_{P_W}Y+\log E_{P_W}e^{-Y}\\
         &\le (E_{P_W}Y-EY)+\log E e^{-(Y-EY)}\\
         &\le C R^{\zeta-\alpha}\Psi(K)+o(1)\to0 .
 \end{aligned}
$$
这里用 (5)、(6)，且 $b\gtrsim1/R$ 保证 $\Psi(K)=R^{o(1)}$。这证明 (3)。

### 保留方差增量

取 $0<\zeta<\alpha/2$。上面的 (5) 误差为 $O(R^3\Delta^2+R^{\zeta-\alpha})$，故 (3) 的左边按固定正幂消失。由[逐子集估计](sparse-gluing.md)对外部非负测试 $X_\ell^4$ 的上盖和原格 Wick 估计，有
$$
                         E_{P_W} X_\ell^4\le C\Psi(K)=R^{o(1)}.
$$
用 $P_W-P_W^-$ 的正部和 Cauchy，
$$
 E_{P_W} X_\ell^2-E_{P_W^-} X_\ell^2
      \le (E_{P_W}X_\ell^4)^{1/2}\|P_W-P_W^-\|_{\rm TV}^{1/2}=o(1)
$$
末步用 Pinsker。于是 $P_W^-$ 仍有 (1) 中的固定正增量。这里不需要未经证明的冷后高矩估计。

这一障碍已适用于真实正竖键。若只在两个中心自旋间加非负键，取 $W_i=1+t_i\sigma^{(1)}_{o_{i1}}\sigma^{(2)}_{o_{i2}}$，$t_i$ 为该键强的双曲正切。此时 $r_\ell=1$，有效系数恰为 $t_i$，因为 $E[L_{i\ell}\sigma^{(\ell)}_{o_{i\ell}}]=1$。直接用首节的代表比较得 (1)，而 (3)–(6) 只需这些实际权的非负展开、同时翻号及一致有界性，故仍成立。全空间降温另用下一节的比较。

## 真实竖键配合全空间降温

对上节末尾的真实正竖键，现在允许两层分别在全空间逐边降低 $\delta_e\le R^\zeta/\chi_R$。$\zeta$ 可减小到[温度窗口](temperature.md)允许的范围。固定格宽比，仍取 $N q(R_\ell)\asymp K\ge1$，$t_i$ 有固定正下界。若 $b\to0$，则自由态的 (1) 仍成立。这里无需 $K$ 缓慢增长，因为可直接降低竖键到 $u=v/K$。

确实，先将竖键撤去，记两层冷后零场自由态的二点为 $G^-_\ell$。由[温度窗口](temperature.md)，原规范下任一固定磁窗的二阶矩改变量为 $o(1)$。对于固定 $0<c_1<c_2$，有
$$
                 G^-_\ell(x,y)\ge c q(|x-y|_\infty)                 \tag{7}
$$
于 $c_1R_\ell\le |x-y|_\infty\le c_2R_\ell$，常数与 $c_1,c_2$ 无关，所需网格起点可依赖它们。逐边降温由 GKS 下盖到齐次最冷温度的自由态。齐次自由态满足同样的格面反射比较。任取该区间中 $l=|x-y|_\infty$，下盖可取最冷模型的轴向 $q^-(3l)$。在两片相距 $4l$、半径 $l/8$ 的光滑非负窗上，最冷协方差由[温度窗口](temperature.md)与原值只差 $o(q(l))$，窗按总权一计算，误差在上述区间一致，因为可以直接把 $l$ 作为半径。原值由[原格二点比较](bootstrap.md)至少为 $c q(l)$。最冷值又至多 $q^-(3l)$，即证 (7)。

上盖统一用 $G^-_\ell\le G$。取实际竖键权 $1+u\sigma_i^{(1)}\sigma_i^{(2)}$，角标 $i$ 代表各层接点中心。配分分母的大小 $k$ 展开项之和至多
$$
               \frac{(C u N q(R_1))^k}{(k!)^{1-p/3}} .
$$
因为两层正自旋矩均由原临界矩上盖，可直接用[逐子集估计](sparse-gluing.md)。协方差的展开全部项非负，逐层对取到的标记乘积使用 GKS 即可。只取一对接点 $i\in P,j\in P'$。对外窗的 $x,y$，由 (7) 与 GKS，
$$
      \operatorname{Cov}_1^-(\sigma_x\sigma_y,\sigma_i\sigma_j)
         \ge G_1^-(x,i)G_1^-(y,j)-G_1^-(x,y)G_1^-(i,j)
         \ge(c\delta^{-2}-C) q(R_1)^2 .
$$
乘第二层 $G_2^-(i,j)\ge c q(R_2)$，依首节同样求和给正增量。用 GKS 将 $u$ 加回给定的真实竖键，并用冷后原两层各自的磁窗方差差为 $o(1)$，即得 (1)。故在全空间原键上作此量级的调整也无法抵消强正竖键的方差增量。
