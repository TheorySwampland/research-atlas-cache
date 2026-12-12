# 平方可和的分盒奖励与一棵固定薄树

本端 Lacia，ising-09。接[薄集 (1)–(10)](../diffuse/thin.md)、[联合代价 (1)–(4)](../diffuse/joint.md)、[实际损失下盖 (6)](../cosine/pairloss.md)和 01 端[薄树 (1)–(8)](../../20261211-c4-01-dilation-order/gauge/ring.md)、[代价 (1)–(5)](../../20261211-c4-01-dilation-order/gauge/cost.md)。上游保留候选状态。这里放宽层权的求和条件，并检验 01 原定的分支数。没有排除按照价格重新选择的薄树。

## 命题

沿用[薄集稿](../diffuse/thin.md)的记号。$r_j=2^{-j}$，$k_j=\sqrt{K_Y(r_j)}$，$y$ 为支在固定有界域内的非负有界体密度。令 $\mathcal P_j$ 为胞宽 $4r_j$ 的均匀平移网格。对任何**预定**的非负 $w\in\ell^2(\mathbb N)$，令
$$
       W(y)=\sum_{j\ge0} w_j k_j
                    \mathbb E\sum_{C\in\mathcal P_j} Q_Y(y_C)^2,
          \qquad y_C=y\mathbf1_C .
$$
在该稿 (1) 中用 $\theta W$ 作奖励，取 $\theta>0$ 充分小，可依 $\|w\|_2$。该稿结论 (2) 仍成立，即在其余参数、正极值及近极值列的同一选取顺序下，对极限控制测度 $\mu$ 的每份子测度 $0\le\nu\le\mu$，
$$
 \boxed{\qquad
       \sum_{j\ge0} w_j k_j\int\nu(B_{r_j}(z))\,d\nu(z)
                 \le C\big(|\nu|^2+P_Y(\mu,\nu,\nu)\big).
       \qquad}                                                      \tag{1}
$$
$P_Y$ 是磁荷三次损失的对称极化。若还加上[联合稿](../diffuse/joint.md)中的 $X$ 代价和 $Y$ 的慢增代价，同样只需在右端加上该稿 (4) 末行。一般权下先只断言二阶式，点态后果须按所选 $w$ 再检验。

## 单条路径的平方和

各层只用网格的边际分布，可以统一取同一份在边长 $4$ 立方中均匀的平移，使网格嵌套。对位置 $z$ 写
$$
      C_j=C_j(z),\qquad
      a_j=k_j Q_Y(y_{C_j}),\qquad p_j=b_Y(y_{C_j};z).
$$
几乎处处有
$$
      p_j\le \exp\left(-c\sum_{l\ge j}a_l^2\right),\qquad
                  \sum_{j\ge0}a_j^2 p_j^2\le C .                 \tag{2}
$$
在 $b_Y(y;z)\ge\zeta>0$ 的点还有 $\sum_j a_j^2\le C\log(1/\zeta)$。

固定 $j$，把 $y_{C_j}$ 按以 $z$ 为心的二进环 $2^{-s-1}<|\cdot-z|_\infty\le2^{-s}$ 分成 $v_s$，$s\ge j-2$，置 $b_s'=k_sQ_Y(v_s)$，$k_s$ 在所需负层按原公式定义。由[实际损失下盖 (6)](../cosine/pairloss.md)，
$$
                            p_j\le\exp(-c_1\sum_s (b_s')^2).
$$
原格式可以先只取有限枚环，在固定体密度上按[点标传递 (3)](../entropy/limit.md)及有限窗磁荷传递送格极限，半径取整损固定倍。若实现格宽不是二次幂，可直接在格上把每个物理环划入相交的格二进环，以次可加性和定倍比较控制，重叠数有界。源中心若在格上占一站，先用 GHS 删除。最后用 GHS 恢复未读入的环并扩大所取有限段。$C_l\subset C_j\cap B_{4r_l}(z)$，故
$$
             a_l\le C\sum_{s\ge l-2}
                         2^{-\alpha(s-l)_+}b_s'
                                      \qquad(l\ge j)
$$
由次可加性和滑动幂得到。几何卷积的平方和上盖给 (2) 首式。写 $A_j=\sum_{l\ge j}a_l^2$，则
$$
       2c a_j^2 e^{-2c A_j}\le e^{-2c A_{j+1}}-e^{-2c A_j}.
$$
固定有界密度的尾由质量和滑动幂几何可和，求和证明 (2)。最后一句在 $j=0$ 用 $b_Y(y;z)\le p_0$ 即可。这正是[祖先权 (9)–(10)](../../20261211-ising-c4-10-replica-coupling/tilt/ancestor.md)中指数望远镜在嵌套原胞上的简单形式。

## 一阶密度和二阶余项

任取一组层号 $I$，只在这些层求和的奖励记 $W_I$。对非负方向 $u$，有
$$
 \begin{gathered}
       0\le D W_I(y)[u]
          =2\int u(z)\mathbb E\sum_{j\in I}w_j a_j p_j\,dz
                   \le C\|w\mathbf1_I\|_2 |u| ,\\
             0\le W_I(y)\le C\|w\mathbf1_I\|_2 |y|.               \tag{3}
 \end{gathered}
$$
先用有限和及 (2)，再沿从零起的正线段积分。任意尾段的一阶项有共同上盖，因而传至无穷和，单方向导数也可先用割线。沿 $0\le u\le y$、$|s|\le1/4$，一、二阶导数的绝对值总和仍由 $C\|w\mathbf1_I\|_2 |y|$ 支付。确实按[正实部和 Harnack](../polar/contact.md)，单胞的导数均由 $C Q_Y(y_C)$ 上盖，对平方求导后用 (3)。故原稿的微替换及层尾传递用 $\ell^2$ 尾范数即可。按 (3) 取 $C\theta\|w\|_2\le\delta/8$，保留原来的逐点活跃下盖 $b_Y(y)\ge\zeta$ 在所选有上限极大点的源上成立。

[薄集稿 (9)–(10)](../diffuse/thin.md)的二阶下盖还需把负项对层求和。不能将每一 $a_j$ 都单独换成整盒常数。沿 $y_s=y+s u$，$0\le u\le y$，$|s|\le1/2$ 有
$$
 \begin{split}
  \tfrac12 k_j\,\partial_s^2 Q_Y((y_s)_C)^2
       \ \ge\ \mathbf1_{\{s\le0\}}\zeta^2 k_j |u_C|^2
                     -C k_j Q_Y(y_C)P_Y(y_C,u_C,u_C).
 \end{split}
$$
对负项按三枚标记积分。取其中一枚标记为 $z$，另两枚为 $z',z''$，相应加权系数上盖为
$$
      \sum_j w_j a_j(z)\mathbf1_{\{z',z''\in C_j(z)\}}
            \le \|w\|_2\left(\sum_j a_j(z)^2\right)^{1/2}
            \le C_\zeta\|w\|_2 .
$$
最后一步按 (2) 用源上的活跃下盖，三份积分都受 $y$ 支配。故所有负项合计至多 $C_\zeta\|w\|_2 P_Y(y,u,u)$。正项仍按同胞概率下盖。原稿对称差分、共同紧化和极限子测度的论证可原样使用，证得 (1)。[联合稿 (3)](../diffuse/joint.md)对其余 $X$ 项的二阶下盖不涉及 $w$，慢增项按该稿 (4) 处理。

## 排除 01 原定的薄树

取一份确定价格
$$
             w_j=\frac{1}{\sqrt{j+2}\,[\log(j+2)]^{5/8}} .
                                                                    \tag{4}
$$
有 $\sum w_j^2<\infty$、$k_jw_j\to\infty$。若用慢增项，取其次数 $q\ge4$，层权记为 $A_j\le j+2$。于是 $\sup_j A_j w_j^{q-2}<\infty$，且相邻 $w_j$ 可比。[联合稿末节](../diffuse/joint.md)的吸收仍成立。具体而言，在假定 $k_j\mu(B_{r_j}(z))\le a w_j$ 对所有 $j\ge l$ 成立的正质量集上，取 $a$ 足够小，三次项及新增项的尾在支撑于该集的子测度上合计至多为 (1) 左端的一半。一个位置的球扩大二倍只需把层号减一。故 (1) 左端至多为 $C_l|\nu|^2$。取该集内直径不超过 $r_m$ 的非零限制，左端至少为 $k_m w_m|\nu|^2$，令 $m\to\infty$ 矛盾。因而
$$
      \limsup_{j\to\infty} k_j\mu(B_{r_j}(z))/w_j\ge a
                        \qquad(\mu\text{ 几乎处处}) .                \tag{5}
$$

考察 01 端[原定分支数 (2)](../../20261211-c4-01-dilation-order/gauge/ring.md)。以 $i$ 记该稿的树代数，$l_i=-\log_2 r_i^{\rm tree}$ 记相应二进层号。该稿有
$$
       l_i\asymp i\sqrt{\log i},\qquad
       \sqrt{v_i}\asymp\frac1{\sqrt i\log i}
$$
当 $i$ 趋于无穷，常数可依起始代。$l_i\le j\le l_{i+1}$ 时该稿 (4) 给每一位置 $z$ 同一上盖 $k_j\mu(B_{r_j}(z))\le C/(\sqrt i\log i)$，因为 $Y$ 与 $X$ 的二点双向可比，且可以先扩大一倍球后传递弱极限。而 (4) 的 $w_j\asymp i^{-1/2}(\log i)^{-7/8}$。故
$$
       \sup_z k_j\mu(B_{r_j}(z))/w_j
                            \le C(\log i)^{-1/8}\longrightarrow0 . \tag{6}
$$
同理适用于该测度的任意固定有界非负倍密度。只要非零，都不满足 (5)，因此不能成为带这份价格的联合极限控制。该树本来只用于反测独立的强弱与成本上盖，并未声称自己是近极大列。

## 量词和祖先费用

(4) 排除的是先定的树。01 端[调整分支数后的检验 (1)–(5)](../../20261211-c4-01-dilation-order/gauge/reward.md)处理另一量词，即先给一份 $w\in\ell^2$，再依它调整树。两者不冲突。即使一个调整例通过 (1)，仍不意味着真实的一阶驻性、二阶完整变分以及同探针的正值条件成立。

10 端[祖先费用 (2)–(3)](../../20261211-ising-c4-10-replica-coupling/tilt/ancestor.md)支付 $X$ 侧的平移平均代价，胞函数导数受 $u^2$ 上盖，使用与摊开格独立的代价格平移。它容许把 $X$ 侧原有细层收费直接扣除，但没有给任意固定网格上的同一上盖。[分层奖励 (1)](reward.md)的 $\sum_{l\ge J}(w_\infty-w_l)e_l$ 是 $Y$ 侧另一个账目，其中的 $w$ 是该稿单调权，与本文的 $w$ 不同。本文的平方奖励本身也不是祖先费用的 $u^2$ 导数情形。若作压缩，仍须分别核对奖励及慢增项，没有仅由祖先费用推出[压缩假设 (3)](reward.md)。
