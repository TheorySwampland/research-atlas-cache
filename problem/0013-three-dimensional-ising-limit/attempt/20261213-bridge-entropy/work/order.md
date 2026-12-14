# 递增局部仪器不会只剩较高的奇通道

## 1　量化结论

只在题定临界原格上工作。记 $q_s=G(0,se_1)$，$g_s=\sqrt{q_s}$，$B_s$ 是最大范数盒。令
$$
              \ell(F)=\lim_{y\to\infty}\frac{E[F\sigma_y]}{G(0,y)} .
$$
沿用 t13s [有号首项 (1)–(2)][sign]、[双层局部比较 (2)–(3)][sector]、[内点 Harnack (1)、(4)][har]、[单端接线][hit]、[两端接线 (2)][mix] 和 t13v [有序翻转 (1)–(4)][order] 各自的候选输入。特别使用 $g_L/g_s\le C(s/L)^a$，$a>0$、固定倍径比较和 $\sum_{|x|\le s}q_{1\vee|x|}\lesssim s^3q_s$。下文的增量估计相对于可能任意小的磁化差。

若 $F$ 递增、只读 $B_s(0)$，则对 $|z|_\infty=R\ge C_0s$，
$$
       0\le E[F\sigma_z]\le C q_R\,\ell(F).                         \tag{1}
$$
因此对任意只读 $B_s(z)$ 的 $H$，有
$$
       |\operatorname{Cov}(F,H)|
            \le C\,E|H|\,q_R\,\ell(F)/g_R .                         \tag{2}
$$
这里和下文可增大 $C_0$，常数都不依赖 $F,H$。允许先把两处私有随机数分别平均，只要求第一处均值递增。与有号首项的差别是 (1) 没有加性误差。特别，若一列有界递增仪器满足 $g_s\ell(F_s)\to0$，它同每个充分远的固定倍距有界仪器的相关都趋零。

## 2　任意符号内壁向外翻转

在大自由盒内，把 $B_s$ 的表固定，比较一枚边界站 $b$ 从负到正的两个外域条件律。令 $\Delta_x$ 为外点磁化差。取 $|w|_\infty=L\ge 4R$。证明在外盒充分大时
$$
                      \Delta_w\ge c(q_L/q_R)\Delta_z .             \tag{3}
$$
外盒大小可依赖 $s,R,L$。翻转内点两侧皆零。对一张任意有号内壁，这里没有把它当作零场源。

与[有序翻转][order]相同，把两侧独立自旋分成分歧域 $D$ 和一致域 $E$，各作双倍键 FK。$b$ 是唯一分歧端子，其余端子均在 $E$。不读内壁的内部边。无号记录先用 $E$ 端全正的参照律，再条件于不同指定号的 $E$ 端之间无实键连接的事件 $\mathcal A$。参照律按 $D$ 增、$E$ 减正关联，$\mathcal A$ 递增。$\Delta_x/2$ 是此条件下 $b$ 经 $D$ 实键到 $x$ 的概率。令 $V$ 包含所有 $E$ 端及它们接到的完整 $E$ 簇。

对固定充分大的 $M$，参照律有 $\Pr(V\subset B_{Ms})\ge1/2$。确实先在外圈给定外部无号记录，将外端全部改为同色 $E$ 并收为一点，内端也全部改为 $E$ 并各自接线为一个内点。用[分区单调性][sector]，两端仍分开。两端实连接概率至多是单层两接线端二点 $d$ 对应的 $2d/(1+d^2)$，由两副本强制两端分别同号得到。这里使用实键路径，上盖时在环内作事前固定，外记录对边界的约束由最大接线条件支配。由[两端接线][mix]，$d\le C g_{Ms}/g_s$。常数格数的半径调整无影响。因此由正关联，
$$
 \Pr(b\leftrightarrow_D z,\ V\subset B_{Ms}\mid\mathcal A)
           \ge\tfrac12\Pr(b\leftrightarrow_D z\mid\mathcal A).
                                                                    \tag{4}
$$
这一步在条件化前用正关联。

给出 $V$ 和所揭实键，$\mathcal A$ 已确定。按[双层图][sector]，反转第二份自旋后，余图为零场铁磁双层图，跨删域边只在余端增添层间铁磁键。两层在 $b$ 合为一点。记二点为 $Q$，则条件连接率等于 $Q(b,x_1)$，下标一表示第一层。以下限于 (4) 左侧的好记录，取 $C_0$ 远大于 $M$。

在 $z$ 周围第一层取半径 $c_0R$ 的小盒 $J$，$c_0$ 固定且充分小。用[双层局部比较 (3) 前后的论证][sector]，对 $i\in J$，
$$
 Q(b,i)\asymp Q(b,z_1),\qquad Q(i,w_1)\asymp Q(z_1,w_1),\qquad
                  \sup_i\sum_{j\in J}Q(i,j)\lesssim R^3 q_R .
$$
所需的大缓冲完整，外图任意铁磁，局部上盖可先接线外圈再用 GHS 和正壁磁化上盖。还要一个长腿下界 $Q(z_1,w_1)\gtrsim q_L$。保留第一层，把 $B_{2Ms}$ 整盒挖去，其余原格键保留。此图二点不小于原自由盒二点减去 $m(z)m(w)$，其中 $m$ 是把该孔全钉正后的单层磁化。理由是先把孔收为一点使原二点增加，条件于该点为正，截断二点按 GHS 不超过去孔二点。由[单端接线][hit]，
$$
             m(z)m(w)\lesssim q_R q_L/q_{2Ms}.
$$
取足够大的 $C_0$，使这个损失小于 $c q_L/2$。原自由盒充分大时有 $c q_L$ 下盖，所需长腿得证。

用[二访不等式 (4)][har]，在双层图上取两端 $b,w_1$，权为 $\mathbf1_J$。写 $U=Q(b,z_1),\,V'=Q(z_1,w_1)$，则
$$
        (|J| U V')^2\lesssim
                 Q(b,w_1) U V' |J| R^3 q_R .
$$
故 $Q(b,w_1)\gtrsim U q_L/q_R$，零项也允许。对好记录平均，用 (4) 即得 (3)。

## 3　回到任意递增函数

(3) 表示给定 $B_s$ 后 $\sigma_w-c(q_L/q_R)\sigma_z$ 的条件均值递增。与 $F$ 用 FKG，再耗尽并沿轴令 $L\to\infty$，即得 (1)。要证 (2)，在 $z$ 周围取半径 $\lfloor R/3\rfloor$ 的内盒，给定其边界。由[有序翻转 (1)][order]和 $|\ell(H)|\le C E|H|/g_s$，条件均值 $E[H\mid\partial]$ 的增量绝对值至多 $C E|H|/g_s$ 乘中心磁化增量。加减相应倍数的中心条件磁化得到两份递增函数。由 Markov 性 $F$ 和内盒读数给定边界后独立，$F$ 的条件均值也递增。对边界用 FKG 后得到
$$
 |\operatorname{Cov}(F,H)|\le (C E|H|/g_s) E[F\sigma_z]
                   \le C E|H|\,q_R\ell(F)/g_s .
$$
这还略强于 (2)，因为 $g_R\lesssim g_s$。证明完毕。

[sign]: ../../20261211-tangent-uniqueness/higher/signed.md
[sector]: ../../20261211-tangent-uniqueness/box/sector.md
[har]: ../../20261211-tangent-uniqueness/harnack/local.md
[hit]: ../../20261211-tangent-uniqueness/core/hit.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[order]: ../../20261211-ising-kac-fold/extremal/order.md
