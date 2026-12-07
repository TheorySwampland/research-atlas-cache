# 在有限柱两端比较轴键与斜键

取[成对格层](paired-source-layer.md)的两窗、切口、$\omega_{yz}=RA_R^{-2}g(y/R)f(z/R)$ 和 $\mathcal C_R$。在物理上半空间内保留 $|X_q-y_q|\le K$，包含中央层。写 $b=r\sinh(2\beta_c)/2$，$Q=A\sigma_X-bW_X$。[中心条件均值](reflected-ursell-response.md)将这一薄层内十组四次和一组六次的完整和化为
$$
 \mathfrak B_R(K)=2\mathcal C_R-
 \sum_{y,z}\omega_{yz}\sum_{X}\langle d_XQ_X\sigma_y\sigma_z\rangle . \tag{1}
$$
在 $X=y$，原得分给 $D_y(z)$，因而 (1) 的中心项是原本的 $2\mathcal C_R$。本文用 $R/A_R^2$ 的体项约定；若取原得分的 $R/2$，整个等式除以二。

## 柱的两端与物理切口

固定端点，令 $P=\{p\perp q:p_n>c_R\}$，$L_p=(y_q-K-1)q+p$，$U_p=L_p+q$，$\theta$ 为过 $y$ 的 $q$ 镜。简记
$$
 H(p,p')=\left\langle[\sigma_{L_p}\sigma_{U_{p'}}-
             \sigma_{\theta L_p}\sigma_{\theta U_{p'}}]\sigma_y\sigma_z\right\rangle .
$$
$K\ge1,\ K=o(R)$ 时 $z$ 在负侧。将左键减右键写作两种反射奇、偶端的乘积，$y$ 固定，故 $H(p,p')\ge0$，包括斜键。记 $\mathcal H$ 为 $\sum_{p\in P}H(p,p)$ 的原窗和。对 $P$ 内一条无向横键 $e=\{p,p'=p+i\}$，置
$$
 H_{\rm ax}(e)=H(p,p)+H(p',p'),\qquad H_{\rm dg}(e)=H(p,p')+H(p',p).
$$
对于每个边界站 $p$，其唯一外邻为 $p'=p-n$。记 $T_j=\sigma_{(y_q+j)q+p},\ V_j=\sigma_{(y_q+j)q+p'}$，令 $\mathcal J$ 为所有边界站上 $\sum_{j=-K}^{K-1}\langle(T_j V_{j+1}-T_{j+1}V_j)\sigma_y\sigma_z\rangle$ 的原窗和。则有精确分解
$$
 \mathfrak B_R(K)=2\mathcal C_R-(A-4b)\mathcal H
      +b\,(\mathcal L+\mathcal E+\mathcal J),                           \tag{2}
$$
其中 $\mathcal L$ 为内部横键的 $H_{\rm dg}-H_{\rm ax}$ 之和，$\mathcal E$ 为边界站的 $H(p,p-n)-H(p,p)$ 之和，均乘原窗。内部两个横键取向沿 $j$ 交叉望远镜，留下两个斜帽键。边界上直接展开
$\sum_{j=-K}^K(T_{j-1}-T_{j+1})V_j=T_{-K-1}V_{-K}-T_{K+1}V_K+\sum_{j=-K}^{K-1}(T_j V_{j+1}-T_{j+1}V_j)$。每站内外横邻合计四个，这给 (2) 的 $4b$。各帽差均可由[两腿反射界 (3)](source-annulus-flux.md)作横向无穷远耗尽；边界切口剪切有一维远尾。[原完整半空间的耗尽](flat-flux-exhaustion.md)

## 被两源隔开的横键有严格排序

令 $\eta_y,\eta_z$ 为两磁端相对于穿过 $e$ 中点、法向为 $i$ 的过键镜的侧号。如果 $\eta_y\eta_z=-1$，则存在只依赖 $\beta_c$ 的 $c>0$ 使
$$
 H_{\rm dg}(e)-H_{\rm ax}(e)\ge
      c\,[H_{\rm dg}(e)+H_{\rm ax}(e)]\ge0 .                           \tag{3}
$$
该界逐真实磁端、逐横键成立，与 $K$ 无关。

在 $\theta$ 与横键镜的四站轨道上，用归一化 $1/4$ 的自旋字符 $X_0,X_q,X_i,X_d$，其中 $d=q+i$ 表示双奇字符。置 $Y_d=-X_d$，其余 $Y=X$。取 $q$ 负侧以及横键的 $p$ 一侧为代表。两个左端站在轨道 $a=L_p,\ a'=U_p$，它们相邻。写
$$
 V=Y_0(a)Y_q(a')+Y_q(a)Y_0(a'),\qquad
 U=Y_i(a)Y_d(a')+Y_d(a)Y_i(a'),\qquad
 \Phi=Y_0(y)Y_q(z)-\eta_y\eta_zY_i(y)Y_d(z).
$$
外部轨道字段均取对应的代表站；$y$ 在固定面，只有 $0,i$ 两色。直接把相同、相反横坐标的两个键相加，再取 $q$ 镜差，得
$$
 H_{\rm ax}=4\langle(V-U)\Phi\rangle,\qquad
 H_{\rm dg}=4\langle(V+U)\Phi\rangle .                                \tag{4}
$$
两源的横向侧号是这里唯一的外部符号。在横镜分开两源时，$\Phi$ 的两项都带正号。四站轨道要么只激活一色，要么各色幅度均为 $1/2$ 且四个符号之积为正。固定面上的双站轨道只有两种纯色，接入四站轨道时同色耦合仍为正。跨过横键镜的轨道内耦合只含幅度。因而任一 $Y$ 单项式的迹非负。[四色符号展开](compact-shear-bridge.md)

相邻四站轨道允许一致地把 $V$ 的每个正项转入 $U$。在给定幅度的符号迹中，将每根同色铁磁边展开为 $\cosh h\,[1+\tanh h\,s s']$，故每色每边只有一个占据位。纯色轨道要求活跃色总次数为偶。混合轨道要求四色总次数模二为全零或全一。在插入 $\alpha(a)\beta(a')$ 的任一有权配置中，令 $a,a'$ 的幅度都取混合，保留与外界的旧边位。在这两个轨道之间翻转对应于 $e_\alpha+e_\gamma$ 的边位，把插入改为 $\gamma(a)\delta(a')$；$e_\alpha$ 是四色计数空间的基向量，加法模二。若 $\alpha+\beta=\gamma+\delta$ 为同一个反射字符，则 $e_\alpha+e_\beta+e_\gamma+e_\delta$ 必为全零或全一，故两个轨道都仍满足迹条件。旧有的其它有权边位继续有权，翻转的新边位的耦合严格正。只改有限条边，每根非零耦合及每种正幅度权都属固定有限集，权比一致从下有界；逆像数由旧的两个幅度类型数和局部边位数一致上盖。$a,a'$ 都在 $q$ 开半侧（$K\ge1$），中间确有全四色边。于是对 $\Phi$ 中的每个正单项式都得 $\langle U\Phi\rangle\ge c\langle V\Phi\rangle$。式 (4) 给 (3)。同侧源时 (4) 仍成立，$\Phi$ 中的两项相减。

这条界在实际 Ward 单位中已有非零读数。固定 $K\ge1$，每对端点仅取 $p=y_\perp-n,\ p'=y_\perp$，这是上半空间内一枚横镜分开两源的真键。其轴帽至少包括 $H(p',p')$。在过 $y$ 的 $q$ 镜上，保留 $L_{p'}$ 接 $z$ 的奇腿，偶腿由 $U_{p'}$ 到 $y$。可在一个依赖 $K$ 的固定半盒中保下这段偶路，因此
$$
 H(p',p')\ \ge c_K\, [G(z-L_{p'})-G(z-\theta L_{p'})].
$$
为证，在折叠的奇、偶标记 FK 表示中，用奇臂从 $z$ 接通 $L_{p'}$ 的事件偏置。取半盒涵盖全部 $K$ 格直偶路 $U_{p'}\to y$ 和 $L_{p'}$，并使这些开半侧站远离半盒的可动外边界。固定盒外，任选旧奇通路从 $z$ 首次入盒的站；可动半盒内删去预留直偶路后仍连通，可从入口绕至 $L_{p'}$。令这条绕路奇且开，预留路偶且开，关闭不需要的其余局部边。外界接通保留。改变的耦合和分量数均有固定界，故在原偏置下这种填法的概率至少为 $c_K>0$，一致于 $z,R$。[折叠有源有限填法](three-layer-response.md) 远点偶极是一串 $2K+2$ 个相邻轴向差，换元到上磁窗有界平移的一阶格差。固定 $K$ 时其原权为 $2(K+1)\mathcal C_R+O_K(R^{-1})$。由此单选的一枚横键就给
$$
 \sum_{y,z}\omega_{yz}[H_{\rm dg}(e)-H_{\rm ax}(e)]
       \ge c'_K\mathcal C_R-O_K(R^{-1}).                               \tag{5}
$$
常数从下不要求对增长中的 $K$ 一致。

## 全柱交叉配对的绝对误差

以 $W$ 上标表示 (2) 中各双线性读数只取两个跨越至外磁端的两点配对，局部真空配对在每个有向差中精确消去。对全部 $K=o(R)$，
$$
 |\mathcal L^W|+|\mathcal E^W|+|\mathcal J^W|
       \le C\frac{K+1}{R}\log\!\left(2+\frac{R}{K+1}\right)=o(1).     \tag{6}
$$
对 $\mathcal L^W$ 甚至可先在每条横键、每对磁端取绝对值，因而 (5) 的正超额由四点累积量给到同一绝对精度。

确实，$H_{\rm ax}-H_{\rm dg}$ 是 $(\Delta_i\sigma_{L_p})(\Delta_i\sigma_{U_p})$ 在 $q$ 镜下的奇差。由于 $y$ 在其固定面，每个交叉配对恰为
$$
  \Delta_iG(y-L_p)\ \Delta_i[G(z-U_p)-G(z-\theta U_p)]
$$
或交换 $L_p,U_p$，此处 $\Delta_i$ 移动横向起点。令 $s=p-y_\perp,\ \rho=|s|_\infty$，$a_R=\chi_R/R^3$。对 $\rho\le C_0R$，第一个因子至多 $C/(K+1+\rho)^2$，第二个至多 $C(K+1)a_R/R^2$，这里两磁窗的 $q$ 缓冲使 $z$ 到横跨两帽的所有格位相距至少 $cR$。原格混合二阶差与红外上界足以给出这两界。二维 $p$ 求和给 $\log(2+R/(K+1))$，再乘 $\sum\omega_{yz}=O(R^4/\chi_R)$ 得 (6)。对 $\rho>C_0R$ 用滑动红外，两个因子至多 $C\delta_R/\rho^2$ 与 $C(K+1)\delta_R/\rho^3$，$\delta_R=\chi_R/R^2=O(1)$；其二维远尾花 $O((K+1)/R)$。[原格各阶差与滑动估计](translation-current-estimate.md)

在 $\mathcal E^W$ 中，展开那一份 $n$ 向单格差。普通 $y$ 腿与有 $q$ 镜差的 $z$ 腿，一个取 $n$ 向一阶差，故近区每站至多 $C(K+1)a_R^2/R^2$，用到 $p$ 在物理切口使 $y$ 腿也离源有宏观缓冲。边界横坐标只剩一维。$\mathcal J^W$ 的斜线之差在每个面元由两个光滑两点核的混合二阶差及一阶差乘积控制：两种对角线的两个起点有同一中点，一阶项在两种磁端配对相加后消失。近区每站至多 $Ca_R^2/R^2$，共 $O(KR)$ 站。这两项的近区原权均为 $O(K\delta_R/R)$。一维远尾在 $\rho>C_0R$ 将 $a_R$ 换为 $C\delta_R/\rho$，导数尺度换成 $\rho$，给同一上界。因此 (6) 保留了半空间的真实边缘。

令 $W_{\rm col}$ 为 (1) 中带原系数的双线性部分的两个交叉配对（接触单列）。则
$$
 W_{\rm col}=-(A-4b)\mathcal H^W+o(1),\qquad A-4b>0 .                 \tag{7}
$$
确实 $A\ge1,\ r<1,\ t=\tanh\beta_c<0.226$ 给 $4b\le 2\sinh(2\beta_c)=4t/(1-t^2)<1$。[原格临界耦合区间](full-source-star.md)

在[非零接触记录尺度](source-layer-cancellation.md)，对任意 $1\le K=o(R)$，$\mathcal H^W\asymp K T_R$。其两个轴帽配对均是 $G(y-U_p)$ 乘 $G(z-L_p)-G(z-\theta L_p)$，或交换 $U_p,L_p$，故非负。在 $\rho\le C_0R$，固定 $s$ 后将 $q$ 镜差拆为至多 $2(K+1)$ 个轴向步差；把一步移回原上窗，每步的 Ward 读数一致为 $O(1)$，且 $G(y-U_p)\le G(s)$。大于 $C_0R$ 的二维尾由 $C(K+1)\delta_R^2/\rho^3$ 上盖乘原磁权，总计 $O(K\chi_R/R)$。下界只用 $b_0R/2\le\rho\le b_0R$，其中 $b_0>0$ 充分小，物理切口自动满足。在每个 $q$ 单步移位中，上窗一阶差与原接触所用的中心一阶差误差为 $O((K+1+|s|)/R)$ 在 Ward 单位中；由上窗的光滑性及归一化两窗配对的统一界即得。每一步因此仍至少为 $c_0/2$，其中 $\mathcal C_R\ge c_0$。同一环的普通腿按轴向 MMS 及记录尺度有 $G(y-U_p)\gtrsim a_R$，故二维环给 $cK R^2a_R\asymp K T_R$。

沿[成对薄层 (14)](paired-source-layer.md)的慢厚度，连同中央层 $\mathfrak B_R(K_R)=o(T_R)$。设 $C_{\rm col}$ 为相同双线性端面及切口按原系数的四点累积量之和，(1)、(7) 给
$$
 C_{\rm col}=(A-4b)\mathcal H^W+o(T_R).
$$
这将轴向热响应的大量级及原系数确定到 $o(T_R)$，同时 (6) 给三个非轴向交叉配对绝对 $o(1)$。对于完整原 Ward 等式，(2) 中实际轴帽、带符号的横帽修正、侧面剪切以及柱外体项仍须共同匹配到绝对 $o(1)$。逐横键排序 (3) 在同侧源的区域不能直接相加为全截面的单侧界。

## 用穿源层定出轴帽的接触修正

以 $X_0=y+s,\ s\perp q$，令 $\mathcal M_\Pi^W$ 为中央层 $d_{X_0}\sigma_{X_0}$ 的全部交叉配对，即 $\sum_{y,z,s}\omega_{yz}{\bf1}_{(X_0)_n>c_R}G(s)D_{X_0}(z)$。接 $y$ 的奇腿在此为零。定义原两点格层质量差
$$
 V_h(s)=G(s)-G(s+hq),\qquad V_h=\sum_{s\perp q}V_h(s).
$$
对 $1\le K=o(R)$ 有
$$
 \begin{split}
 \mathcal H^W={}&(2K+1)\mathcal M_\Pi^W
       -2[(K+1)V_K+K V_{K+1}]\,\mathcal C_R\\
 &\qquad+O\!\left(\frac{(K+1)^3 T_R}{R^2}\right),
 \qquad V_h\asymp T_h\gtrsim h^{1/3}.                                  \tag{8}
 \end{split}
$$
于是对任意预定的 $K$ 满足 $K^3T_R=o(R^2)$（特别是 $K=o(R^{1/3})$），(7) 扣除 $(2K+1)$ 份带系数的中央层交叉配对后，余下的交叉配对为
$+2(A-4b)[(K+1)V_K+K V_{K+1}]\mathcal C_R+o(1)$。
其幅度与 $K T_K\mathcal C_R$ 同阶，误差为绝对小量。这一系数由原格二点函数计算；(8) 对厚度的估计独立于先前为完整四次、六次选择的慢尺度。

写 $B_R(h,s)$ 为 $\mathbf1_{(X_0)_n>c_R}[G(z-X_0+hq)-G(z-X_0-hq)]$ 对 $y,z$ 的原窗和。对每个 $s$，它非负且 $B_R(1,s)\le C$；把一次 $q$ 格差移到原窗再用平移包络即可。两份轴帽给
$$
 \mathcal H^W=\sum_s\big[G(s+Kq) B_R(K+1,s)
                             +G(s+(K+1)q) B_R(K,s)\big].
$$
可在此把 $B_R(h,s)$ 换为 $h B_R(1,s)$，总误差 $O((K+1)^3/R)$。实际地，在 $|s|\le C_0R$，转移 $q$ 格差不移动物理切口指示，中心 Taylor 余项给 $|B_R(h,s)-hB_R(1,s)|\le Ch^3/R^2$。乘普通腿并求和至多花 $C h^3 T_{C_0R}/R^2\le C h^3/R$。外区对原 $G$ 直接用三阶格差，普通腿与纵向差的乘积至多 $Ch^3\delta_R^2/|s|^5$，原窗下的二维尾为 $O(h^3\delta_R/R)$。

对 $|s|\le cR$，切口指示自动为一。由于 $V_h(s)=V_h(-s)$，在与它求和时 $B_R(1,s)$ 可换为 $[B_R(1,s)+B_R(1,-s)]/2$。将两个横向平移和一次 $q$ 差均移到上窗，该平均与 $2\mathcal C_R$ 相差至多 $C|s|^2/R^2$。其余 $s$ 仍用一致常数。减去 $(2K+1)\mathcal M_\Pi^W$ 后，只剩 $-B_R(1,s)[(K+1)V_K(s)+KV_{K+1}(s)]$ 的和及上述纵格差误差。对 $1\le h\le cR$ 有
$$
 \sum_s V_h(s)\min(1,|s|^2/R^2)\ \le C h^2T_R/R^2.                  \tag{8a}
$$
在 $|s|\le h$ 用阈值 $h^2/R^2$ 乘 $G(s)$。在 $h<r=|s|_\infty\le R$，横向反射偶性及原格二阶差给 $V_h(s)\le C h^2\chi_r/r^5$。乘 $r^2/R^2$ 并在每壳 $O(r)$ 站上求和，费用至多 $C(h^2/R^2)\sum_{r\le R}\chi_r/r^2$。写 $Q(j)=G(jq)$，则 $\chi_r\le C[1+\sum_{j\le r}j^2Q(j)]$，而 $\sum_{r\ge j}r^{-2}\le C/j$。面的 $\ell^1$ 距离为 $j$ 的一圈有至少 $c j$ 个站，每站 $G(s)\ge Q(j)$（MMS）。故上述一维和至多 $CT_R$。对 $r>R$，滑动红外给 $V_h(s)\le C h^2\chi_R/(R^2r^3)$，二维尾至多 $C h^2\chi_R/R^3\le C'h^2T_R/R^2$。这证明 (8a)。纵格差误差内区本为 $C h^3T_{C_0R}/R^2\le C'h^3T_R/R^2$，外区为 $O(h^3\chi_R/R^3)$，也服从同一界。因此 (8) 的误差包括实际切口及整个无穷远尾。

为证 $V_h\asymp T_h$，在 $|s|\le h$ 直接上盖为 $T_h$。其外用二阶格差和滑动红外上盖为 $C h^2\,\chi_h/(h^2|s|^3)$，二维求和至多 $C\chi_h/h\le C'T_h$。反向取 $J=\lfloor\delta h\rfloor$，$\delta>0$ 充分小。$|s|\le J$ 上 $G(s+hq)\le C\chi_J/(J^2h)$，其总量至多 $C\chi_J/h\le T_J/2$，由 $T_J\ge\chi_J/(2J+1)$。$T_J\ge c_\delta T_h$ 是固定倍率平面盒比较，沿各坐标单调移动小盒至原点即可。因此 $V_h\ge T_J/2\ge c T_h$，有限小 $h$ 的严格正性由原铁磁镜差给出。[层差质量界](flat-displacement-order.md) · [滑动红外与原格梯度](flat-flux-exhaustion.md)

(8) 的误差在所有亚宏观厚度上也满足
$$
 C (K+1)^3 T_R/R^2\ \le\ C' K T_K\,(K/R)=o(K T_K)
 \qquad(1\le K=o(R)).                                                 \tag{9}
$$
在 $K<|s|\le R$ 积分滑动红外 $G(s)\le C\chi_K/(K^2|s|)$，用 $\chi_K\le(2K+1)T_K$，即有 $T_R\le C(R/K)T_K$。因此沿非零接触尺度，在 $\mathcal H^W-(2K+1)\mathcal M_\Pi^W$ 中，负的 $K T_K$ 级接触修正对任一 $K=o(R)$ 都有相对 $o(1)$ 的误差。

## 扣除中央层后四点累积量的符号与系数

对同一带系数分解，记 $\mathfrak B_R(K)=2\mathcal C_R+W_{\rm col}(K)+C_{\rm col}(K)$。$K=0$ 指真正的中央层，$\mathcal H^W(0)=\mathcal M_\Pi^W$。式 (6)–(7) 对 $K=0$ 的交叉配对同样给 $W_{\rm col}(0)=-(A-4b)\mathcal M_\Pi^W+O(R^{-1}\log(2+R))$：此时一个帽端在 $q$ 固定面，只需上述格差上界取镜深 $0$ 或 $1$，侧面内部和为空。

在非零接触记录尺度上，可选择 $K_R/R\to0$、$K_R\ge cR/\log R$，使这一次**实际四点累积量**在减去同样多个中央层后满足
$$
 \begin{split}
 C_{\rm col}(K_R)-(2K_R+1)C_{\rm col}(0)
  ={}&-2(A-4b)\mathcal C_R\big[(K_R+1)V_{K_R}+K_RV_{K_R+1}\big]\\
     &+o(K_RT_{K_R}).                                                \tag{10}
 \end{split}
$$
主项严格为负，幅度与 $K_RT_{K_R}$ 同阶。在所选记录尺度，$T_{K_R}/T_R=O((K_R/R)^{d_*-1})\to0$，所以 (10) 量到的确实小于柱的 $\Theta(K_RT_R)$ 首项。这里 $C_{\rm col}$ 是收回两自旋键通量后的四点累积量。原始六点全连通与 $(3+1)(1+1)$ 分裂在不同厚度的单独估计见[切面估计 (4)–(7)](cut-avoidance-bound.md)。

具体地，对每个固定 $j$ 足够大，由[固定宏观厚度的估计](cut-avoidance-bound.md)有 $\mathfrak B_R(\lfloor R/j\rfloor)=o_j(\chi_R)$，并且原中央层 $\mathfrak B_R(0)=o(T_R)$。选递增的阈值 $R_j\ge e^j$，使 $R\ge R_j$ 时两项在各自单位内都至多 $j^{-5}$，在 $R_j\le R<R_{j+1}$ 取 $K_R=\lfloor R/j\rfloor$。按坐标向原点移动小盒给 $\chi_R\le C j^3\chi_{K_R}$，而 $\chi_{K_R}\le(2K_R+1)T_{K_R}$；又由 (9) 证明中的比较有 $T_R\le CjT_{K_R}$。故
$$
 \mathfrak B_R(K_R)-(2K_R+1)\mathfrak B_R(0)=o(K_RT_{K_R}).
$$
在此式扣除接触差 $-4K_R\mathcal C_R=O(K_R)$，再扣除由 (7)–(9) 求出的交叉配对差，即得 (10)。重复中央层的配对误差为 $O(K_R\log(2+R)/R)=o(K_RT_{K_R})$。原始 Ward 归一化还需要合回整个半空间，确定下文所列的阶一读数。

## 柱外的原配对

在同一对原磁源上还能比较互补柱的带符号读数。令 $W_{\rm ext},C_{\rm ext}$ 为 $|X_q-y_q|>K$ 内同一双线性通量的交叉配对、四点累积量，用半空间耗尽定义差；只有含中央层的柱计入接触。物理切面与两窗相隔固定法向距离。按本篇 $R/A_R^2$ 约定，整个上半空间双线性配对恰为 $-2rW_1$，其中 $W_1$ 是单位切面 $N_1$ 的交叉配对。于是对任意 $K=o(R)$，在没有场强拟合的原单位下
$$
 W_{\rm ext}=(A-4b)\mathcal H^W-2rW_1+o(1).
$$
这里 $W_1$ 可直接用原二点计算；若采用[固定切向位移的二点输入 (1)](fixed-shift-spectrum.md)，$W_1=2\gamma L_c\mathcal C_R+o(1)$。另一方面，[整个单位切面的避让上界 (1)](cut-avoidance-bound.md)给 $N_1=o(T_R)$ 于上述记录尺度，$W_1=O(1)$ 仅用两腿格差。因而沿[成对格层 (14)](paired-source-layer.md) 所取的缓慢增厚序列，实际四点累积量满足
$$
 C_{\rm ext}=- (A-4b)\mathcal H^W+o(T_R),\qquad
 C_{\rm col}+C_{\rm ext}=-2r(N_1-W_1).
$$
两边各有 $\Theta(K_RT_R)$ 的大量。它们的整面带符号和若要给平移 Ward，必须达到 $-2\mathcal C_R+2rW_1+o(1)$；原避让上界给出的 $o(T_R)$ 尚不足以决定该值。
