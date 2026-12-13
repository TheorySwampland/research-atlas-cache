# 线外的热插入严格为负

取[带线极限](line-limit.md)及[磁二点严格比较 (2)](line-strict.md)的条件。$z$ 离缺陷正距，$\ell$ 为其附近的一条格键，$A_\ell=\sigma_i\sigma_j$。按[原格输入](input.md)用临界真空扣除和同一个 $\lambda_R$。有
$$
 \boxed{\begin{aligned}
   H_X(\Gamma;z)
    &:=\lim_R\lambda_R
                 \big(\langle A_\ell\rangle_0
                                -\eta_\ell\langle A_\ell\rangle_\eta\big)\\
    &=\lim_{\rho\downarrow0}
        \frac{\mathbb E X(\phi_{\rho,z})^2
                      -\mathbb E X[\Gamma](\phi_{\rho,z})^2}
             {\Lambda_X(X(\phi_{\rho,z})^2)}
                       >0 .
 \end{aligned}}                                                             \tag{1}
$$
第一式用趋于 $z$ 的任一键，第二式在小盒内的正标架读数。符号约定为 $H=-\langle\epsilon\rangle_\Gamma$。连续且在紧集上一致，适用于紧闭链和整直线。要求存在奇环绕的见证，零链的 $H$ 为零。另有[热秩一 (1)](../20261211-tangent-uniqueness/thermal/rank.md)的误差幂 $\zeta>0$，若 $r=|i-j|\ll R$，在同一正标架内
$$
     G_0(i,j)-G_\eta(i,j)= L(\sigma_i\sigma_j)
             (\langle A_\ell\rangle_0-\langle A_\ell\rangle_\eta)
                 [1+O((r/R)^\zeta)],                                        \tag{2}
$$
其中 $\ell$ 从 $i$ 出发，$i/R$ 在固定线外紧集，$1\le r$。这里未把 $\eta$ 看成有序铁磁弱图。

## 有号图给反向正消息

先取纯翻号，幅度全为 $\beta_c$。使用 t16v [正锥](../20261211-tangent-uniqueness/thermal/cone.md)、[严格配对 (1)](../20261211-tangent-uniqueness/thermal/strict.md)及 t16w [热接触的外消息证明](../20261211-conformal-locality/choice/magnetic/contact.md#外部正消息的热投影不能消失)。在半径 $c R$ 的正图表里，以所读键起点为心，取同心格面 $\Sigma_j$，半径 $r_j=D^j\asymp R$ 且有完整外缓冲。记 $\pi$ 为两份全格临界参考的联合律，$\pi_{0,\eta}$ 为独立全正、实际有号两份的联合律。令
$$
        b_j=\operatorname{proj}_{\rm oo}
                 \frac{d\pi_{0,\eta}|_{\Sigma_j}}{d\pi|_{\Sigma_j}},
        \qquad {\cal I}F=\frac{F(\sigma)-F(\tau)}{\sqrt2}.
$$
投影取两种域符号各自为奇的部分。则 $b_j$ 上确界一致有界，因为图表内稍大壁处可给定任意外部，图样混合给密度上盖。且 $b_j$ 属反向正锥。事实上写 $S=(\sigma-\tau)/2,T=(\sigma+\tau)/2$，每条外部边的指数中同域、异域系数分别为 $J+K,J-K$，$J=\beta_c,\ |K|\le J$。两者都非负。固定域标后，外部配分因子对格面符号的 Fourier 系数均非负，投影只截去不符奇偶的项。原格面内因子与参考相同。这正是反向锥条件，可先在有限图归一再耗尽。对面内偶函数
$$
          E_\pi[({\cal I}F)b_j]
                      =(\langle F\rangle_0-\langle F\rangle_\eta)/\sqrt2 .
                                                                            \tag{3}
$$
这里去掉的非奇奇项不配对。

取第 $j-1$ 面内两枚相距、宽度皆为固定正比例的体窗，以两窗自旋平均之积除以 $q_R$ 作 $F$。[磁二点 (2)](line-strict.md)给 (3) 的固定正下界，Wick 给参考二次范数上盖。故 $b_j$ 向内传一面后二次范数有固定正下界。另一端用
$$
              a_i=p_{r_i}^{-1}
                      E_\pi[{\cal I} A_\ell\mid\Sigma_i].
$$
此为正向锥消息，上确界有界，往外传一面有固定二次范数下界，取该面外两枚固定比例分离体窗为证，按[热分离 (1)](../20261211-tangent-uniqueness/thermal/separation.md)。上述常数固定后，选严格配对所需的块长 $m$，令 $i=j-m$。得
$$
       \langle A_\ell\rangle_0-\langle A_\ell\rangle_\eta
                 =\sqrt2\,p_{r_i} E_\pi[a_i b_j]\asymp p_R .                 \tag{4}
$$
上盖可直接用[局部条件估计 (1)](input.md)。下盖常数可依几何及线外紧集。这里把有序热接触证明中的宏观正差传播换成穿管，仅在全正参考上传递消息。

## 换成磁读数

以 $i$ 为中心在半径 $cR$ 的格面上取两份边际密度差。在两磁点各自半径 $c' r$ 的小盒投影，乘积成本 $Cq_r$，热荷不变。由热秩一，(2) 的绝对余项至多 $C q_r(p_R/p_r)(r/R)^\zeta$，而[两点热荷 (4)](../20261211-tangent-uniqueness/thermal/charge.md)给 $L(\sigma_i\sigma_j)\asymp q_r/p_r$。用 (4) 即得相对误差式。对 (1)，[单插入 (3)](../20261211-tangent-uniqueness/thermal/insertion.md)允许给任意壁记录，故归一格键与磁平方商之差在给壁后至多 $C\rho^\zeta$，在固定紧集统一。先取带线场极限，再取小窗，得 (1)。管内若另改键，仍用同一投影和[带线极限](line-limit.md)，所得 $H$ 相同。分离多点的热插入同样可在互离小盒依次投影，沿用原临界的真空扣除，结果完全由 $X[\Gamma]$ 和 $X$ 决定。

若同一切线另有 E，则由[热初级 (2)](primary.md)的局部展开及[带线变换 (1)](line-map.md)得到
$$
               H_X(g\Gamma;gz)=\Omega_g(z)^{-e} H_X(\Gamma;z).             \tag{5}
$$
具体地，(2) 用格磁对先投影再取分离点极限，热系数是[短距展开 (1)–(3)](ope.md)的 $B|x-y|^{e-2s}$，也可将该系数对两枚光滑窗积分。两磁点的临界扣除项和实际项在 $g$ 下同带磁权，距离比趋于 $\Omega_g(z)$，给 (5)。在整直线 $\mathcal L$ 的情形，平移、伸缩和轴旋转决定
$$
                H_X(\mathcal L;z)=h_*\,\mathrm{dist}(z,\mathcal L)^{-e},
                           \qquad h_*>0 .                                  \tag{6}
$$
未证明 E 本身。
