# 穿孔质量在临界上盖下必须看见同号分裂

Lacia，ising-06，v1，2026-12-12 UTC。采用[穿孔与磁远尾 (3)、(7)](gain.md)（53e9871c）所列逐切线候选输入、02 [位置读数的强连续性 (1)](../../20261211-ising-c4-02-entropy/infinite/operator.md)（b5d5703e）、t16w [重原子 (1)](../../20261211-conformal-locality/marginal/heavy.md)（40b39c24）、[不等宽 (3)–(4)](../../20261211-conformal-locality/marginal/unequal.md)（02eb0e39）和本端[磁远尾 (2)](../recovery/far.md)（53b7df79）。本页只用前一稿中不要求异点上盖的两项。**不设任何磁极点系数条件，也不设同号异点上盖。**

## 两种可能

固定任一实际切线 $X$，线段内段缺陷未恒为零。取[穿孔稿](puncture.md#选定两侧的窗)的 $L,U,B_\pm$，并记
$$
   m(h)=\sqrt{hK_X(h)},\qquad
   m_*(h)=\tau\{\Lambda\in L,\ Q<h,\ \#\mu>2\}.
$$
若 $\limsup_{h\downarrow0}m(h)^4m_*(h)=\infty$，本页无需另作假定。余下的情形是
$$
                             m_*(h)\le C_* m(h)^{-4}.                \tag{1}
$$
则对每个符号分别有常数 $0<c<C,\ t>0$，使对一切充分小的 $h$，
$$
 \boxed{\quad
 \tau\left\{\begin{array}{l}
          \Lambda\in L,\quad c h\le Q\le C h,\quad \#\mu>2,\\
          \mu^{\otimes2}\{x,z\in B_\pm:\ c h\le|x-z|\le C h\}
                                                           \ge t
       \end{array}\right\}
                           \ \ge\ c m(h)^{-4}.
       \quad}                                                       \tag{2}
$$
右边窗口可任意预先给定，只要允许的两点几何在其中有余量。若只要求在 $B_+$ 上读出，则只需 $B_+$ 包含某一个允许的右位置作为内点，在它附近缩小 $L,U$ 即可；(1) 在缩小后仍成立。左侧亦然。两种符号不要求由同一份概率实现。特别在 (1) 下，[环带核](annulus.md#结论)的带权读数在所有小尺度都有相应的 $c m(h)^{-4}$ 下界。

## 另一团还可以更窄

精确地先取右侧。加回横质心 $Y$ 的概率为 $p$，采用 t16w [右团稿](../../20261211-conformal-locality/marginal/cluster.md#两团的读数)（12a5d902）的固定平台 $\theta$，在右外磁窗邻域为一，在左插入窗邻域为零。设
$$
   W=p(\theta),\qquad
   V_R=\inf_v p(\theta(x)(x-v)^2),\qquad
   V_L=\inf_u p((1-\theta(x))(x-u)^2).
$$
沿用该稿的紧盒，$Y$ 留在内隙，$W$ 留在 $U$，$\Lambda$ 留在 $L$，且 $\operatorname{supp}\theta-Y\subset B_+$。令 $\nu$ 为此盒上的 $dY\,d\tau$。给定 $2<\sigma<\gamma_{\rm far}$，可选 $C_1$ 充分大，使
$$
  C_1 h^{\sigma/2}\le l\le h
$$
时所述盒内满足下列要求的谱质量有下界，
$$
 \boxed{\begin{aligned}
           &c h^2\le V_R\le C h^2,\qquad V_L\le C l^2,\\
           &c h\le Q\le C h,\qquad \#\mu>2,\\
           &\iint\theta(x)\theta(z)
                   \mathbf1_{\{ch\le|x-z|\le Ch\}}\,dp(x)dp(z)\ge t,
                               \qquad
             \nu(\text{上述事件})\ge c\,m(h)^{-2}m(l)^{-2}.
 \end{aligned}}                                                     \tag{3}
$$
常数可随 $\sigma$ 和固定几何变化，对 $l,h$ 统一。由于 $\gamma_{\rm far}>5/2$，可取 $l=C_1 h^{5/4}$。固定 $l=h$ 时，$Y$ 的盒长有界，即得 (2)。左侧交换两团重作。

## 固定输出的普通上盖

沿用 t16w [两团定位 (1)](../../20261211-conformal-locality/marginal/capture.md)的 $\psi,T,j$，记 $u_*=T\psi$，外磁腿取
$$
              \xi_h=j(b',Y')\, V_h,\qquad V_h=J[(1+h^2N^2)^{-1}] .
$$
$N$ 是单磁质量。取固定外盒包含 $j$ 的支撑，并使 $\theta$ 在其横位置的邻域为一。$Q_r'$ 表这个外盒与输出长度 $\Lambda'\le r$ 的交。由[穿孔与磁远尾 (7)](gain.md#搬回穿孔量)的证明，在收缩外窗前已有
$$
    \|Q_r' u_*\|\le C \sum_{j\ge0} m(s_j)\sqrt{m_*(s_j)}
                    \le C'/m(r),\qquad s_j=C_2 r 2^{-j}             \tag{4}
$$
对小 $r$ 成立。确实固定 $r$ 时，四荷分隔在整个 $Q_r'$ 有效。用临界域的点数消去删去极限两位置波，只有相邻差留在上盖内。末步用 (1) 及滑动下幂 $\alpha-1/2>0$。这里未使用前一稿对同号异点的假设。

由该稿 (3)，$|\langle \xi_h,u_*\rangle|$ 有一致正下界。可以把 $\xi_h$ 限到 $Q_{R h}'$，代价任意小，$R$ 是充分大的**固定**常数。具体由[极点分片 (3)–(4)](../../20261211-conformal-locality/marginal/probe.md#极点的余弦原像)（dd318b20），
$$
        \|\mathbf1_{\Lambda'>s h}\xi_h\|\le C_k s^{-k}m(h)
                                   \qquad(s\ge1)
$$
对任意固定 $k>0$ 成立。配 $Q_{2s h}'u_*$ 用 (4) 及 $m(h)/m(2s h)\le C s^{\beta-1/2}$，对 $s\ge R$ 二幂求和，超过固定小长度的部分再用普通上盖和任意幂尾。

## 强极限中找两枚异点

令 $p'$ 是输出加回质心 $Y'$ 的概率。固定非负光滑偶函数 $k$，紧支在离零紧环，$0\le k\le1$。记
$$
      P_h'=\iint \theta(x)\theta(z) k((x-z)/h)\,dp'(x)dp'(z).
$$
对任意 $\epsilon>0$，可选这样的 $k$ 和 $t_0>0$，使全部充分小 $h$ 满足
$$
           \|\mathbf1_{\{P_h'<t_0\}} Q_{Rh}'\xi_h\|
                                           \le\epsilon m(h).        \tag{5}
$$
说明一致性。换到单位为 $h$ 的切线 $X^{[1/h]}$ 后，内部波 $V_h/m(h)$ 为固定质量测试 $J[(1+N^2)^{-1}]$。沿任一切线收敛列强收敛，论证同[固定输出稿 (2)](../../20261211-conformal-locality/marginal/escape.md#一份固定内部向量)，尾用共同的磁质量幂上盖。可先张量一份固定归一的外部测试。对单位下的内部概率 $\mu'$，取 $0\le\chi_n\le1$ 为增至一的紧支平台，$k_n$ 为增至 $\mathbf1_{\mathbb R^\times}$ 的光滑偶紧环窗，则读数
$$
        A_n(\mu')=\iint\chi_n(x)\chi_n(z)k_n(x-z)\,d\mu'(x)d\mu'(z)
$$
递增趋于 $1-\sum_x\mu'\{x\}^2$。对固定 $n$，由 02 有界位置的强连续性，用有限个分离变量的和一致逼近紧核，得 $A_n$ 及其连续函数在上述波上强连续。由[无零长度](../../20261211-conformal-locality/midpoint/exclude.md)及质心零，极限读数几乎处处严格正。取光滑非增的 $0\le\chi\le1$，在一以内为一、二以上为零。于是 $\|\chi(n A_n)J[(1+N^2)^{-1}]\|$ 对每条切线趋零，并在紧切线集上由单调性一致趋零。固定这种 $n$ 后取 $k=k_n$，$t_0=1/n$。因 $Y'$ 到平台外有正余量，$h$ 充分小时 $P_h'\ge A_n(\mu')$ 在外盒成立。这证明 (5)，没有在变动的切线上搬运锐原子投影。

取 $\epsilon$ 小到可用 (4) 吸收 (5) 造成的配对误差。于是可保留 $P_h'\ge t_0$。还可以保留
$$
               \mu'(x^2\mathbf1_{|x|>b_0})\le l^2                 \tag{6}
$$
其中本式的 $\mu'$ 已换回原长度单位，$b_0>0$ 小于输出横窗到 $\theta\ne1$ 的距离。事实上[磁远尾](../recovery/far.md#结论)在 $b_0$ 以外给上述二阶矩在 $V_h$ 下的积分至多 $C m(h)^2 h^\sigma$。故舍去的普通范数至多 $C m(h) h^{\sigma/2}/l$。由 (4) 及 $R$ 固定，只要 $C_1$ 充分大即可吸收。令 $\widetilde\xi_h$ 为保留这些条件的普通向量，则
$$
         |\langle\widetilde\xi_h,u_*\rangle|\ge c_0>0,\qquad
                 \|\widetilde\xi_h\|\le C m(h) .
$$

## 同时移过三份读数

按 t16w 不等宽稿的两团定位式，在插入点 $y$，若输入输出五份荷相等，输入的五个矩等于
$$
                       (1-w)\delta_y+w p',\qquad w=b'/b
$$
的对应读数。故 $V_R\le R^2 h^2$，且由 (6) 有 $V_L\le C l^2$，取左右候选中心 $y,Y'$ 即可。输入端还取 $P_h$ 为 $P_h'$ 换 $p'$ 成 $p$ 的读数。$b^2P_h$ 也在两端相等，因为其两个变量都带 $\theta$，在插入点为零。固定 $h$ 后用 $C^1$ 张量逼近，正如 t16w 重原子稿 (4) 后。于是 $P_h\ge c_2>0$，由固定 $w$ 正下界和 (5) 得到。

可在输入放一枚光滑乘子 $F$，由固定盒截断、$V_L/l^2,V_R/h^2$ 的紧支截断和 $P_h$ 的下端截断相乘所得。在上述允许读数的邻域均为一，在其支撑与导数支撑上有 $P_h\ge c_2/2$、$V_L\le C l^2,\ V_R\le C h^2$。这些读数可在外端先取紧集再用光滑分隔移槽。按照[普通输出移槽](../../20261211-conformal-locality/marginal/cluster.md#一次移槽)，
$$
                \langle\widetilde\xi_h,u_*\rangle
                            =\langle\widetilde\xi_h,T F\psi\rangle .
$$
由 $P_h$ 的核及 $k$ 离零支撑，$V_R\ge c h^2$，因为 $2W V_R$ 是两次右团取样中平方距离的未归一积分。固定盒及[两团近似](../../20261211-conformal-locality/midpoint/tube.md#定位到两点分布)给 $Q\le C h$。反过来，对任意 $t'\in U$，在右窗内的两枚位置均为正的内部位置，与左参考位置有固定间隙。若它们相距至少 $c h$，至少一枚到两枚参考位置的最近距离不小于 $c h/2$。按 $P_h$ 的正下界对两样本积分，即给任何运送到 $\rho_{t'}$ 的平方费用下界 $c' h^2$，长度单位在固定盒中可比。因此 $Q\ge c h$。同时存在两枚同号点且质心为零，故 $\#\mu>2$。

最后 $\mathcal G(V_L)\le C V_L,\ \mathcal G(V_R)\le C V_R$，而 $\mathcal G(P_h)\le C h^{-2}$ 由直接微分平滑核。故 $|F|^2+l^2\mathcal G(F)$ 由 (3) 中所列事件的指示乘固定常数控制。用调和输入的质量型和[临界域 (5)](../../20261211-conformal-locality/marginal/compact.md#按真实磁幂计的临界域)，有
$$
            c_0\le C m(h)\|T F\psi\|
                       \le C' m(h)m(l)\sqrt{\nu(\text{上述事件})}.
$$
这就证明 (3)。

**边界。** (1) 只限制删去精确两位置后的管质量。若归一后的该量无界，本页没有证明 (2) 仍成立。若有同号异点的幂上盖，则前一稿的严格幂增益已迫使这一无界分支。
