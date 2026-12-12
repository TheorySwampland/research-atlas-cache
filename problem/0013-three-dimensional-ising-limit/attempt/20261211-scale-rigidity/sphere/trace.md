# 球面三坐标的和与首态速度

用[径向单频 (1)–(5)](../lacunary/frequency.md)、t16v [推进配对 (2)–(3)][boost]、[二次位置图 (1)–(2)][domain]、[统一下一隙 (3)][count]和 10 [首次退出 (1)][exit]及其候选输入。采用整个有限能型域。以下是一项**还未取得**的单边估计，将水平和径向两个频率条件合成同一常数六的比较。它不直接要求任一 Cauchy 不等式取等。

## 三个位置权

在任一实际归一切线上，$A=D^*D$ 为物理时间生成元，$B=D^*qD$，其中 $q(y)=1+|y|^2$。$B$ 在去常数空间的首态和首谱点写作 $v,\lambda$，$\|v\|=1$，以递增方向定号。取
$$
       n(y)=\frac{(2y_1,2y_2,1-|y|^2)}{q(y)}\in S^2,\qquad
                   f_i=D^*(q n_i Dv).
$$
下列各项都是二次向量，
$$
           f_1=2J_1 v,\qquad f_2=2J_2 v,\qquad f_3=(2A-B)v,
$$
见[推进配对 (2)][boost]。$B^{-1}$ 只作用于去常数空间。定义
$$
   \mathcal S_X=\sum_{i=1}^3
       \left\langle f_i,
                \left(\frac{(\lambda+2)^2}{\lambda}B^{-1}-I\right)
                                                        f_i\right\rangle .
$$
则在以上输入下，
$$
 \boxed{\qquad
        \text{完整 C}\quad\Longleftrightarrow\quad
                        \mathcal S_X\ge6
                      \quad\text{对每一实际切线 }X .
       \qquad}                                                      \tag{1}
$$
等价的写法是令 $\mathcal P_q$ 为 $L^2(q\,d\mu)$ 中到 $D\operatorname{Dom}\sqrt B$ 的正交投影（$\mu$ 为真实标记测度），要求
$$
       \sum_i\|f_i\|^2+
         \frac{(\lambda+2)^2}{\lambda}
              \sum_i\|(1-\mathcal P_q)n_iDv\|_q^2
                             \le(\lambda+2)^2-6.                     \tag{2}
$$
确实 $\mathcal P_q n_iDv=D B^{-1} f_i$，而未投影的三份平方和为 $\lambda$。可对读[球面弦长 (1)](../lacunary/chord.md)，那里位置权是这里的一半。

## 精确缺口

点表示沿 $\sigma_t X$ 在 $t=0$ 处的导数，即在同一切线上将 $B$ 换为 $B_r=rA+r^{-1}D^*|y|^2D$，取 $r=e^t$。令
$$
      H=(B-\lambda)|_{\{1,v\}^\perp},\qquad
        c_i=f_i-\langle v,f_i\rangle v,\qquad a=\|Dv\|^2 .
$$
则 $\langle v,f_i\rangle=0,0,\dot\lambda$ 依次成立，$\dot\lambda=2a-\lambda$。给出关键等式，
$$
 \boxed{\begin{aligned}
   \mathcal D_X
    &:=\sum_{i=1}^3
       \left\langle c_i,\frac{\lambda(H-2)^2}{H(H+\lambda)}c_i\right\rangle\\
    &=\lambda(6-\mathcal S_X)+4\dot\lambda-2\ddot\lambda
                              +(4+4/\lambda)\dot\lambda^2 .
 \end{aligned}}                                                     \tag{3}
$$
左边用有界连续谱乘子，非负。首谱方向的贡献已从 $c_i$ 中剔除，不需要 $A v$ 属于 $B$ 型域。

先算
$$
      \sum_i\langle c_i,H^{-1}c_i\rangle
         = 2a+(\lambda-\ddot\lambda)/2
         = 3\lambda/2+\dot\lambda-\ddot\lambda/2 .                  \tag{4}
$$
第三位置用[单频稿 (3)](../lacunary/frequency.md)即得。第一、二位置各贡献 $a$。确实平移中心 $x$ 时算子为 $B-2x\cdot J+|x|^2 A$，首态为 $\tau_x v$，谱点恒为 $\lambda$。在单独一轴令 $\partial_i v$ 为实反对称的平移导数，有
$$
                H\partial_i v=2J_i v,\qquad
                  2\langle J_i v,\partial_i v\rangle=a .
$$
前一式可不微分两份无界算子的乘积。将平移后的本征方程减去原式，除以平移量 $s$，等式右边 $2J_i\tau_{s e_i}v-sA\tau_{s e_i}v$ 在二次强趋 $2J_i v$，由推进稿 (2) 及物理平移连续性。共同型域及右边在二次空间保证 $\tau_{s e_i}v$ 在 $B$ 的算子域。左边用水平解析及闭性。第二式也是推进稿 (3) 前的配对。故 (4) 成立。

现在对 $x>0$ 用
$$
       \frac{\lambda(x-2)^2}{x(x+\lambda)}
               =\frac4x+\lambda-\frac{(\lambda+2)^2}{x+\lambda}.
$$
将 (4) 乘四代入，接着把后两项的 $c_i$ 换回 $f_i$。增加的首态项为 $(\lambda-(\lambda+2)^2/\lambda)\dot\lambda^2$，换回时须扣掉，得到 (3)。

## 单边条件排除回返

若 (1) 右侧成立，沿任一条轨道的所有 $t$，由 (3) 有
$$
       \ddot\lambda-2\dot\lambda
                          \le(2+2/\lambda)\dot\lambda^2.
$$
置 $U=\Phi(\lambda)$，$\Phi'(\lambda)=e^{-2\lambda}\lambda^{-2}$，故 $U''-2U'\le0$。因为 $U$ 有界，$U'$ 不可能在任何一点为负。否则此后 $e^{-2t}U'(t)$ 保持小于某负常数，和有界性矛盾。这给 $\lambda$ 在每条轨道上非减。

任一完整轨道上若 $\lambda$ 恒定，(3) 使 $\mathcal D_X=0$ 于该轨道各点，第三项即[径向单频 (4)](../lacunary/frequency.md)取等。因而整条轨道固定，亦可用前两项和 t16v [水平判据][select]。$\lambda_X$ 对切线连续由 07 [首态稳定 (3)][strong]，故每条轨道两端各自的聚点集上 $\lambda$ 恒定，该集伸缩不变，必全是固定点。非固定轨道上两端值严格有序。用[首次退出 (1)][exit]即得 C。反向由固定点上磁点首态和频率二，$\dot\lambda=\ddot\lambda=\mathcal D_X=0$，故 $\mathcal S_X=6$。

这个推导还容许把 (1) 右边的六换为 $6-C\dot\lambda^2$，其中 $C$ 在轨道上一致有界，甚至可为各条轨道单独的常数。只须在 $\Phi'$ 的指数中另乘 $e^{-C\lambda^2/4}$，两端取等和首次退出不变。等价地当 $C\ge0$，(2) 的常数可相应增加 $C\dot\lambda^2$。

[boost]: ../../20261211-tangent-uniqueness/shell/ground/boost.md
[select]: ../../20261211-tangent-uniqueness/shell/ground/selection.md
[domain]: ../../20261211-tangent-uniqueness/harnack/rotation/radial.md
[count]: ../../20261211-tangent-uniqueness/harnack/rotation/count.md
[strong]: ../../20261211-ising-c4-07-radial-comparison/ground/strong.md
[exit]: ../../20261211-ising-c4-10-replica-coupling/hinge/exit.md
