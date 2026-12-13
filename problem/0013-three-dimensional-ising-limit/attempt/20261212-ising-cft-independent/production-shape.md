# 四粒子产生的主项集中在两对反向动量

沿用[生产 (1)–(3)](production.md)的全部候选条件。质量单位 $m=1$。对四枚最低粒子，按真实总能动量 $P$ 作标准无转动 boost 到静心系，$p_i^0$ 在本页表示**变换后的二维空间动量**。定义
$$
   d_4(p)=\min_{\substack{|n|=1\\ \pi\in S_4}}
       \max \big\{
            |p^0_{\pi(1)}-n|,\ |p^0_{\pi(2)}-n|,
            |p^0_{\pi(3)}+n|,\ |p^0_{\pi(4)}+n|
           \big\}.
$$
对固定 $\epsilon>0$，记
$$
           Q_\epsilon^+
            = W_+ \mathbf1_{\{\text{四枚质量一且 }d_4<\epsilon\}} W_+^* .
$$
静心截面的改变只使四个空间动量共同旋转，$d_4$ 与粒子排序、整体静心转角均无关。因此该投影约化真实 Poincaré 变换及空间镜像。可采用随总能动量变化的真实静心系，无须令 $K$ 严格等于零。全取 $m$ 的单位时把 $p_i^0$ 除以 $m$。

以 $P_{\epsilon,j}$ 为两枚最低粒子入射时落入这个出态投影的概率。对每一个 $\epsilon>0$，有 $8$ 的一个开邻域 $J_\epsilon$ 和 $\eta_\epsilon>0$，使
$$
   \boxed{\qquad
       \int_{J_\epsilon}
        \left(\frac{2 I_j(v)}{\sqrt v}-P_{\epsilon,j}(v)\right)\,dv
                   \le C_\epsilon
                    e^{-j(\operatorname{arcosh}(11/7)+\eta_\epsilon)} .
                  \qquad}
 \tag{1}
$$
在[小窗 (3)](production.md)同一列 $w_j\to8$、无穷多正偶 $j$ 上，将能窗记为 $V_j=[w_j-1/j,w_j+1/j]$，则
$$
            \frac{\int_{V_j}(P_{4,j}-P_{\epsilon,j})\,dv}
                 {\int_{V_j}P_{4,j}\,dv}
                     \ \le C'_\epsilon e^{-c_\epsilon j}
 \tag{2}
$$
对各自充分大的 $j$ 成立。对任何预先给定的固定精度都有此集中，尚未给 $\epsilon$ 随 $j$ 收缩时的一致速率。

## 读回分组时的每枚动量

对固定两枚互离方向 $v_\pm=(\pm1/\sqrt2,0)$，重看[未来分离 (1)–(5)](reach-future.md)。取任意 $\epsilon_1>0$。先把其中 $r_1$ 选小到两份 $D_{\pm,L}$ 的实际像在出射表示中每枚最低粒子的空间动量都在
$$
                             B((\pm1,0),\epsilon_1).
 \tag{3}
$$
确实两枚的总能动量在 $a_\pm=(2\sqrt2,\pm2,0)$ 充分小的邻域，只有两枚质量一的扇区，由[弦长恒等式 (3)](reach-speed.md)分别用于这两枚，得各速度趋向 $v_\pm$，从速度到动量连续。这是对**固定紧支撑**的判断，不需估计每个动量点的散射振幅。

远时先在每一双粒子空间作速度片逼近，可保留 (3)，再按[有序区域合并 (1)](atom-fock.md)合为实际四体。所得极限属于由两枚在正球、两枚在负球构成的出态闭子空间。有限和的逼近项用的就是这四个有序动量的对称化，没有附加粒子间再散射的算子，见[全未来比较 (5) 之后](reach-future.md#远时极限只含四枚最低粒子)。在 $\epsilon_1$ 足够小时，(3) 使总能动量在 $(4\sqrt2,0)$ 的小邻域，化到静心系后所有动量的额外变化为 $O(\epsilon_1)$，故 $d_4<\epsilon$。这就将[未来分离 (1)](reach-future.md)中 $\Pi_4^+$ 换成 $Q_\epsilon^+$，只需相应缩小 $\eta$。对旋转后的纵向同样成立，所有方向用的是同一 $Q_\epsilon^+$。

## 回到角积分

先固定 $\epsilon$ 并作上述选择，再取[第二次插入 (1)](reach-transition.md)中的 $\beta,\kappa,s$。其未接触项本来就在全空间指数小，接触项用刚才的结论。由此[下半面改进 (1)](production-cut.md)和[上壳 (5)](production-angle.md)中的第二个限制只须 $\Psi\perp\operatorname{ran}Q_\epsilon^+$。新的角带仍有严格余量。按[生产 (2)](production.md)用同一类有界实插值，并将旋转分解用于
$(W_+-W_-)^*(1-Q_\epsilon^+)(W_+-W_-)$
在两枚最低入射上的限制，得 (1)。投影消掉两枚最低出射，故所减项正是 $P_{\epsilon,j}$。由 $b_3(w_j)\to\operatorname{arcosh}(11/7)$，小窗下盖与 (1) 立即给 (2)。选 $w_j$ 时只用总吸收的交叉下盖，对所有固定 $\epsilon$ 均不变。
