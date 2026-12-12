# 一枚色标能严格读到热偶极和应力间的配对

ising-max-10，Lacia。用[热响应 (1)–(4)](thermal.md)（cccd21e6）、[双碰撞](strict.md#两次独立碰撞)（700264b6），t16w [键镜秩一 (1)–(2)](../../20261211-conformal-locality/thermal-seam/nearest.md)（Git blob f3f54705）及 t16v [热秩 (1)](../../20261211-tangent-uniqueness/thermal/rank.md)、[热荷 (4)](../../20261211-tangent-uniqueness/thermal/charge.md)、[热斜率](../../20261211-tangent-uniqueness/defect/thermal-slope.md)（a891ba5f、0e126d28 及后者所列点值传递）为候选输入。仍按同一实际磁切线读所有核。

## 严格正性

记 $\theta_i$ 为第 $i$ 轴反射，$V=\partial_1\mathcal E(0)$，$H=\ell_{12,X}$。在 $w_1,w_2>0$，置
$$
       J(w)=X(w)X(\theta_1w)
                -X(\theta_2w)X(\theta_1\theta_2w).
$$
则
$$
               \boxed{\qquad H(V J(w))>0 .\qquad}                  \tag{1}
$$
特别，对上述开象限任一紧子集有共同正下盖。$J$ 的原格替身只读第一张键镜的两枚类型，分别为 $S$ 色记正一、$T$ 色记负一，取两数之差再除该尺度磁二点单位。

## 读入一格热差

在原格 $V$ 用 $R\lambda_R h_e$ 实现。对正距外部读数，可以按键镜秩一稿 (2) 改为宽 $2j+1$ 的差商，$j=\lfloor tR\rfloor$。在固定内紧段上误差 $O(t^\gamma)$ 乘外读数的一次范数。以原点为中心，半径 $lR$ 的外侧条件代表上确界，按该稿 (1) 至多 $C(R\lambda_R)p_{\lfloor lR\rfloor}/(lR)$。因此可先固定 $t$ 用热响应稿的分离传递，再送 $t\downarrow0$，得 $V$ 的相容小壳代表，随 $l\downarrow0$ 仅多项式增长。与分离点配对时先将这些点各给定局部小壳再计一次绝对矩。这同时证明所得微分与实解析核导数一致。

$h_e$ 是热响应稿的第一种正多项式。格上 $J(w)$ 的未定标式正是同稿的第二种，取在 $w$ 的轨道而已。故 $H(V J(w))\ge0$ 且有该稿 (2) 的模长 Cauchy 式，$V_1,V_2$ 换成 $V,J(w)$ 即可。近似无穷远响应与去同位窗按该稿操作。对固定的 $V$ 需用的只是本节上确界。

## 由一点假零传到短对

若 (1) 在一处为零，同热响应稿 (3) 得 $H(VJ(w)P)=0$，对任意同色磁点对的乘积。令 $\chi_2(g)$ 为第二镜的奇符号，则
$$
           J(w)=\tfrac12\sum_{g\in\mathcal R}
                            \chi_2(g)X(gw)X(g\theta_1 w).
$$
在 $P$ 中用两份 $C_1(u,z)=\sum_g X(gu)X(gz)$。将两枚第一槽从不同方向靠近 $w$，如双碰撞稿除以 $K_X(\delta)^2$，只留两对各自碰撞，余下两枚第二槽再互相趋近至 $z$。$V$ 取固定小壳，$H$ 取固定大壳外代表，故双碰撞的估计不变。得到
$$
                         H(V J(z))=0
                  \qquad(z_1,z_2>0).                               \tag{2}
$$

固定 $y=(0,b,t)$，$b>0$，$z=y+l e_1$。用
$A_X(2l)=\Lambda_X(X(z)X(\theta_1 z))$ 为这对磁点的热荷，严格正。则
$$
       \lim_{l\downarrow0}\frac{H(VJ(y+l e_1))}{A_X(2l)}
           =H(V(\mathcal E(y)-\mathcal E(\theta_2 y)))
           =2b\, f_{E,X}(|y|)>0 .                                 \tag{3}
$$
末式将热响应稿 (1) 在第一热端沿第一轴微分，其他因子前有消失的一次坐标，故只用 $f_{E,X}$ 的连续性。

为核首式，先在格上将近对的两站各投到半径 $c l R$ 的完整盒边界，$c$ 足够小。两站乘积除以 $q_R$ 再减均值，上确界至多 $C q_{\lfloor lR\rfloor}/q_R$，热荷不变。除以热荷相对单位 $L(\sigma_u\sigma_v)/(q_R\lambda_R)$，按热荷稿 (4) 代价至多 $C\lambda_R p_{\lfloor lR\rfloor}$。减去同样热单位的中心化横键（先投到整对外侧的 $O(lR)$ 壳），热荷与均值均为零。到距 $y$ 固定小距离的外壳，由热秩稿 (1)、准乘和 $\lambda_R\asymp1/p_R$，条件误差为 $O_y(l^\gamma)$。取格极限，热荷点值由热斜率稿给出。此替换可与原点热偶极及无穷远响应共用，因为它们已有正距分开的有界或二次代表。两对的均值精确相消，证 (3)。与 (2) 矛盾。

正紧段的共同性可按热响应稿末节反设抽切线。这里 $V$ 的宽差商逼近误差对切线一致，先固定差商宽度再送零即可。
