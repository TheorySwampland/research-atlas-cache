# 分离法向移动的对易子

条件推导，采用[输入表](input.md)、[带振幅的贴面估计](block.md)和[双端乘积](kernel.md)。为避免权与磁单位的记号相撞，以下用 $f,q$ 表两枚水平实权。先取光滑紧支。$u=u_F$，$v=u_G$。对易子采用弱形式，不预设 $L_fL_q u$ 有定义。

**结论。** 记 $J(y,z;F,G)$ 为[乘积 (1)](kernel.md)的第一项极限，$D(y,z;F,G)=J(y,z;F,G)-J(z,y;F,G)$。则

$$
 \boxed{\quad
 \begin{aligned}
 C_{f,q}(F,G)
   &:=\langle L_f u,L_q v\rangle-\langle L_q u,L_f v\rangle\\
   &=-\iint_{P^2}
       [f(y)q(z)-f(z)q(y)]D(y,z;F,G)\,dy\,dz .
 \end{aligned}\quad}                                               \tag{1}
$$

右边绝对可积。$J$ 对递增 $F,G$ 非负，但 $D$ 一般有号。对角上没有另加的一阶局部项。

## 未扣真空前两次插入交换

先令 $f,q$ 的支撑互隔正距。记 $m_f(s)=u_{T_f(s)}$，$m_q(s)$ 同理。有

$$
                  \|m_f(s)\|_2+\|m_q(s)\|_2
                           \le C\sqrt{1+|\log s|}\qquad(0<s<1/2). \tag{2}
$$

可直接用 t13t 的[质量谱 (1)–(5)](../../20261211-conformal-locality/choice/comparison/mass.md)。也可由分离守恒直接证明。$\|m_f(s)\|_2^2$ 等于高度间距 $2s$ 的两枚 $T_{33}$ 反射配对。对间距作四次微分，分给两个端点各两次。守恒将其分别换成两次水平导数，分部积分到 $f$。分离核上盖 $C(|y-z|^2+4s^2)^{-3}$ 的水平行和为 $O(s^{-4})$。从固定间距向下积分四次即得 (2)。

每个固定小正 $s$ 在平面两侧插入这些读数。由真实平面的条件分隔、$T_{33}$ 镜偶和分离核的连续性，

$$
 \langle u_{T_f(s)F},u_{T_q(s)G}\rangle
   -\langle u_{T_q(s)F},u_{T_f(s)G}\rangle\longrightarrow0.
$$

确实两项都趋于同一个 $\langle T_f(0)T_q(0) F\theta G\rangle$。两权互隔且 $F,\theta G$ 远离该面，故在固定小壳上取有界代表即可，用到的是同一分离插入而非算子域对易。由通量稿，

$$
         u_{T_f(s)F}=m_f(s)u-L_f u+O_{L^2}(s^\kappa).
$$

同样处理另三项。因 (2)，混合误差都趋零，含 $m_f(s)m_q(s)$ 的项逐记录消失。令

$$
        X_{f,q}^{s}(F;G)=E[v M_f(F,T_q(s))].
$$

按[链式 (1)](../../20261211-ising-c4-05/energy/chain.md)作用于 $m_f(s)v$ 等乘积，得

$$
 C_{f,q}(F,G)=\lim_{s\downarrow0}
      [X_{f,q}^{s}(F;G)-X_{q,f}^{s}(F;G)
        -X_{f,q}^{s}(G;F)+X_{q,f}^{s}(G;F)] .                      \tag{3}
$$

例如含 $m_q(s)$ 的贡献为 $E[m_q(s)(v L_f u-u L_f v)]$。展开后含 $m_q(s) M_f(F,G)$ 的两项相消，留下 $X_{f,q}^{s}(F;G)-X_{f,q}^{s}(G;F)$。此时 $s$ 固定，每份 $T_q(s)$ 都有有界正高度壳代表。

## 一对端点的两个极限

写 $P=P_h=A_h^y$，$p=u_P$，$W=\Gamma(P,F)=u_{PF}-pu$。由[随机测度 (1)](../../20261211-ising-c4-05/energy/measure.md)，

$$
 X_{f,q}^{s}(F;G)=\lim_{h\downarrow0}
          d(h)\int f(y) E[v W\Gamma(P,T_q(s))] \,dy .
$$

在此式将最后的条件协方差换成 $-L_q p$ 的费用为 $O(s^\kappa)$，**一致于 $h$**。这是因为 $\|W\|_2\le C h^{3/2}$，而[远处通量 (2)](block.md)的二次误差为 $C h^{3/2}s^\kappa$。两份 $h^{3/2}$ 恰好抵消 $d(h)$。

固定 $h$，对 $vW=v(u_{PF}-pu)$ 与 $L_q p$ 的配对再次使用链式公式。此时 $Q=Q_k=A_k^z$。由平方标定的二次极限，

$$
 \begin{aligned}
 E[v W L_q p]
 =\lim_{k\downarrow0}d(k)\int q(z) E\big[
   \Gamma(P,Q)\{\Gamma(P,F)\Gamma(Q,G)
                      +v\Gamma_3(P,Q,F)\}\big]\,dz .               \tag{4}
 \end{aligned}
$$

具体而言，对 $W$ 求导产生的是
$\Gamma(Q,PF)-p\Gamma(Q,F)-u\Gamma(Q,P)=\Gamma_3(P,Q,F)$。涉及 $P F$ 的预测只需一个与 $F$ 分离的清洁小壳。固定 $h$ 后，紧支 $y$ 范围上的二次界一致，故可对 (4) 积分。也可先将 $P$ 用局部有界代表取在固定几何内，再对每个 $y$ 逐个作公式，以未替换的磁窗版本保证可测性。

由[两个端点的联合极限](kernel.md)，(4) 乘 $d(h)$ 后与 $f$ 积分并送 $h\downarrow0$，存在极限。于是

$$
 \lim_{s\downarrow0}X_{f,q}^{s}(F;G)
       =-\iint f(y)q(z)[J(y,z;F,G)+B(y,z;F;G)]\,dy\,dz .           \tag{5}
$$

这里先用一致 $O(s^\kappa)$ 误差、再用 (4) 的两端联合极限，没有直接交换两种未给一致性的微分。将 (5) 代入 (3)。$B$ 关于 $y,z$ 对称，在 $f,q$ 交换时严格消失。$J(y,z;F,G)=J(z,y;G,F)$，故所余为 $-2\iint f(y)q(z)D(y,z;F,G)$，正是 (1)。

## 不留对角项

由[核界 (2)](kernel.md)，光滑紧支下 (1) 右侧在对角附近以 $C|y-z|^{-2+\delta}$ 上盖。为证明它给出全部弱对易子，不能只说两边在分离处相等。

用尺度 $r$ 的光滑平面单位分割 $\sum_i \chi_i=1$，支撑半宽 $C r$，导数上界 $C/r$，重数有界。将两权分别分为 $f\chi_i,q\chi_j$。只保留中心距离大于 $C_*r$ 的片对时，已证明左右相同。余下的片对称于 $i,j$，个数 $O(r^{-2})$。对这些片对，右侧先在 $(y,z)$ 中合并，它比原有的反对称权多乘

$$
              \sum_{i,j\ {\rm near}} \chi_i(y)\chi_j(z).
$$

该因子对称、有界且只在 $|y-z|\le C'r$ 非零，故右侧总费用 $O(r^\delta)$。

对左侧，先把 $f\chi_i$ 换成 $f(y_i)\chi_i$，$q$ 同样。误差权在[小片上界 (4)](block.md)所用的尺度范数中为 $O(r)$，所以每对费用 $O(r^{2+\delta})$。剩余的近对项按 $i,j$ 对称化，系数变为

$$
     \frac12(f(y_i)q(y_j)-f(y_j)q(y_i))=O(r).
$$

再用同一小片估计的第二行，每对仍是 $O(r^{2+\delta})$。总和趋零，(1) 得证。若只用该估计第一行的二次上盖，最后总误差是 $O(1)$，正幂消去不可省。
