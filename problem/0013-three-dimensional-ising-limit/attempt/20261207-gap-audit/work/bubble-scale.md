# 两点振幅接近下界时，常数四点出现在哪个尺度

取三维最近邻、零场、精确临界的无限自由态。用最大范数盒 \(Q_R\)，写
\[
 q(k)=G(0,ke_1),\quad \chi_R=\sum_{Q_R}G(0,x),\quad
 B_R=\sum_{Q_R}G(0,x)^2,\quad H_R=\chi_R/R^{3/2},\quad
 P_R=H_R B_R^{1/4}.
\]
本页的 \(P_R\) 只表示这个无量纲数。固定一枚光滑非负、在某立方内为正的体窗，记 \(d_R=-\kappa_4(M_R)/\operatorname{Var}(M_R)^2\)，沿各尺度使用同一形状。

## 一个由原两点确定的尺度

给定有限 \(K\ge1\)。若在某个充分大 \(R\) 上 \(P_R\le K\)，置 \(S=\lfloor R/\sqrt{B_R}\rfloor\)。则有只依 \(K\) 与固定几何的正常数 \(\eta_K,c_K\)，使
\[
 B_{\lfloor\eta_K S\rfloor}-B_{\lfloor\eta_K S/8\rfloor}
 \ge c_K B_R,\qquad
 \chi_S\ge c_K S^{3/2}\sqrt{B_R},\qquad d_S\ge c_{K,f}>0.                 \tag{1}
\]
并可在 \(S\) 尺度预定四枚两两分离的光滑正窗，它们的混合负四点除以三项 Wick 配对之和也至少为 \(c_K>0\)。窗宽、相互距离及其与 \(S\) 的比值在整列中固定。若 \(P_R\) 在无界子列有界，(1) 因而给原磁化场的非高斯子列。它同时给出一项四阶观测判据：
\[
 \liminf_{R\to\infty} d_R B_R^{3/2}<\infty
 \quad\Longrightarrow\quad \text{存在原格非高斯标度子列}.               \tag{2}
\]
两式都取同一无限态，不要求二点指数存在。下文以 \(c,C\) 表示与 \(R\) 无关的常数，格点取整只改常数。

## 把壳质量定位到 \(R/\sqrt{B_R}\)

置 \(J_R=\sum_{k=0}^R(1+k)q(k)\)。轴向单调性和 MMS 比较给 \(\chi_{4R}\le CRJ_{4R}\)、\(J_{4R}\le CJ_R\) 和 \(\chi_R\ge c R^3q(R)\)。将它们代入 Duminil-Copin–Panis 的定理 1.3，得 \(q(R)R J_R\ge c\) 与 \(\chi_R J_R\ge c R^2\)。反过来，用 \(\ell^1\) 球壳中 \(G(x)\ge q(|x|_1)\) 的 \(c k^2\) 个站，可估计
\[
 J_l\le C\sqrt{(1+l)B_R},\qquad
 J_R-J_m\le C\chi_R/m,\qquad 1\le l,m\le R.                           \tag{3}
\]
第一式是 Cauchy–Schwarz，第二式用 \(k\le k^2/m\) 于 \(k>m\)。[点态下界 (1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1) · [原格峰谷约束 MD5–MD6](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/mass-record-density.md)

\(B_R\to\infty\)，而三维红外上界 \(G(x)\le C/(1+|x|)\) 给 \(B_R\le CR\)。于是 \(S\to\infty\)、\(S/R\to0\)，以下任意固定倍数的 \(S\) 都在 \(R\) 以内。记 \(D=\sqrt{S B_R}\asymp \sqrt R B_R^{1/4}\)。由 \(P_R\le K\) 得 \(J_R\ge c D/K\)。对 \(l=\lfloor\varepsilon S\rfloor\)、\(m=\lfloor M S\rfloor\)，(3) 给 \(J_l\le C\sqrt{\varepsilon}D\)、\(J_R-J_m\le CKD/M\)。只按 \(K\) 选小的 \(\varepsilon>0\) 和大的 \(M\)，使两端合计小于 \(cD/(2K)\)。中间留下 \(J_m-J_l\ge cD/(2K)\)。轴向单调性给 \(J_m-J_l\le C m^2 q(l)\)，所以
\[
 q(l)\ge c_K\,\sqrt{B_R}\,S^{-3/2}=:c_K g_S.                          \tag{4}
\]
在 \(Q_{l/4}\setminus Q_{l/32}\) 中有 \(c l^3\) 个站点且 \(|x|_1\le l\)，故该固定壳的平方泡图至少为 \(c_K S^3 g_S^2=c_K B_R\)，同一壳的磁化率质量至少 \(c_K S^{3/2}\sqrt{B_R}\)。减小或固定调整 \(\eta_K\) 处理整数端点，得到 (1) 前两式。

## 把这个尺度的质量送回分离磁窗

对固定正窗已有 \(d_S\ge c_f\chi_S^2/(S^3 B_S)\)。代入 (1) 且 \(B_S\le B_R\) 即得标量结论。在大尺度 \(R\) 上同一界也给 \(P_R^2\le C_f d_R B_R^{3/2}\)，从而推出 (2)。[反泡图下界 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

为保留四个不同的磁端，将四枚互相分离的小窗放入 \(Q_{l/64}\)，另取辅助立方，中心在 \(l e_1/4\)，半宽 \(l/64\)。所有端至辅助立方的距离都介于 \(c l\) 和 \(\ell^1\) 距离 \(l\) 之间。由 (4) 及 MMS，它们的磁腿均至少为 \(c_Kg_S\)；由 \(u^3q(u)^2\le C B_R\)（\(u\le R\)），磁腿及窗间固定分离的二点均至多 \(C_Kg_S\)。后者的下界也由 (4) 给出。在固定四端首碰式取辅助立方指标权。一访分子 \(T\ge c_K S^3g_S^4\)；对任一配对，二访量 \(D_\pi\le C_K S^3B_Rg_S^4\)，因为平方核在辅助立方中的行和至多 \(B_R\)。故
\[
 -U_4\ge c_K S^3g_S^4/B_R=c_K g_S^2,\qquad
 W_{\rm Wick}\asymp_K g_S^2 .
\]
逐点成立的界可以在预定窗上积分。另由 \(\chi_S\le C S^{3/2}\sqrt{B_R}\)，这些宏观窗在原宽窗方差平方的单位下也留下固定正量。\(S\) 无界时用方差归一场紧性和四矩传递取极限。四窗混合累积量非零，由极化至少一枚固定测试的标度极限非高斯。[逐四端首碰式 (2)](../../20261205-four-source-bubble/four-point.md) · [原场的紧性及矩传递](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

## 每个截止半径上的四点传递

无需先给 \(P_R\) 设上界。对每个充分大 \(R\)，以纯二点数据取
\[
 t=\max\{1,\lfloor(\chi_R^2/B_R)^{1/3}/4\rfloor\}.
\]
则固定宽窗在这个尺度上满足
\[
                          d_t\ge c_f P_R^{-8}.                          \tag{5}
\]
由 \(B_R\le\chi_R\) 以及 \(\chi_R^2\le |Q_R|B_R\)，有 \(t\to\infty\)、\(t\le R\)。为证 (5)，对 \(1\le t\le R\)，在 \(J_t\) 中切于 \(u\)，用 (3) 的 \(\sqrt{uB_R}+\chi_t/u\) 上盖，取 \(u\asymp(\chi_t^2/B_R)^{1/3}\)，得 \(J_t^3\le C\chi_t B_R\)。若 \(u<1\) 用 \(J_t\le C\chi_t\)，若 \(u>t\) 只用第一段。对 \(J_R-J_t\) 切于 \(v\)，用 \(q(t)v^2+\chi_R/v\) 上盖，取 \(v\asymp(\chi_R/q(t))^{1/3}\)。若 \(v\) 落在区间之外，只需保留相应的一段。又 \(q(t)\le C\chi_t/t^3\)，故
\[
 J_R^3\le C\chi_t(B_R+\chi_R^2/t^3).
\]
对上述 \(t\)，括号至多为 \(CB_R\)，从而 \(\chi_t\ge cR^6/(\chi_R^3 B_R)\)。再用 \(d_t\ge c_f\chi_t^2/(t^3B_t)\)、\(B_t\le B_R\)，即得 (5)。这里 \(t\) 和 (1) 中的 \(S\) 均可直接读出；(1) 额外指定了四枚分离测试。

## 在原先的 \(R\) 上会看到什么

同一条件下 \(H_R\le K B_R^{-1/4}\to0\)。既有四点树图及高阶 Wick 比较于是给出沿原先 \(R\) 序列每个场极限均高斯。在较小的 \(S\) 序列，每个极限则由 (1) 含非零四阶累积量。两者使用各自尺度的原方差单位。这说明为什么 (2) 可以由一次很小的外层四点启动。[树图与方差归一的高斯判据 (5)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/marginal-current-tree.md)

外层高斯场的协方差在相对位移零处还有一个正的接触项。由 (1) 和 \(P_R\le K\)，\(\chi_S/\chi_R\ge c_K\)。在 \(R\) 的宏观坐标中 \(Q_S/R\) 缩成一个点。具体令 \(\mu_R=b_R^2R^3\sum_zG(z)\delta_{z/R}\)，其中 \(b_R^{-2}\asymp R^3\chi_R\) 是归一窗方差。该正测度族局部有界，其子列极限给出相对位移的协方差测度，测试函数的格点卷积即为对应的黎曼和。任一固定 \(\delta>0\)，充分大 \(R\) 上 \(\mu_R(Q_\delta)\ge c_K\)，对闭盒取上极限，再令 \(\delta\downarrow0\)，得到 \(\mu(\{0\})\ge c_K\)。另一方面，(3) 中分割于 \(u=(\chi_R^2/B_R)^{1/3}\) 给 \(J_R^3\le C\chi_R B_R\)。由 \(q(R)\ge c/(R J_R)\)，
\[
 \frac{R^3q(R)}{\chi_R}\ \ge\ c P_R^{-4/3}.
\]
故在固定分离的小窗之间也有正协方差，只需令它们的两两 \(\ell^1\) 距离小于 \(R\) 的一个固定比例。这两项结论均以饱和子列存在为前提。

两者之间还可选到白噪声尺度。固定 \(0<a<b<1/6\)。在 \([R B_R^{-b},R B_R^{-a}]\) 内，\(H_t\le H_R(R/t)^{3/2}\le K B_R^{-1/4+3b/2}\to0\)。整个区间内磁化率的总倍率至多 \(\chi_R/\chi_S\le C_K\)，其对数长度却趋于无穷。分割为长度和个数都趋于无穷的等长对数子段，选 \(\log\chi\) 增量最小者的中心 \(T\)。于是对每个固定 \(m>1\)，\(\chi_{\lfloor mT\rfloor}/\chi_{\lfloor T/m\rfloor}\to1\)。每个固定宏观环的协方差质量均趋于零，方差归一确保极限在原点留有非零质量，而 \(H_T\to0\) 确保场为高斯。由平移不变性及固定测试的单位方差，其唯一可能的极限是对应强度的高斯白噪声。这里 \(S\ll T\ll R\)，三种尺度都是从同一假设推出的。

## 该条件留下的分支

旧的 MD5–MD6 在低谷以前给一枚磁化率峰。本页用两次截断把正四点放在可直接计算的 \(S\)，并把它归还给四个不同的物理磁窗。等价的必要结论是，原场若每条标度子列的极限均为高斯，就必须在全部大尺度同时有 \(P_R\to\infty\) 与 \(d_RB_R^{3/2}\to\infty\)。

现有输入仍允许这样的量级。以 \(q(r)\asymp r^{-3/2}(\log r)^a,\ a>0\) 作两点界的检验，则 \(\chi_R\asymp R^{3/2}(\log R)^a\)、\(B_R\asymp(\log R)^{2a+1}\)，从而 \(P_R\asymp(\log R)^{(6a+1)/4}\to\infty\)。这一步只检查此判据；该函数没有被构造成原模型的两点。仓内更强的无条件泡图下界 \(B_R/[\log R(\log\log R)^\sigma]\to\infty\) 对某个 \(\sigma>0\) 已有证明，该下界也容许上述增长。仍缺对实际 \(P_R\) 低谷或另一非高斯判据的验证。[旧仓更强的泡图下界](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/iterated-bubble-growth.md)
