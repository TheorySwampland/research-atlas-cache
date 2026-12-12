# 负半面允许任意线性秩的次数下界

沿用[支撑外的物理梯度 (1)–(7)](outside.md)、[次数配对 (2)](form.md)、[代数曲线配对 (1)](curve.md)及其候选前提。此页将 t16x [负半面多项式](../../../20261211-ising-kac-fold/generator/outer.md)的表示类放大到不带任何系数范数限制的二次闭包。固定一条实际切线，$Q=(0,1)^2$，$Z=V(\mathbf1_Q)$，$H_\pm=\{\pm x_1>0\}$。

## 结论

* $\mathcal P_k^+$ 为有限和的 $L^2(\pi)$ 闭包。每项可用一份任意有界 $H_+$ 真面读数乘以至多 $k$ 个原始负半面磁窗 $\xi(g_j)$，$g_j\in C_c^\infty(H_-)$，允许空积。各项的窗、系数和秩均可任意。也包括一切使用整个平面磁窗的相应和，因为窗可按半面拆开，用 Wick 矩及切去薄带逼近。任一有限和即使系数无界，只要它自身二次可积，先将**所有**系数同时截在模不超过 $N$ 的共同事件上即可。
* $\mathcal C_{k,h}^+$ 也取有限和的二次闭包。每项允许同时读整个 $H_+$ 和一条次数至多 $k$ 的实平面代数曲线的开 $h$ 邻域内的任意真面记录，按[曲线稿](curve.md)的总次数约定。允许每项另选曲线。置 $\mathcal C_{k,*}^+=\bigcap_{h>0}\mathcal C_{k,h}^+$。

有共同的常数 $a,C<\infty$，使得若 $X$ 不是尺度固定点，就有 $c_X>0$ 满足
$$
 \boxed{\qquad
       \operatorname{dist}_2(Z,\mathcal P_k^+)\ge c_X e^{-C k},
        \qquad
       \operatorname{dist}_2(Z,\mathcal C_{k,*}^+)\ge c_X e^{-C k^a}
                \qquad(k\ge1).
 \qquad}                                                           \tag{1}
$$
后一式在充分大的 $k$ 还可用单个正宽度 $h_k=e^{-C'k^a}$。若 $X$ 已有尺度律，两份距离均为零，因 $Z$ 只读正半面。于是沿任意无穷子列取得比 (1) 相应下盖严格快的逼近，即足以在该切线上判尺度律。本文未取得所需的上盖。

## 只用一枚外片

更一般地，(1) 适用于任意 $G\in\operatorname{Dom}D_{H_-}$ 且 $D_{H_-}G\ne0$，常数 $c_G$ 允许依赖向量。由[局部单孔 (7)](outside.md)及局部闭合，存在一枚负半面内紧片 $K$，有界实权 $w$ 支在该片，$\|w\|_\infty\le1$，和一枚固定有界正高度紧支读数的预测 $u$，使
$$
  B_h(u,G):=a_h\int w(y)\langle\Delta_h^y u,\Delta_h^y G\rangle\,d^2y
                          \longrightarrow
                   \langle Du,w D_{H_-}G\rangle \ne0 .
                                                                    \tag{2}
$$
确实先取 $K$ 使 $G$ 的局部梯度在那里二次非零。先以全型域向量逼近 $G$ 的负半面图，再用正高度预测在全型域的稠密性，在 $K$ 上逼近梯度即可。允许将 $w$ 取为 $K$ 的指标。

固定 $0<\epsilon<\alpha-1/2$，有
$$
   |\langle\Delta_h^y u,\Delta_h^y J\rangle|
        \le C_{u,K,\epsilon}\exp(C_\epsilon m)
                 h^{1+\alpha-\epsilon}\|\Delta_h^y J\|_2,
                 \qquad y\in K ,                                   \tag{3}
$$
其中 $J\in\mathcal P_k^+$ 时取 $m=k$，$J\in\mathcal C_{k,h}^+$ 时取 $m=k^a$。说明两份既有配对稿的适用性。把其中每个孔的最外半径再限制在 $K$ 到 $H_+$ 的正距离的小固定倍内。对[次数配对 (3)–(5)](form.md)，所有正半面记录都属于共同资料 $\mathcal O$。在这些资料下替换长环记录时，磁窗乘积仍只使用至多 $k$ 个活动环的和，正半面系数不变。对[逐行配对 (3)–(8)](column.md)，正半面同样在固定资料中，不增加读到的列或例外行。[曲线计数](curve.md)因此原样成立。两处缩小最外半径仅在 $h$ 的幂前引入一份依赖 $K$ 的常数。先对固定有限和、正半面的有界连续柱系数传递原格估计，再以 Wick 及同界柱逼近扩到所有有界系数。曲线联合记录可先在允许的开集内用有界柱逼近。最后按固定孔的正交投影连续性取闭包。故 (3) 不带任何正半面系数或分项数的费用。

## 尺度的选择

令 $e=\|G-J\|_2$。由[支撑外稿 (7) 后](outside.md)，
$$
       \left(\int_K\|\Delta_h^y J\|_2^2\,d^2y\right)^{1/2}
                \le C h^{3/2}\|D_{H_-}G\|+|K|^{1/2}e .
$$
代入 (3)，$\gamma=\alpha-1/2-\epsilon>0$，得
$$
 \begin{aligned}
    |B_h(u,J)|&\le C_{u,K,\epsilon}\exp(C_\epsilon m)h^\gamma
                   \big(\|D_{H_-}G\|+h^{-3/2}e\big),\\
    |B_h(u,G-J)|&\le C_{u,K} h^{-1/2}e .
 \end{aligned}
$$
末行直接用[单孔对偶 (1)](dual.md)，不必 $J$ 在任何能量域。取 $h=\exp(-C'm)$，$C'\gamma>C_\epsilon$，在 $e\le h^{3/2}$ 时两行均趋零，与 (2) 矛盾。足够大的 $k$ 即得 (1)。对有限个小 $k$ 各取充分小的 $h$ 再调 $c_G$。最后取 $G=Z$，用[整负半面梯度 (5)](outside.md)即得命题。

此处的非固定条件只在最后用于保证存在一片非零的外部梯度。若从平面预测一侧攻反向，必须在整片负半面内控制某种高阶依赖，任意正半面的无代价辅助都已在 (1) 所允许的类中。
