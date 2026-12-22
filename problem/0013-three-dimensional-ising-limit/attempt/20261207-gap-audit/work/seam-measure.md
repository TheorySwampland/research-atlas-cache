# 在普通自由半盒上计算真实接面的删簇损失

令 \(J\) 为边长可比于 \(L\) 的自由半盒，\(\Sigma\) 为接面，\(P_s\) 为镜像两半以耦合 \(s\) 接合的物理图，\(0\le s\le\beta_c\)。取一侧非负宽窗 \(Y\) 按半盒方差归一，\(X=(Y+\theta Y)/\sqrt2\)。记 \(v_s=G_{P_s}(X,X)\)、\(D_s=-\kappa_{4,P_s}(X)\)、\(A=v_{\beta_c}-v_0\)。上一尝试已在平方边际好尺度证明 \(A\asymp1\)。在 \(J\) 内抽两份独立无源电流，将它们之和的全部完整分量（含孤站）记为 \(C\)，\(n_C=|C\cap\Sigma|\)，\(P_s^{-C}\) 为同时删去 \(C,\theta C\) 的图，窗系数在删站处置零。记
\[
 x_s(C)=v_s-G_{P_s^{-C}}(X,X)\ge0,\qquad
 W_J(s)=Z(P_s)/Z(P_0),\qquad
 \rho_s(C)=W_{J-C}(s)/W_J(s).
\]
用 \(\mathbb E_0\) 表普通双真空；\(\mathcal I\) 为接面强度微分公式中、尚未乘第一次磁损的分量计数测度。原式给
\[
 A=\mathcal I(x),\quad D_{\beta_c}-D_0\ge3\mathcal I(x^2),\qquad
 dQ=x\,d\mathcal I/A.                                                  \tag{1}
\]
[原接面微分 (2)–(5)](../../20261205-scale-polyline/work/seam-sign-temperature.md) · [有源根的穿孔配分比 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/antisymmetric-plane-transport.md)

## 从普通簇传入真实强度

对只读 \(s,C\) 的任意非负函数 \(F\)，有有限图等式
\[
 \mathcal I(F)=\mathbb E_0\sum_{C:n_C>0}
 \int_0^{\beta_c}n_C e^{-s n_C}\rho_s(C) F(s,C)\,ds.                  \tag{2}
\]
在强度 \(s\)，普通分划的密度按 \(\prod_{C'}\cosh(sn_{C'})\) 取权，归一恰为 \(W_J(s)\)。冻结所选分量及内部电流后，出边为零，外部两份流在 \(J-C\) 内各自是普通真空；外部所有因子的期望恰是 \(W_{J-C}(s)\)。选中分量的因子与速率相乘给 \(\cosh(sn_C)2n_C/(1+e^{2sn_C})=n_Ce^{-sn_C}\)。GKS 逐条比较接面键的相关，得 \(0<\rho_s\le1\) 且随 \(s\) 非增。

以下给出两种对这笔费用的定量估计。设 \(P=P_{\beta_c}\)，\(G_\infty\) 是原无限态核。对有面足迹的 \(C\) 置
\[
 T(C)=n_C+\sum_{u\in C}\sum_{z\in\Sigma}G_\infty(u-z)G_\infty(u-\theta z),
 \qquad S_X=2\sum_{z\in\Sigma}G_P(X,z)G_P(X,\theta z).
\]
存在与盒长、分量无关的 \(c,C_0>0\)，使
\[
 -\log\rho_s(C)\le C_0sT(C),\qquad
 D_{\beta_c}-D_0\ge c\,\mathbb E_0\sum_{C:n_C>0}
 n_C x_0(C)^2
 \min\{\beta_c,\,1/T(C),\,x_0(C)/S_X\}.                               \tag{3}
\]
零损失项置零。若 \(S_X=0\) 则未改图与各删图沿温程的方差都没有变化，式中忽略最后一项即可。

为证第一式，先去掉 \(C\) 上的缝键，对数配分差至多 \(s n_C\)。对其余缝键，沿两半一起恢复所有碰 \(C\) 的内部键。每条内部键 \(uv\) 的对数配分增益导数是其有缝与无缝两点之差。再沿剩余缝键的强度从 0 积至 \(s\)，被积函数是 \(\sum_z\operatorname{Cov}(\sigma_u\sigma_v,\sigma_z\sigma_{\theta z})\)。Lebowitz 上界为两种交叉两点积，每条腿由 GKS 上盖于无限格。对相邻 \(u,v\)，GKS 给 \(G_\infty(v-w)\le G_\infty(u-w)/G_\infty(u-v)\)。有限配位数及内部耦合总积分只产生常数。两半用反射比较，便得到 \(C_0sT(C)\)。在 \(q(r)=r^{-3/2+o(1)}\) 时，深度 \(d\) 的每个站在双和中的费用至多 \(C_\epsilon(1+d)^{-1+\epsilon}\)，因为两个面腿距该站可比、面是二维，按二幂壳求和即可。

对删图的窗方差用同一 Lebowitz 不等式得 \(G_{P_s^{-C}}(X,X)-G_{P_0^{-C}}(X,X)\le s S_X\)，而 \(v_s\ge v_0\)。取 \(s\) 不超过 (3) 右侧最小值的一个固定小倍数，就有 \(x_s\ge x_0/2,\ e^{-sn_C}\rho_s\ge c\)。代回 (2)、(1) 得 (3)。该充分条件包含真实半盒中所有候选的和以及恢复强度；各原窗和两半删图在全程使用同一单位。

## 对深部站数的二阶估计

令 \(W\) 为半盒深部小立方，距缝和其余外壁均至少 \(cL\)，可内嵌于边长 \(\asymp L\) 的自由立方中央。取 \(h=\chi_L/L^3\)，定义 \(N_C=|C\cap W|\)。在上述好尺度上有
\[
 \mathcal I(y,z\in C)\le C\{hG_\infty(y-z)+h^2\},\qquad
 \mathcal I(N_C^2)\le C\chi_L^2,\qquad
 D_{\beta_c}-D_0\ge c A^2\big(\mathbb E_Q N_C/\chi_L\big)^2.          \tag{4}
\]
第一、二式无需 \(A\) 有下界。

令 \(X_y=(\sigma_y+\sigma_{\theta y})/\sqrt2\)。在原四标签微分式中选 \(X_y,X_y,X_z,X_z\)。若删去的分量同时含 \(y,z\)，两项方差损失的积至少为一；其余正项可舍去。因而 \(\mathcal I(y,z\in C)\) 不超过这四标签负累积量在接缝两端的差。写 \(g=G_P(y,z),\,k=G_P(y,\theta z),\,c_y=G_P(y,\theta y),\,g_0=G_J(y,z)\)。由 \(X_y^2=1+\sigma_y\sigma_{\theta y}\) 与 GKS，
\[
 K_{\beta_c}=2(g+k)^2-
 \mathbb E_P[\sigma_y\sigma_{\theta y}\sigma_z\sigma_{\theta z}]+c_yc_z
 \le 2(g+k)^2-g^2+c_yc_z,\qquad K_0=g_0^2.
\]
等式也涵盖 \(y=z\)。宏观镜像腿 \(k,c_y,c_z\le Ch\)。内嵌自由立方的六面反射界给 \(0\le g-g_0\le Ch\)，故减去 \(g_0^2\) 后，原先的 \(g^2\) 只留下至多 \(Chg\)。这证明逐对界。对 \(W^2\) 求和得到二矩界；对 \(\mathcal I(xN_C)\) 用 Cauchy–Schwarz 与 (1) 得最后一式。故一次磁损取权下的**平均**深窗站数达到 \(c\chi_L\)，就足以产生非高斯子列。[六面反射费用 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

## 哪一种原簇取样不能直接支付第二次磁损

(2) 与 (4) 能在同一普通半盒上检验这一点。在 \(W\) 内选两站按普通双真空同簇取权，所得分量律 \(\nu\) 的权为 \(N_C^2\)，归一
\[
 Z_W=\mathbb E_0\sum_C N_C^2=\sum_{y,z\in W}G_J(y,z)^2.
\]
最后一式来自双真空换源。对 \(W\) 内区的 \(y\) 保留 \(|z-y|\le c' L\)，由 \(G_J(y,z)\ge G_\infty(y-z)-Ch\) 及 \((a-b)_+^2\ge a^2/2-b^2\)，得 \(Z_W\ge c L^3 B_{c'L}-C\chi_L^2\)。上界为 \(CL^3B_{C'L}\)。若 \(B\) 固定倍径慢变且 \(J_L^\mathrm{bulk}/B_L\to0\)，其中 \(J_L^\mathrm{bulk}=\chi_L^2/L^3\)，则 \(Z_W\asymp L^3B_L\)。这是全高斯反设下必须处理的支，见[原反泡图定理](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)。

设 \(t_C=\min(\beta_c,1/n_C)\) 于 \(n_C>0\)。由于 \(\rho_s\) 非增，(2) 中积分至 \(t_C\) 给至少 \((1-e^{-n_Ct_C})\rho_{t_C}\ge c_{\beta_c}\rho_{t_C}\)。于是
\[
 \mathbb E_\nu[{\bf1}_{\{n_C>0\}}\rho_{t_C}(C)]
 \le C\,\mathcal I(N_C^2)/Z_W
 \le C\,\frac{\chi_L^2}{L^3B_L}\ \longrightarrow\ 0 .                \tag{5}
\]
式 (5) 给出了实测度变换的损失。双真空按深窗两站同簇取样即使找到大簇，其碰面并按自身 \(1/n_C\) 剂量付得起穿孔配分比的平均权仍可被压到零。按真正第一次磁损取权的 \(Q\) 是否仍有 \(\mathbb E_QN_C\gtrsim\chi_L\)，或 (3) 中的普通半盒带权和是否有常数下界，仍待解决。
