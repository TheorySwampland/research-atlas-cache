# 差场递增测试的两磁腿

固定同一实际磁切线的两份独立副本 $X,Y$。面 $P=\{x_3=0\}$，$D=X|_P-Y|_P$，镜像为 $\theta$。使用 t15q [磁荷约定](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)，$\mathcal L_+=\mathcal L_X E_Y+\mathcal L_Y E_X$，$\mathcal L_X X(f)=\int f$。$G$ 为 $D$ 的光滑实柱函数，紧支面窗，函数及各阶导数至多多项式增长。递增指给输入加任何非负密度后函数值不降。可先取奇部，以下配对不变。

写 $K$ 为单层的径向二点核，$A(r)=\Lambda_X(X(0)X(r e_1))$ 为[远端热系数](../../20261211-tangent-uniqueness/defect/thermal-slope.md)，用固定光滑非负径向体窗作热单位。磁单位可先固定 $K(1)=1$。在 $x,y$ 都不在面上时置

$$
 Q_G(x,y)=\mathcal L_+[X(x)X(y)G(D)],\qquad
 C_G(x,y)=\mathcal L_+[X(x)Y(y)G(D)] .
$$

$Q_G$ 暂限 $x\ne y$。$C_G$ 允许 $x=y$，同点时为零。$Q_G$ 是仅在第一层加一条长键时带远端读数的一阶响应。确切地说，在原格固定远端并先对长键求导，配分项因 $E[(\sigma_o+\tau_o)G(\sigma-\tau)]=0$ 消失，随后传格极限，再取远端极限。未在极限律上给点值磁场加指数权。

## 结论

若 $G$ 递增，$x,y$ 同在上侧，$x\ne y$，则

$$
 \boxed{\quad
  |C_G(x,y)|\le Q_G(x,y)\le Q_G(x,\theta y).
 \quad}                                                     \tag{1}
$$

第一项允许两点在异侧，且

$$
 C_G(x,y)=-C_G(y,x)=C_G(x,\theta y).
$$

若另有 $0\le\nabla_zG(d)\le f(z)$，对所有输入 $d$ 和面位置 $z$ 成立，$f\ge0$ 是固定光滑紧支窗，则任一固定紧集内的面外点满足

$$
 \boxed{\quad
 |C_G(x,y)|\le Q_G(x,y)\le Q_{D(f)}(x,y)\le C_f A(|x-y|),
 \qquad 0<|x-y|\le 1 .
 \quad}                                                     \tag{2}
$$

上界常数可依赖紧集，允许两点逼近或跨过观测面，独立于 $G$ 的高阶导数、窗数和分辨率。$Q_{D(f)}(x,y)$ 作为函数对非零 $f$ 不能统一改进为 $o(A(|x-y|))$，即使两点都在一个与面保持正距的小球内。

## 有限图的两个正量

取同一有限零场铁磁图的两份独立自旋 $\sigma,\tau$，$S=\sigma+\tau$，$D=\sigma-\tau$。$G$ 可用任意站集，递增。根 $o$ 任意。有限图版 $Q,C$ 是把 $\mathcal L_+$ 换成乘 $S_o$ 后期望。交换两层并同时翻号保持 $D$ 不变，于是 $C$ 反对称，$Q$ 对称，且

$$
 \begin{aligned}
 2(Q-C)(i,j)&=E[S_o S_i D_j G(D)],\\
 2(Q+C)(i,j)&=E[S_o D_i S_j G(D)] .
 \end{aligned}                                               \tag{3}
$$

给定逐站乘积 $q_k=\sigma_k\tau_k$。$q=+1$ 和 $q=-1$ 两域上的 $\sigma$ 各自为零场双倍键铁磁，条件独立。前域承载 $S$，后域承载 $D$。第一行条件后等于 $E[S_oS_i\mid q] E[D_jG(D)\mid q]$。两因子分别由零场二点非负和 FKG 非负。第二行交换两点。任意非负根的平均也保留 (3)。若 $F-G$ 递增，(3) 同时给出

$$
 |C_F-C_G|\le Q_F-Q_G.                                        \tag{4}
$$

对 $G$ 的平滑格胞实现，用非负格胞平均的输入窗口核，$F=D(f)$ 时正好可用上述梯度条件。此处各个柱坐标的窗可带号。

现取站镜对称自由宿主，根和全部观测站都在镜面上。单独反射一层给 $C(i,\theta j)=C(i,j)$。对于 $T_i=(\sigma_i-\sigma_{\theta i})/2$，

$$
 Q(i,j)-Q(i,\theta j)=2E[S_o T_i T_j G(D)]\le0.                \tag{5}
$$

确实按[反号单流删除 (1)](../choice/magnetic/delete.md)，右端等于 $2$ 倍非负权下的删图之和。每张删图只在第一层删去镜外站，镜上读数全部保留。把缺站补为孤点，第一层 $\sigma$ 的逐键强度 $J'$ 至多为第二层 $\tau$ 的 $J$。给定 $q$ 后，$\tau$ 的键是 $J_{ab}+q_a q_b J'_{ab}\ge0$，仍无场。$S_o=(1+q_o)\tau_o$ 递增，$G((q-1)\tau)$ 递减，故配对非正。这是 t15q [伸缩稿 (4)](../../20261211-ising-c4-10-replica-coupling/plane/opening.md)的符号。单流删除虽以外场写在原稿，取镜面自旋的各个 Walsh 单项式就覆盖这里任意有限表。

## 取极限与短对

按自由耗尽、同一磁切线、远端的顺序取极限。根先在面内远处用非负平滑概率窗平均，按同层远距二点归一。$x,y$ 可先取不交于平面的正紧支体窗，同层时再要求两窗分离。平面迹及混合矩传递见[单面磁荷](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)。点极限用各自的[小壳代表](../local/point.md)，带远端时先将远腿投影到更外一圈固定壳，投影除以二点后仍有一致上确界，来自[有号投影](../../20261211-tangent-uniqueness/higher/signed.md)。同层需让两小壳分离，异层各取一枚即可。反射及交换关系连同 (3)–(5) 因而给 (1) 及 (2) 前两处不等式。

剩余项展开为

$$
 Q_{D(f)}(x,y)=\int_P f(z)
    \big[\mathcal L_X(X(x)X(y)X(z))-K(|x-y|)\big]d^2z .           \tag{6}
$$

记 $r=|x-y|,\ s=|x-z|$。中括号是两对磁腿的归一协方差，一腿已送到无穷远。其值非负，由 Lebowitz 上盖为 $K(|x-z|)+K(|y-z|)$。故 $s\le C_0 r$ 部分的积分至多 $C_f r^2 K(r)$，这里用磁滑动上指数 $\beta<3/4$。

为处理 $s>C_0r$，在给出切线的原格半径 $R$ 上，记 $q_l=g_l^2$，$p_l=P(1,l)$，物理长度乘 $R$ 后取整。在固定紧集内有

$$
 K(r)\asymp q_{rR}/q_R,\qquad
 A(r)\asymp(q_{rR}/q_R)(p_R/p_{rR}) .
$$

后一项见[热系数传递 (4)](../../20261211-tangent-uniqueness/thermal/charge.md)及[逐点版](../../20261211-tangent-uniqueness/defect/thermal-slope.md)。比较只需对固定 $r,s$ 的所有充分晚格宽成立。在 $x$、$y$ 各自的 $r$ 比例小壳投影，把磁对换成上确界 $C K(r)$ 的读数并中心化。$X(z)$ 可在 $s$ 比例壳上投影，费用 $C\sqrt{K(s)}$。远磁腿可在包括三标的 $C s$ 外壳上投影，费用 $C/\sqrt{K(s)}$。最后两项相消。[热秩一 (1)–(2)](../../20261211-tangent-uniqueness/thermal/rank.md)给中括号上盖

$$
 C K(r) P(rR,sR)\le C' A(r)\,p_{sR}/p_R
                   \le C'' A(r)(1+s^{-d_*}),\qquad d_*<2 .        \tag{7}
$$

末步用[二维热窗的幂界](../choice/seam/sheet.md)，同样有 $r^2K(r)\lesssim A(r)r^{2-d_*}$。二维积分完成 (2)。

固定 $x$ 在上侧，$y\to x$。由同一热秩一式，(6) 除以 $A(r)$ 后趋于 $\mathcal L_X[\epsilon(x) X(f)]$，其中 $\epsilon$ 为[热插入 (1)](../../20261211-tangent-uniqueness/thermal/insertion.md)。具体先在原格将 $x,y$ 的中心化对换成 $L(\sigma_x\sigma_y)$ 乘 $x$ 附近中心化短键。因到其它插入有固定正距，除以 $A(r)$ 后配对误差 $O_x(r^\eta)$。对远腿先投影到上述外壳，这个误差上盖与远腿长度无关。固定内插入后送远腿至无穷，亦可用[局部热插入的壳代表](../../20261211-ising-c4-03-even-channel/algebra/insert.md)给出极限的定义。$f$ 非零时，[短键对远端磁荷 (2)](../choice/seam/charge.md)对其每个面点给出严格正的下界。在固定 $x$ 与有界面片之间可用统一常数。这证明了所述上盖的量级。

## 尚需的消去

[切向流](curl.md)需要双层核在两点重合时的导数及面外高度的变化。由 (2) 控制的是没有取导数的核。$A(r)$ 的[对数斜率](../../20261211-tangent-uniqueness/defect/thermal-slope.md)严格小于一，故这个幂不能直接支付一次差商。$C_G$ 自身在面外对角光滑，此处没有声称它继承 $Q_G$ 的热首项。
