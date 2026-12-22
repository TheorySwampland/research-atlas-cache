# 真实删域方差在介观磁窗上的幂

用全强度临界自由双盒 \(H\)、左子盒 \(D\)、[折叠真空删集](soft-face-domain.md) \(W\)。在距缝约 \(R\) 的深处放一枚半径 \(r\) 的固定形状光滑正磁窗 \(M\)，权重和一。令 \(P\) 是正平台内一枚边长为 \(r\) 的固定小倍数的立方。写 \(U=D-W,\ v=G_U(M,M),\ V_D=G_D(M,M)\)。在[真实截断试验](magnetic-cut.md)记两端最终失连或被删为 \(J=1\)，\(I=\mathbf1_{\{W\cap P\ne\varnothing\}}\)，\(p=EI\)。设
\[
 u_r=\sum_{Q_r}G_\infty,\quad h_r=u_r/r^3,\quad
 H_r=u_r/r^{3/2},\quad b_r=1+B_{\lceil C_0 r\rceil}.
\]
几何常数 \(C_0\) 固定充分大。在[可用外尺度](even-source-variance.md#已有的方差余量)取距缝为 \(R\) 的小固定倍数，外自由边选得足够远，使 \(G_H(x,\theta x)\asymp q(R)\) 于整个磁窗。在剩余分支 \(q(n)=n^{-3/2+o(1)}\)，对每个固定 \(0<\gamma<1,\ r\asymp R^\gamma\)，有
\[
 \Pr(J=1,I=1)
   = R^{-3(1-\gamma)/2+o(1)},\qquad
 \frac{\operatorname{Var}_W v}{V_D^2}
   = R^{-3(1-\gamma)/2+o(1)} .                                       \tag{1}
\]
第一式即使要求两个磁端均未删除仍成立。命中与失连共用同一份 \(W\)。后一式包含同一个幂的上下界，因而定价了真实磁通波动。单纯知道一枚孔或一枚独立磁根经过小盒，都不足以推出 (1)。

## 未打孔子盒中的热桥供应

在比 \(r\) 大一个充分大固定倍数的缓冲区内，取数 \(q_0>0\)，使 \(G_H(x,\theta x)\ge c q_0\) 于 \(P\)，所有工作区两点至彼此镜像的相关至多 \(Cq_0\)。同时要求局部冷却时从半宽 \(C_0r\) 范围内任一末站到相应镜像源的无限格二点也受 \(Cq_0\) 上盖。可用外尺度取 \(q_0=q(R)\) 满足这些条件。六面自由盒比较及滑动红外在窗内给 \(V_D\asymp h_r\)，\(\sup_xG_D(x,M)\le C h_r\)。以下设 \(r\to\infty,\ q_0\le C h_r\)，且母盒对磁窗有上述余量。

完整 \(D\) 中独立抽 \(M,M\) 源加真空的原根 \(\mathcal C\)，不读取孔。令 \(T_e=\operatorname{Cov}_D(M^2,\sigma_u\sigma_v)\) 对 \(e=uv\)。在这张有限自由子盒上有
\[
       \frac1{V_D}\sum_{e\in E(P)}T_e \ \ge\ c\,u_r/b_r.             \tag{2}
\]
具体使用有限图的局部泡图不等式。将原窗按 \(V_D^{1/2}\) 归一，在 \(P\) 内放一枚立方 \(B\) 和距其边有充分余量的更小立方，后者给一个由归一原窗支配的平顶子源 \(f\)。有 \(\sum f_x^2\asymp1/u_r\)，在 \(B\) 中 \(G_B(f,f)\ge c>0\)。这由固定比例尺度的磁化率比较及六面反射给出。有限图热窗式 (2) 以 \(D\) 作完整图，给 \((1+C b_r)\sum_{e\in E(B)}\operatorname{Cov}_D(M^2/V_D,\sigma_e)\ge c u_r-C b_r\)。两条近邻移位的磁腿乘积行和由平方泡图上盖。因 \(B_{C_0r}=o(u_r)\)，对大 \(r\) 得本式。这里整个热插入取在抽 \(\mathcal C\) 的同一有限 \(D\)，没有对温导使用增域假设。[原有限图局部热不等式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/09a225963b2057e299b8cb39ec18e7b4979a78a0/research/critical-3d-ising-spde/work/thermal-window-slope.md)

将 \(P\) 中每条无向键确定地指派给一个端点 \(x(e)\)。取 \(F=\{e\in E(P):x(e)\in W\}\)。令 \(L\) 计 \(F\) 中原两端的全局必经键，\(N\) 计 \(F\) 中 \(\mathcal C\) 的正支撑键。由热桥公式、(2) 和孔与完整根的独立性，
\[
                   E L \ge c q_0 u_r/b_r .
\]
又 \(N\le6\sum_{x\in P}\mathbf1_{x\in W\cap\mathcal C}\)。磁根的两访上盖为 \(C h_r G_\infty(x,y)\)，孔的两访上盖为 \(C[q_0^2+q_0G_\infty(x,y)]\)，相同站也适用。逐对相乘得到
\[
             E N^2\le C q_0 u_r[\,b_r+q_0u_r\,]
                          \le C' q_0u_r b_r .
\]
最后用 \(q_0u_r\lesssim h_ru_r\le C b_r\)。[两种独立实图的两访式](bulk-capture.md#一份独立原磁根能否碰到这枚孔)

给定 \(W\)，[首次必经接触不等式 (2)](first-pivotal-contact.md#任意删键集的首次接触) 下估去掉 \(W\cap P\) 造成的真实二点损失，该损失在 \(I=0\) 时为零，且由去掉全部 \(W\) 的损失上盖。故 Cauchy–Schwarz 给
\[
 E[J I]\ \ge\ E\frac{L}{N}
      \ \ge\ \frac{(E L)^2}{E[L N]}
      \ \ge\ c\, q_0u_r/b_r^3.                                      \tag{3}
\]
同时 \(EJ=1-(V-C)/V_D\le C q_0/h_r\)。完整根的任一磁端落在 \(W\) 的平均概率至多 \(Cq_0\)，因为端点律独立于 \(W\)，且整个支撑上的镜像腿受 \(Cq_0\) 控制。于是 (3) 扣去 \(Cq_0\) 后直接计**存活的两端仍失连**。在剩余分支 \(u_r/b_r^3\to\infty\)，这项扣除相对趋零。

## 命中分组产生的方差

深盒捕获上界给 \(p\le C q_0 r^{3/2}b_r^{3/2}\)。其单腿冷却从 \(x\in P\) 起步，在 \(O(r)\) 内离开冷区，末次上盖使用上述缓冲区中的镜像二点即可。[捕获上界及局部冷却](bulk-capture.md#一次访问的局部厚度) 令 \(x_0=q_0 r^{3/2}\)。若
\[
                          x_0\le\varepsilon H_r^2/b_r^{9/2}           \tag{4}
\]
且固定的 \(\varepsilon>0\) 足够小，则 \(pEJ\le C x_0^2 b_r^{3/2}/H_r\) 可由 (3) 的一半吸收。由 \(E[J\mid W]=1-v/V_D\) 与二值条件方差，此时有
\[
 \begin{aligned}
 E[J\mid I=1]-E[J\mid I=0]&\ge c\,H_r/b_r^{9/2},\\
 \frac{\operatorname{Var}_W v}{V_D^2}
 &\ge \frac{\operatorname{Cov}(J,I)^2}{p(1-p)}
 \ \ge\ c\,x_0 H_r^2/b_r^{15/2}.                                    \tag{5}
 \end{aligned}
\]
在剩余分支，第一行的组差也能仅保留存活端对，至多从协方差分子扣去 \(Cq_0\)。若 \(r\asymp R^\gamma\)，(4) 自动满足，\(H_r^{\pm1},b_r=R^{o(1)}\)。上界由 \(0\le1-v/V_D\le1\)、\(\operatorname{Var}(v/V_D)\le EJ\) 以及 \(EJ\le Cq_0/h_r\) 得到。这证明 (1)。在固定比例 \(r=\rho R\) 的好尺度，(3) 仍给 \(E[JI]\ge c_\rho R^3q(R)^2/b_R^3\)，进而至少 \(c_\rho/(b_R^2\log R)\)。这个固定比例结论给联合失连率，(4) 所用的基准扣除还不能从这个下盖得到固定的组差。

同样的幂也能逐矩读取。在固定 \(0<\gamma<1\) 及每个固定 \(k\ge1\) 上，令 \(Y(W)=1-v/V_D\)，则 \(E|Y-EY|^k=R^{-3(1-\gamma)/2+o(1)}\)。上界用 \(|Y-EY|\le1\)、\(E|Y-EY|\le2EY\)。下界在 \(I=1\) 组使用 Jensen，(3) 给 \(E[YI]\ge R^{-3(1-\gamma)/2-o(1)}\)，联合 \(p\le R^{-3(1-\gamma)/2+o(1)}\) 且 \(pEY\) 已被吸收即可。这些矩反映同一批少见的实际穿孔记录。

## 为每个磁窗选择镜面深度

在剩余分支，每个充分大磁窗尺度 \(r\) 都有一个半格镜面距离 \(d=r^{1+o(1)}\) 及相应的有限真实双盒，使
\[
             \frac{\operatorname{Var}_W v}{V_D^2}
                  \ge c\,H_r^4/b_r^{12}\ge c'/b_r^{14}.              \tag{6}
\]
这里 \(d/r\) 可以发散。选择方法保持磁窗形状与尺度 \(r\) 本身。令 \(q_*=\varepsilon H_r^2/(r^{3/2}b_r^{9/2})\)，取轴向 \(q(n)=G_\infty(0,ne_1)\) 首次降到 \(q_*\) 的位置。可用 \(q_*\) 常数倍代入 (4)，故只需让离窗中心法向距离 \(n/2+O(1)\) 的镜面在整个 \(O(r)\) 缓冲区有这些二点上下界。

为核对，Duminil-Copin–Panis 的近临界下界与三维平方壳 Cauchy–Schwarz 给 \(q(j)\ge c j^{-3/2}/\sqrt{b_j}\)，以及 \(H_r\ge c/\sqrt{b_r}\)，而 \(H_r^2\le C b_r\)。MMS 给 \(b_j\le C b_r(j/r)^3\) 于 \(j\ge r\)。另有 \(b_r\ge c\log(2+r)\)，由面行和下界及二幂壳卷积获得。因而对于先取定的充分大 \(K\)，在 \(j=\lceil K r\log(2+r)\rceil\) 有 \(q(j)\ge c_K r^{-3/2}b_r^{-7/2}\)。再取足够小的 \(\varepsilon\) 即有 \(n\ge j\)。[点态下界与有限泡图](../../20261130-euclidean-parity-tensor/work/bubble-native-intersection.md#a-cold-box-with-a-measured-sharp-length) · [三维泡图的对数下盖](face-source.md#对一张真实接缝的比较)

轴上两点是正转移算子的矩，故 \(q\) 递减且对数凸。由 \(q(0)=1,\ q(i)\ge c(1+i)^{-2}\) 得 \(\log(q(i)/q(i+1))\le C\log(2+i)/(1+i)\)。前述 \(n\) 因此满足 \(q(n\pm C_1r)\asymp q_*\)，\(C_1\) 可预先盖住局部冷却的全部位移，镜面取整只改一格。平方边际的 \(q(n)=n^{-3/2+o(1)}\) 与 \(q_*=r^{-3/2+o(1)}\) 给 \(n=r^{1+o(1)}\)。固定每个 \(r\) 和这个面后扩大两半的共同自由宿主，中心窗的镜像腿可同时保留无限格值的一半。MMS 给跨窗及缓冲区所需的上界。取 \(x_0\asymp q_*r^{3/2}\) 代 (5) 得 (6)。[正转移及谱表示](https://arxiv.org/html/1912.07973v4#S5.SS3)

即使镜面相对 \(r\) 移远，也能传回只观察 \(M\) 的原体场。用 \(A=-\kappa_4(M)\)、\(B=-\kappa(M,M,M,\theta M)\)、\(C_4=-\kappa(M,M,\theta M,\theta M)\) 记同一双盒的三项，由反射和固定两枚正源后的负四阶核半正定性，\(B^2\le A C_4,\ C_4\le B\)。故 \(-\kappa_4(M+\theta M)\le16A\)，结合软面方差不等式得 \(A\ge(3/8)\operatorname{Var}v\)。在无限格同一固定窗形用负四阶增域即可。已有原格反泡图对标量四阶的下界更大，(1)、(6) 新定价的是实际删域方差本身。取得非高斯子列所需的固定正缺口仍待证明。[四槽比较与原接缝](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-free-tangent/work/physical-seam-magnetic-mode.md) · [原格反泡图](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)
