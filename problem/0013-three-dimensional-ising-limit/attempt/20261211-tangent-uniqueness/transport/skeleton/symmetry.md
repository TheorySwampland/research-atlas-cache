# 标记报告中的三次核可以对称化

沿用[一次复制 (1)–(11)](decision.md)的零场远端版本与同一套候选输入，尤其 01 端[有限图路径 (3)、(5)](../../../20261211-c4-01-dilation-order/phase/path.md)。以下记号都用于本次复制，$z\in D_0$ 表标记位置。记 $h=\|A_R\|_{\rm op}^2$，小于一个固定阈值。$A_X,A_Y$ 为报告矩阵 $A_R$ 两列，故 $H_{ab}=A_a\cdot A_b$，暂将 $H$ 写成当前矩阵而非其极限。

## 对称与非对称的二阶核

在一层上以 $Z$ 表归一格胞场在立方的拉回，$K(y,w)=E Z(y)Z(w)$。给 $z$ 所在真实格点用[一次复制 (7)](decision.md)的极限路径，记 $Z_z'$ 为用其第一张区间表代替原自旋的场。写
$$
  R(z;y,w)=K(y,w)-E Z_z'(y)Z_z'(w),\qquad
        T(z,y,w)=-D^3 Q_Z(0)(z,y,w).
$$
$Q_Z$ 是归一磁荷，$D^3$ 为三阶导数，不除阶乘。则几乎处处有
$$
 \boxed{\quad
      0\le R(z;y,w)\le K(y,w),\qquad
      R(z;y,w)+R(y;z,w)+R(w;z,y)=T(z,y,w).
 \quad}                                                            \tag{1}
$$
第一组由路径稿 (5) 的单层支配。第二式将 (7) 用在三枚场的乘积，保留三次导数中扣除的三种普通配对即可。格胞重合时仍按相同公式分别微分各槽。故 $T$ 是非负对称核，即使路径选择不唯一也唯一确定。其二范数一致有界，因各份 $K$ 均有统一平方积分上盖。若格场收敛，$T$ 由[二阶矩阵稿的带磁荷强收敛](gram.md#矩阵映射在小强度下的展开)在 $L^2$ 收敛至相应切线的核。

在三个空间坐标上同时投到小区常数，写 $\widehat R,\widehat T$。因 (1)，
$$
         S(z;y,w)=\widehat R(z;y,w)-\tfrac13\widehat T(z,y,w)
$$
三种端点选择之和恰为零。这一步可以先对原格核作格胞平均，格胞与小区不必嵌套。

## 改动二阶 Hermite 项

沿用[一次复制稿](decision.md)的高斯参考报告 $\Gamma$。记 $I_2$ 为关于两份独立白噪声的二重 Wiener 积分，规范为 $E I_2(B)^2=2\|B\|_2^2$，这里的核均对称。用 $z$ 所在小区对 $p_{i,z}$ 作平均得 $\bar p_{i,z}$。原来[一次复制 (9)](decision.md)在同一小区内用相同一组 $\xi_l,\zeta_l$，故可先做该平均。对 $i=X,Y$ 分别定义**有号**修正
$$
      p_{i,z}^{\,s}=\bar p_{i,z}
                  +\tfrac12 I_2\big[(A_i\otimes A_i) S_i(z;\cdot,\cdot)\big].
                                                                    \tag{2}
$$
这里的上标 $s$ 指已取三槽对称部分，不表示体窗倾斜。设 $r$ 为任意固定的有限幂，$2\le r<\infty$，按 $r$ 令 $h$ 足够小。则
$$
 \begin{aligned}
       p_{i,z}^{\,s}
          &=1+\tfrac12 I_2\!\left[
                \sum_{a=X,Y}(A_a\otimes A_a)\widehat K_a
                       -\tfrac13 (A_i\otimes A_i)\widehat T_i(z;\cdot,\cdot)
                                    \right]+O_{L^r(\Gamma)}(h^2),\\
             \|p_{i,z}^{\,s}-1\|_r&\le C_r h .
 \end{aligned}                                                       \tag{3}
$$
$\widehat K$ 只投影两个坐标。展开直接由[二阶矩阵稿 (5)](gram.md)的 Hermite 估计，路径单层全部混合矩仍由普通 Wick 支配，且标记不破坏翻号对称性。二阶项在标记层用的是 $K_i-R_i(z;\cdot,\cdot)$，在另层用 $K_a$。余项从四阶起，按高斯超收缩求和。由 (1) 及 $K$ 的二阶行上盖，(3) 的误差与范数界对 $z$ 一致。

**修正的依据。** (2) 只在同一个旧表梯度出现于三种位置的积分中使用。一般逐位置的非负函数不能用这项替换。设 $i=X$，另一层完全相同。按[一次复制稿](decision.md)的基准耦合，下式为 $o(1)$，对所有允许 $g'$ 一致，
$$
     \int dz\,E\!\left[
       \frac1{N|C(z)|}\sum_{l\in C(z)} \xi_l
                      (p_{X,z}^{\,s}-\bar p_{X,z})\right]=o(1).    \tag{4}
$$
对 $i=Y$ 将 $\xi_l$ 换成 $\zeta_l$。以下给出不要求 $g'$ 收敛的证明。

令 $m_0=N|C|$，$l_0$ 是小区边长。基准耦合使每区的标准化统计量
$$
      U_{C,i}=m_0^{-1/2}\sum_{l\in C}F_i(Y_l)
                      \quad\text{与}\quad
      G_{C,i}=(J_0^{1/2} W_C)_i
$$
满足 $E|U_{C,i}-G_{C,i}|^2\le C_E m_0^{-1/8}$。这是 t13v [整表等价 (9)](../../../20261211-ising-kac-fold/experiment.md)本身，且各区耦合独立。各坐标均值零，同区同种的两枚变量方差相等。下文的误差常数可以依赖固定旧表。$S_i$ 在 $C(z)\times C\times C'$ 上的常值写为 $S_{zCC'}$。去掉 $1/2$ 后，修正项为
$$
         N b_{R_i}^2 |C|\sum_{C,C'}S_{zCC'}
                (G_{C,i} G_{C',i}-\mathbf1_{C=C'}(J_0)_{ii}) .
$$
各区体积相同。按 Cauchy，替换两枚 $G$ 为 $U$ 的一次误差逐项为 $O_E(m_0^{-1/16})$，除去已有系数。$N b_{R_i}^2$ 有界，$\sum_{C,C'} |C|\,|S_{zCC'}|\le C |C|^{-1}$，因为被投影的核有逐 $z$ 二范数上盖。故总误差为 $O_E(l_0^{-3}m_0^{-1/16})=o(1)$，$l_0\asymp n^{-\eta},\ \eta\le1/32$ 足够。

展开新表达式，等于
$$
         b_{R_i}^2\sum_{r,t} S_{z,C(r),C(t)}
              (F_i(Y_r)F_i(Y_t)-\mathbf1_{r=t}(J_0)_{ii}).
$$
$C(r)$ 表第 $r$ 个中心所在区。删去 $r=t$ 之项只损 $o(1)$，因独立中心化后其二范数至多 $C_E b_{R_i}^2\sqrt N\,l_0^{-p_*}$，$p_*<3/2$ 为二点上幂。这里由 (1) 知每个小区三槽平均的绝对值至多 $C l_0^{-p_*}$。在 (4) 内若 $r=l$ 或 $t=l$，其均值为零，因为 $\xi_l$ 不读 $Y_l$，$F_i$ 中心化。余下三标互异。按 $\xi_l$ 的定义，
$$
     E[\xi_l F_X(Y_r)F_X(Y_t)]
        =N E[g'(Y) F_X(Y_l)F_X(Y_r)F_X(Y_t)] .
$$
对 $\zeta_l$ 是相同三标乘积取负，因常数一遇到两个不同中心的中心化因子给零。故剩余被积均值对三中心完全对称。对 $z$ 积分使 $l$ 权重恰为 $1/N$，再按 (1) 的循环和消掉 $S$。这就证明 (4)。

## 小误差的正密度和一步费用

置 $\tilde p_{i,z}=(p_{i,z}^{\,s})_+/\int(p_{i,z}^{\,s})_+\,d\Gamma$。对任一预选的整数 $b_0\ge4$，取所用 $r$ 足够大，$h$ 足够小，则
$$
  \|\tilde p_{i,z}-p_{i,z}^{\,s}\|_{L^2(\Gamma)}
                    \le C_{b_0} h^{b_0},\qquad
             \|\tilde p_{i,z}-1\|_4\le C h .
$$
在负集有 $|p_{i,z}^{\,s}-1|\ge1$，用 (3) 取 $r\ge2b_0$ 即可，归一化分母至少为一。按[一次复制 (9)](decision.md)先在基准耦合上改用高斯侧密度，再用 (4) 加入有号修正，最后改成这组正密度，得到
$$
 \boxed{\quad
    \mathfrak J_{E'}(a,b)\ge
       \int\mathfrak J_E(a\tilde p_{X,z},b\tilde p_{Y,z})\,dz\,d\Gamma
            -(a+b)(C_{b_0}h^{b_0}+o(1)).
 \quad}                                                            \tag{5}
$$
每个 $o(1)$ 指给定当前旧表及全部上一步参数后，令本步 $R\to\infty$，均匀于 $a,b\ge0$。不在 (2) 的负值上使用正齐次性或单调性。

由 (3) 与二阶 Hermite 正交，
$$
 \begin{aligned}
    \int|\tilde p_{X,z}-\tilde p_{Y,z}|^2\,dz\,d\Gamma
      &=\frac1{18}
          \left\|(A_X\otimes A_X)\widehat T_X
                      -(A_Y\otimes A_Y)\widehat T_Y\right\|_2^2+O(h^3)\\
      &=\frac1{18}\big[
           H_{XX}^2\|\widehat T_X\|^2+H_{YY}^2\|\widehat T_Y\|^2
                   -2 H_{XY}^2\langle\widehat T_X,\widehat T_Y\rangle
                     \big]+O(h^3).
 \end{aligned}                                                       \tag{6}
$$
其中 $A_i\otimes A_i$ 作用的是后两个位置的报告分量，$z$ 只作普通积分。该式给出下一步可用的精确首项，而不是两枚路径核分别的最坏上盖。

## 首项何时消失

在固定的一对实际场上取小区极限，$\widehat T_i\to T_i$ 于二范数。若 $H_{XX},H_{YY}$ 均正，且立方内两种 $T$ 均非零，则 (6) 的平方项为零恰当且仅当
$$
                 H_{XY}^2=H_{XX}H_{YY},\qquad
                         H_{XX}T_X=H_{YY}T_Y .                    \tag{7}
$$
这是两个非零秩一矩阵张量相等的条件。若负项与正项比较，$\langle T_X,T_Y\rangle>0$ 由[三近一远](../../quadratic/overlap.md)在同一组分离子盒上的严格缺口得到。因此在 $H_{XY}\ne0$ 时，略去交叉项会严格增大所用的二次首项上盖。

在单位立方与相对振幅可选时，若 (7) 的第二个关系以同一正比例在一组穷竭立方上成立，则[短点接触 (5)](../charge.md)使两种二点也为同一比例。实际高斯体窗方差一时该比例为一。这里只是三阶磁荷的限制，没有排除高阶磁荷首次不同。特别是 (7) 需要迭代本身仍为秩一；仅在初始步把单位配准不能确保后续满足。
