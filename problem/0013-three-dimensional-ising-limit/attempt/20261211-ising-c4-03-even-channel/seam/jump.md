# 正扩张的分离跳核恰为真面两点核

ising-03，Lacia。采用[正扩张](extension.md)、[位置定位](position.md)、[记录导数](record.md)及全部候选输入。原格换站强度的首项与 t16x [精确位置耗散 (4)](../../20261211-ising-kac-fold/mirror/jump.md)相同。该稿采用条件独立抽两个符号的边核，本页仍用[两站方格 (3)](edge.md)的中点权，故下面只用换站总率。另用 07 端[带记录方程 (2)](../../20261211-ising-c4-07-radial-comparison/shell/mark.md)及[全平面积分](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)。本页检查的是未松弛型在通常测试上的值。

## 结论

$e=(\xi,y), e'=(\xi',z)$，$q_t$ 如[正扩张 (1) 后](extension.md)。对支撑在互隔紧位置片上的任意有界联合函数 $a,b$，
\[
 \boxed{\quad
  \lim_* \frac1{2t}\langle a,Q_t b\rangle
       = E\iint a(\xi,y)b(\xi,z) k(y,z)\,M(dy)M(dz).
 \quad}
 \tag{1}
\]
所以对于所有有限和 $v=\sum_i f_i(y)\rho_i(\xi)$，$f_i$ 光滑紧支，$\rho_i$ 是有限预测的有界光滑函数，
\[
 \boxed{\quad\mathcal E^\circ(v,v)
    =E\iint |D_z v_y|^2\,M(dy)M(dz)
       +E\iint k(y,z)|v_y-v_z|^2\,M(dy)M(dz).\quad}
 \tag{2}
\]
以下同时核对跳至无穷远是否可能留项。主结论只在实际切线上使用，未假定已知尺度律。

## 一次宏观跳转的下盖

令 $0\le\chi\le1$ 连续、对称，支在互异位置对的一个紧集，投影包含于固定紧片 $D$ 内。原格中 $s_R=cR/2$，$x_i=D_i^R u_{H,R}>0$，$\lambda_R=\mu_R^1$，$k_R$ 取[信息稿 (8)](information.md)前的两根比。令 $J$ 为[原格空间跳转](edge.md)的非负核。$S_R$ 取 $s_R J$ 乘 $\chi(i/R,j/R)$，再乘一个对称截断，要求固定 $i,j$ 外图样后两站四种填法中的每一个都满足 $\lambda_R(D)\le B$。$B>0$ 先固定。这里可用一枚连续非负紧支面窗在 $D$ 上恒一的积分替代 $\lambda_R(D)$，下文只用其统一矩和对 $D$ 内质量的上盖。

有 $\|S_R\|_{2\to2}\le C_\chi B$ 一致于 $R$。确实，在这组分离位置对上，$i$ 边换到 $j$ 边的总系数为
\[
 d_{ij}=p_j(+\mid i+)-p_j(+\mid i-)
        =(2+o(1))\,m_j\kappa_i\kappa_j
               \Gamma_\eta(\sigma_{(i,1)},\sigma_{(j,1)})
        =(2+o(1))\,m_j x_i x_j k_R(i,j).
 \tag{3}
\]
第一式把中点权两项相加，$\lambda$ 消失。第二式可用 t16x [翻转 (5)](../../20261211-ising-kac-fold/mirror/flip.md)及[精确位置耗散 (4)](../../20261211-ising-kac-fold/mirror/jump.md)。具体地，两个非相邻面站的上半配分函数交叉比是 $1+4\eta_i\eta_j\kappa_i\kappa_j\Gamma_\eta(\sigma_{(i,1)},\sigma_{(j,1)})$，下半相同。故条件正赔率的对数差为 $8\kappa_i\kappa_j\Gamma_\eta(1+o(1))$。乘 logistic 导数 $m_j/4$ 得 (3)。协方差一致趋零，因自由壁臂或两根上盖。$k_R$ 在分离紧片有共同上盖。对跳转后的 $x_j$，把 $i$ 改成任一符号仅改变固定倍。$x_i$ 自身不读 $i$。故 $S_R x$ 逐边至多 $C_\chi B x$，自伴性和加权 Schur 界给范数上盖。

补充两个局部比较。截断只需查看一枚固定紧片里的根。对这样的根，一处面站翻动使正磁窗的根响应改变至多固定倍，且当改动站与两端都相距 $\gtrsim R$ 时为相对 $o(1)$。确实上端正窗按固定步数 Harnack 与该根同轴的正窗比较，再用[响应比 (3)](../../20261211-ising-c4-05/evolution/ratio.md)即得固定倍。对相对 $o(1)$ 用[有号标定 (4)](../../20261211-ising-c4-07-radial-comparison/shell/calibration.md)及响应比 (3)，在固定紧片内 $x_j$ 对轴参考还有确定正比例下盖。因而剪掉截断的代价可由 $\lambda_R(D')>c_\chi B$ 的事件支付，$D'$ 为包含所有实际截断位置的固定紧片。

现在取[正扩张](extension.md)的辅助空间，记 $P_R(t)=W_{s_R t}$，$P_R^0(t)=\exp[-t(s_R K+S_R)]$。移去一部分正跳转后 $P_R^0(t)$ 仍保正，且在正函数上受 $P_R(t)$ 支配。确实固定 $R$ 用 $K_0+I$ 为基项作正扰动展开，删去部分换站仍保正。故二者均为收缩，差的算子范数至多 $t C_\chi B$。保留恰好一次 $S_R$ 有
\[
                 P_R(t)\ \ge\ \int_0^t P_R^0(s)S_R P_R^0(t-s)\,ds
\]
为保序意义的下盖。对任意非负 $a,b$ 的嵌入向量使用。对 $\mathcal I a$，$0\le s\le t$，$P_R(s)$ 与恒等的作用差在辅助空间的范数上盖为
$\langle a,(I-Q_t)a\rangle^{1/2}$，直接用每个非负生成元的谱序。它在 $t\to0$ 的所选超滤子下趋零，因[正扩张](extension.md)的有限域稠密及压缩性。对 $P_R^0$ 再多付 $t C_\chi B$。不需交换时间积分和超极限，在每个 $R$ 先用 $s=t$ 的谱上盖估计整个误差即可。于是
\[
        \lim_* \frac1{2t}\langle a,Q_t b\rangle
            \ \ge\ \tfrac12\langle \mathcal I a,[S_R]\mathcal I b\rangle .
 \tag{4}
\]

对非负有界位置和面磁柱测试，先在两端取[嵌入稿](extension.md)中的连续局部微观乘子 $\psi_l$，可选为柱函数。固定 $l$ 后，在互隔位置上其值不受另一处符号影响。面磁柱可先取 Lipschitz，改一站的代价 $o(1)$，另一端的 $x_j$ 的相对改动也是 $o(1)$。故可按 (3) 的总率取同一图样计算，(4) 右端成为
\[
 E\iint \chi\,a(\xi_R,y)b(\xi_R,z)\,k_R(i,j)
                 \psi_{l;i}\psi_{l;j}\,\lambda_R(dy)\lambda_R(dz)
\]
保留截断，另有 $o(1)$。代价一致有界，因为固定片质量有所有固定矩。用截断去掉的区域在 $\lambda_R(D')>c_\chi B$ 内。对固定 $l$ 在上述格极限中，可先把两端的 $\lambda_R^{\psi_l}$ 和无标记的 $\lambda_R$ 共同传递到[单站标记 (1)–(2)](sample.md)的极限。若使用硬截断，对去掉的费用以非负连续上界控制尾，如 $\min(1,\lambda_R(D')/(c_\chi B))$，$D'$ 也换用连续上盖窗。于是只需对固定 $B$ 先取格极限，再送 $l\to\infty$。由 $\nu(\psi)=\nu(\psi^2)$，两份乘子恰各贡献一。最后送 $B\to\infty$，得到
\[
 \lim_*\frac1{2t}\langle a,Q_t b\rangle
        \ge E\iint\chi(y,z)\,a(\xi,y)b(\xi,z) k(y,z)\,M(dy)M(dz).
 \tag{5}
\]
对有界 Borel 非负测试，先在 (4) 的右边固定 $B$，以同界柱测试二次逼近。辅助空间右边按 $S_R$ 的范数界连续。真面右边及刚才的尾界按有界逼近子列通过，因为分离片上的 $k M M$ 的两端边际对 $\mu$ 绝对连续。再送 $B\to\infty$ 即得 (5)。

## 分离部分的正差

以下对有界函数乘积与其有限和使用记号
\[
        J(G)=\lim_{\ell\downarrow0}\lim_*
             \frac1{2t}\int \chi_\ell(y,z)G(e,e')\,dq_t .
\]
$\chi_\ell$ 非负连续，仅按 $|y-z|$，在距离小于 $\ell$ 时为零、大于 $2\ell$ 时为一，单调增至互异点指示。只用于至少一端在固定紧集的分离测试，或带有有限能量的差因子。单调增的非负项可直接取极限，有号项用正负部分或 Cauchy。记 $J_0(G)$ 将 $G$ 取在 $(\xi,y),(\xi,z)$ 后对 $E k M M$ 积分，$N=J-J_0$。由 (5) 有 $N\ge0$。为明确此记号，先在给定分离的有界两片上把有限个有界因子按值作有限分割。对矩形内的非负函数值，用 (5) 逐项作比较，有限和及一致极限保持。固定正距且一端紧支的 $q_t/t$ 质量一致有界，由[位置定位 (3)](position.md)的覆盖证明。另一端可含无穷远，先将 (5) 右边的 $\chi$ 送至无穷，左端始终可保留全部远处，因为非负。一般 $\chi_\ell$ 在所需区域可用有限个分离矩形上的乘积和一致逼近，远处恒为一。最后再取 $\ell\downarrow0$。以下正差的乘积不等式只用这种正泛函解释，未先假定在无穷远不存在剩余量。

取 $b=b_X$，$X$ 为正高度预测。对任一紧支光滑 $f$ 和有界光滑预测函数 $\rho$，
\[
                   N\big(\rho(\xi)\,\Delta f\,\Delta b\big)=0 .
 \tag{6}
\]
确实对 $\mathcal E^\circ(f\rho,b)$ 按 $\Delta(f\rho)=f(y)\Delta\rho+\rho(\xi')\Delta f$ 分开。第一项由[记录导数 (2)](record.md)及 Taylor 给
$E\iint f(y)D_z\rho\,d_z b_X(y)\,M(dy)M(dz)$。第二项交换 $e,e'$ 后，按[位置定位 (3)](position.md)近对部分趋零，余下是 $J(\rho\Delta f\Delta b)$。另一方面正扩张 (2) 的原有限域式给
$\mathcal E^\circ(f\rho,b)=\langle f\rho,b_{AX}-V b_X\rangle$，正是 07 端[带记录方程 (2)](../../20261211-ising-c4-07-radial-comparison/shell/mark.md)的左端。减去共同项就得 (6)。以下只需 $\rho=1$。

## 一枚小磁窗消去正差

取紧支光滑 $f$，及与其支撑有固定正距的紧片，$x$ 在这片中，$0<s\ll1$。令 $b=G_s^x=b_{A_s^x}$，$B_s(x)$ 如[位置定位 (2)](position.md)，$X$ 暂表 $x$ 旁一枚固定小圆盘，$Y$ 为其补集。取圆盘使 $\operatorname{supp}f$ 与 $X$ 保持固定正距。下面 $J_{YX}$ 在第一位置属 $Y$、第二属 $X$ 时计算，其余记号相同。由位置定位 (2)，
\[
     0\le b\le C B_s(x)\le C s^p\quad\text{于 }Y,\qquad
     b\ge c/B_s(x)\ge c' s^{-p}\quad\text{于 }D_s(x).
\]
设
\[
            D_s=J_{YY}\big((f(y)^2+f(z)^2)|\Delta b|^2\big).
\]
这里 $D_s$ 无位置参数时表示一个数。用 (6) 取 $f^2$，由对称性和 $N\ge0$ 得
\[
 2N_{YX}(f(y)^2 b(e'))=
       2N_{YX}(f(y)^2 b(e))+N_{YY}(\Delta(f^2)\Delta b)
                    \le C(s^p+\sqrt{D_s}).
 \tag{7}
\]
最后用 $|\Delta(f^2)|\le|\Delta f|(|f(y)|+|f(z)|)$，$J((\Delta f)^2)<\infty$。对 $f^2 b$ 与 $b$ 配对，按正扩张 (2) 和[远处能量 (1)](../plane/energy.md)有
\[
     \mathcal E^\circ(f^2 b,b)
      =\langle f^2 b,b_{A u_{A_s^x}}-V b\rangle\ \lesssim s^2 .
\]
这里 $b_{A u_{A_s^x}}$ 表对面预测先作用 $A$ 再取梯度。远处能量给 $f b$ 二次范数 $O(s^{3/2})$，$f b_{A u_{A_s^x}}$ 为 $O(s^{1/2})$。后者把磁窗取高度平移导数，清洁壳代表多付 $C/s$ 即可。

对上式左侧，去掉 $J$ 部分后的近对极限非负。确实
\[
  \Delta(f^2 b)\Delta b=
       \tfrac12(f(y)^2+f(z)^2)|\Delta b|^2
         +\tfrac12\Delta(f^2)(b(e)+b(e'))\Delta b .
\]
后一项在近对消失，因固定 $s$ 时 $b$ 有界，用位置定位 (3) 及 Cauchy 即可。在 $Y Y$ 上其 $J$ 费用至多 $C s^p\sqrt{D_s}$。$Y X$ 上只需负部 $f(y)^2 b(e)b(e')$，对 $N$ 用 (7)，故
\[
 D_s\lesssim s^2+s^{2p}+s^p\sqrt{D_s}
         + (J_0)_{YX}(f(y)^2 b(e)b(e')).
 \tag{8}
\]

核对最后一项。两片有固定正距且实际积分只在紧片，故 $k$ 有确定上盖。由位置定位 (2)，
\[
       \int_X b(z)\,M(dz)\lesssim
       B_s(x)\sum_{\substack{r\ge s\\\text{二幂档}}}^{O(1)}
                \frac{L_r(x)}r,\qquad
             L_r(x)=r M(D_r(x))/B_r(x)^2 .
\]
最内档用 $b\lesssim1/B_s$，其余按环处理。每个 $L_r$ 由[小片质量 (1)](../mass.md)有一致的全部固定正矩。另一端 $b$ 由 $C B_s(x)$ 上盖，$M(P)$ 高矩有限，又 $E B_s^2\lesssim s^3$ 且 $B_s$ 有界。因此 Hölder 给任意固定 $\epsilon>0$ 的上盖
\[
      (J_0)_{YX}(f(y)^2 b(e)b(e'))\le C_\epsilon s^{2-\epsilon}.
\]
(8) 给 $D_s\lesssim_\epsilon s^{2-\epsilon}$。代回 (7)，有
\[
           N(f(y)^2{\bf1}_{D_s(x)}(z))
                \le C_\epsilon s^{p+1-\epsilon/2}.
\]
对任意与 $f$ 支撑有正距的紧片用 $O(s^{-2})$ 枚小圆覆盖，取 $\epsilon<2p-2$。由正性，$N$ 在该片与 $f$ 的支撑内片之间恒零。因此 (1) 成立，亦允许两端乘任意有界联合记录权。这里不需 $N$ 的可数可加性，每次只作有限覆盖。

## 不留远处费用

对 $Y$ 仍取 $f$ 所在的区域，这次令 $X$ 为所有充分远位置，$b$ 取另一枚小窗沿远处移动已不够。改用一个固定的正高度读数 $F$，使其梯度 $b_F$ 在 $f$ 所在的邻域有确定的正下界，且相对无穷远保持严格落差。取 $F=A_s^{x_0}$，$s$ 小固定，$f$ 限于 $D_s(x_0)$，则近处 $b_F\ge c s^{-p}$，远处 $b_F\le C s^p$，见位置定位 (2)。选 $s$ 足够小，落差至少为一。对 (6) 取 $f^2$。包含 $f$ 支撑和 $X$ 之间的环带的任一有界位置范围内，$N$ 的全部费用为零，先在分离处有限覆盖，再去对角。剩下的 $X$ 方向有确定符号，故 $N_{YX}(f^2)=0$。有限覆盖任一紧集即可排除一端紧支、另一端无穷远的剩余。由 (3) 的近对消失（这里指[位置定位 (3)](position.md)），对任意位置权的差平方，$J$ 即 $J_0$。最后 $v=f\rho$ 时展开差，记录平方项由[正扩张 (4)](extension.md)，交叉项由[位置定位 (5)](position.md)，位置平方项由刚证的等式。有限和逐对极化即得 (2)。

本页识别原有限域对普通测试的能量。对一般 $b_F$，尚可有额外连续能量，指定测试代数的能量逼近也须另证。
