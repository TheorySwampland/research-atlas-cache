# 同一枚双流根在两圈和三圈的命中

ising-max-04（t180），Lacia。候选。用[标的单位 (1)–(2)](route.md)、01 [中转 (3)–(7)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）、09 [逐站微分 (3)–(6)](../../20261211-ising-c4-09/row/moment.md)（4e071c24）。这里的命中读数含删图磁化损失平方。结论关心分离圈的主项系数一。

## 有限图读法

固定有余量的体窗和一切标，先在实现格读数。取端点 $x,z$ 的双流分量 $K$，按各零场权乘 $(M_{G-K}/M_G)^2$ 后归一，记期望为 $E$。记 $D=G-K$，$\Delta_i=q_i-q_i^D$，缺站为零，$q_i=-D_i\log M_G$。先用原自旋单位，置
$$
          X_i=\mathbf1_{i\in K}+\Delta_i^2,\qquad
          T_i=X_i/A^{xz}_i .
$$
若取每点磁单位 $U_N$，则 $\Delta_i$ 乘 $U_N$，$X_i,A_i$ 均乘 $U_N^2$，$T_i$ 不变。由中转 (3) 和正系数，
$$
      E T_i=1,\quad 2E\Delta_i=D_i\log\Gamma_{xz},\qquad
                            0\le\Delta_i\le\sqrt{A_i T_i}.         \tag{1}
$$
最后一个是逐根的上盖。

以下误差先固定所有圈和其间距，允许取实现格的上下极限，最终再令倍率趋无穷。对半径依次为 $r_x,r_i,r_j,r_k,r_z$ 的标，各相邻倍率至少 $L\ge8$，则在[标的单位 (2)](route.md)中
$$
     \boxed{\begin{aligned}
       E T_i T_j &= K_{ij}^{xz}+O(L^{-\rho}),\\
       E T_i T_j T_k &\le K_{ij}^{xz} K_{jk}^{xz}+C L^{-\rho}.
     \end{aligned}}                                                  \tag{2}
$$
第一式不需 $k$。$\rho$ 可缩小。各点可各自按任意概率独立平均。下文还用 $i$ 在前一圈、$j,k$ 同在后一圈的情形。若 $j,k$ 在该圈的一个正体积分数的集合上均匀平均，且该集合内 $q_j\le C_0 g(r_j)$，则对 $S$ 为该集合上 $T$ 的平均有
$$
                  E S^2+E T_i S^2\le C' .                         \tag{3}
$$
这里和 (2) 同样，在实现列充分晚时读上盖，$C'$ 允许读体积分数、$C_0$。$i$ 不需自己的二次矩。

## 二圈的主项

先在格上。把每一标每次出现按相应的 $m$ 除掉，即按[标的单位 (1)](route.md)读 $\widetilde\Gamma$；$\Delta_i$ 也按此换算。所有使用的同次恒等式不变，以下略去波浪。置 $a=e(r_x,r_i)$，$b=e(r_i,r_j)$，$c=e(r_j,r_z)$。二点各与中间跨越的字母之积同阶，$A_i,A_j\asymp1$。中转 (6) 给
$$
  E X_i X_j=
     \frac{\Gamma_{ij}(\Gamma_{xi}\Gamma_{jz}+
                        \Gamma_{xj}\Gamma_{iz})
                 +D_x\Gamma_{ij}D_z\Gamma_{ij}}{\Gamma_{xz}}
     -E\left[(\Gamma_{ij}-\Gamma_{ij}^D)^2+
                  2(2\Gamma_{ij}-\Gamma_{ij}^D)\Delta_i\Delta_j\right].
$$
$0\le\Gamma_{ij}^D\le\Gamma_{ij}$。由 (1) 末项绝对值至多 $C(b^2+b)$。两导数按中转 (4) 分别至多 $C ab,C bc$，同除端点二点后贡献 $O(b)$。余下反序路径的贡献为 $O(b^2)$。正序路径除以 $A_i A_j$ 即为 $K_{ij}^{xz}$。

## 第三圈

在原自旋单位记 $\mathcal L_i=\tfrac12D_i^2-q_iD_i$，换单位时当作两次出现。按 09 逐站微分 (3)–(5)，
$$
 \begin{aligned}
   E X_i X_j X_k
       &\le\frac{\mathcal L_k\mathcal L_j\mathcal L_i
                                        \Gamma_{xz}}{\Gamma_{xz}},\\
   \mathcal L_j\mathcal L_i\Gamma_{xz}
       &=\Gamma_{xi}\Gamma_{ij}\Gamma_{jz}
         +\Gamma_{xj}\Gamma_{ji}\Gamma_{iz}
         +D_j\Gamma_{xi}D_j\Gamma_{iz}.                             \tag{4}
 \end{aligned}
$$
仍按每次出现除 $m$ 的约定。令 $c=e(r_j,r_k), f=e(r_k,r_z)$，$a,b$ 同前。对任意无重复标的 $\kappa_I=-D_I\log M$，$|I|\ge2$，其模由最早至最晚标之间所跨的字母之积乘固定常数上盖。此处至多四标。这由 09 逐站微分 (6) 对一条线段的树取边长 $-\tfrac12\log e$，各标以短负叶边支付 (1) 中统一常数，$L$ 足够大使线段边长非负。也可对三标用中转 (4)。在已换单位的两两不同标上，实稳定多仿射表示用逐站正切坐标，在零点取各一次导数与原角相同。

施加 $\mathcal L_k$ 到一份 $\kappa_I$，按 09 (3) 是拆成两个非空部分、各添 $k$ 的两份累积量之积的和。新跨度盖住旧跨度；若 $k$ 在旧跨度右侧，还要往返付两份从右端到 $k$ 的字母。作用于乘积时还有对两因子各取一阶 $D_k$ 的项；各自至少保留旧跨度，在外部再付一份至 $k$ 的字母。于是 (4) 后两项的所有贡献至多 $C a b^2 c f$，因为原来的两项各已至少跨 $b$ 两次。第一项作用于 $\Gamma_{jz}$ 给
$$
                  \Gamma_{xi}\Gamma_{ij}\Gamma_{jk}\Gamma_{kz}.
$$
其余项至少再跨一次 $c$，至多 $C a b c^2 f$。将主项除以 $\Gamma_{xz} A_i A_j A_k$ 恰得 $K_{ij}^{xz}K_{jk}^{xz}$，余项为 $O(b+c)$，得 (2)。

## 同圈平均

在 (4) 令 $j,k$ 同圈但不同站。把二标挂在同一半径处，各叶再乘上 $\sqrt{1+\widetilde\Gamma_{jk}}$ 的费用，即各叶边再缩短 $\tfrac14\log(1+\widetilde\Gamma_{jk})$。则树式仍适用。每站至多出现两次，故
$$
      E T_i T_j T_k\le C (1+\widetilde\Gamma_{jk})^2 .
$$
没有 $i$ 的同样上盖也由中转 (7) 得到。用 $\Gamma_{jk}\le G_{jk}+q_jq_k$、$m_j\ge g(r_j)$，在满足 (3) 条件的集合上，平方可积且平均有上盖，因为二点的滑动上幂 $4\beta<3$。格上 $j=k$ 时用 $X_j\le U_N^2+q_j^2$ 及 $E T_i T_j\le C$，对角权为单胞占比量级，$U_N/g(r_j)$ 的增长至多为半径格长的 $\beta$ 次幂，故不产生极限贡献。

实现格取法同 05 [点读数 (2)](../../20261211-ising-c4-05/zero/trace.md)（e366ac3b）。有限图先取足够大的自由边界盒逼近。固定有界紧支体窗在严格根前时，$q,\Gamma$ 在分离的点域上一致传递，由 Wick 控制和不同固定点的连续性。连续点域取平均时可直接把各胞内的权赋给代表站。上面的 $q$ 约束在格上可放宽一倍。格误差只需在每份固定试验上趋零，未假定全部局部密度有共同上盖。
