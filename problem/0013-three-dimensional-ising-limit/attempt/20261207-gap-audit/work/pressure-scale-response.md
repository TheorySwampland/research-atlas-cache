# 均匀场压强辨认原磁窗的四阶缺口

在三维最近邻临界 Ising 无限自由态，固定一枚非零非负的光滑紧支窗 \(0\le f\le1\)，置
\[
 X_R=\sum_x f(x/R)\sigma_x,\quad V_R=\langle X_R^2\rangle,\quad
 b_R=V_R^{-1/2},\quad d_R=-\kappa_4(X_R)/V_R^2 .
\]
记 \(P(h)=p(h)-p(0)\) 为均匀无量纲外场的每站热力学压强差，\(m(h)=P'(h)\)，\(K_R=R^3P(b_R)\)。以下的 \(d_R\) 均取自这枚固定形状的原磁窗。

首先，对任意充分大的 \(S\) 及实场 \(h>0\)，有一项直接下界
\[
   z=\frac{h^2\chi_S}{P(h)}\ge C_f
       \quad\Longrightarrow\quad
   d_S\ \ge\ \frac{c_f\log(1+z)}{S^3P(h)}.                         \tag{1}
\]
在剩余分支 \(p_*=3/2\)，它给出一个有正对数密度的正常数缺口判据。以 \(\mathbb P_L\) 表示在 \(I_L=[L^\theta,L]\) 上按 \(dR/R\) 归一的概率，\(0<\theta<1\) 固定。给定 \(K\ge1\) 和 \(0<\eta<3/4\)，若沿无界截止列
\[
                 \mathbb P_L(K_R\le K)\ \ge\ \tfrac14+\eta ,
\]
则有只依 \(f,K,\eta\) 的固定倍率 \(s>1\)，使同一批区间满足
\[
   \liminf\mathbb P_L\!\left(K_R\le K,\ d_{sR}\ge {c_f\over s^3 K}\right)
           \ \ge\ \eta/2,\qquad
                 s\le [C_f(2+K)]^{C/\eta}.                          \tag{2}
\]
平移 \(\log s\) 对整批区间的端部只损失 \(o(1)\) 比例，故其中原宽自身有正常数四阶的下比例也至少为 \(\eta/2\)。几率用实数窗宽，磁窗的站点一律在原格上。

在全部原宽 \(d_R\to0\) 的反设下，任意固定 \(K\) 的压强有界宽度在每批幂宽区间的渐近上比例至多 \(1/4\)。在所有这些宽度中，除去占**整个区间**比例 \(o(1)\) 的例外，原协方差谱趋向纯白，均匀场的真实非线性响应同时满足
\[
 \frac{P(t b_R)}{P(b_R)}\ \longrightarrow\ t^2,\qquad
 \frac{b_Rm(t b_R)}{P(b_R)}\ \longrightarrow\ 2t.                  \tag{3}
\]
两式是有界压强宽度上的对数概率收敛，在任意 \(t\in[a,b]\subset(0,\infty)\) 上一致。因而哪怕只在小于 \(1/4\) 的正上比例上同时测到 \(K_R\le K\) 和磁化比 \(b_Rm(b_R)/P(b_R)\le2-\epsilon\)，也足以推出真实的非高斯场子列。下面另说明如何在产生这种反例的一批区间中保留正的缺口密度。

## 由均匀场上盖同一零场窗的实轴母函数

在外场 \(hf\) 下，\(\partial_h\log\langle e^{h X_S}\rangle=\sum_x f(x/S)\langle\sigma_x\rangle_{hf}\)。因 \(0\le f\le1\)，逐站增场至均匀场后，每一项中的磁化均至多为 \(m(h)\)。这一比较可先在有限自由宿主作出，对每个固定窗再取耗尽。由每站压强差 \(P(h)=\int_0^h m(u)du\)，积分即得
\[
                    \log\langle e^{h X_S}\rangle\le
                           \Big(\sum_x f(x/S)\Big)P(h)\le C_f S^3P(h).
\]
[均匀场与原有限源的比较](https://github.com/TheorySwampland/ising-model-cache/blob/db8ccceac5fee9a4fc4ca0fd29db61acc8aca9ae/research/critical-3d-ising-lorentzian/work/gaussian-critical-thermodynamics.md)

另一方面，归一正窗的 Lee–Yang 母函数对数 \(L_S(t)\) 有 \(L'_S(t)\ge t/(1+t^2d_S/6)\)（有限自由宿主后取极限）。按 \(0\le t\le h\sqrt{V_S}\) 积分得
\[
 \frac3{d_S}\log(1+h^2 V_S d_S/6)\le C_f S^3P(h).
\]
每个充分大的有限支撑窗有 \(d_S>0\)，可保留对角上的负四阶项。用 \(V_S\asymp_f S^3\chi_S\) 并写 \(x=S^3P(h)d_S\)，得到 \(\log(1+c_fzx)\le C_fx\)。当 \(x\le1\)，由 \(e^{C_fx}-1\le C_f' x\) 可知 \(z\) 至多为固定常数。因此 \(z\) 超过足够大的固定门槛时，先有 \(x>1\)，再把它代回对数即可得 (1)。同一实轴母函数在 \(h=b_R,\ S=R\) 处有统一正下界，因为 \(d_R\le2\)。故 \(K_R\ge c_f>0\)。[Lee–Yang 导数界](bulk-critical-isotherm.md) · [连续场压强与原格铺砖](https://github.com/TheorySwampland/ising-model-cache/blob/db8ccceac5fee9a4fc4ca0fd29db61acc8aca9ae/research/critical-3d-ising-uniqueness-scale-path/work/bulk-magnetic-profile.md)

## 磁化率跨过压强门槛的宽度

令 \(F\) 为同格 Stieltjes 参照，\(J_R=F(R^{-2})\asymp\chi_R\)。平方边际给 \(J_R=R^{3/2+o(1)}\)。对任意固定 \(\ell>0\)，写 \(s=e^\ell\)，则
\[
 0\le T_R=\log(J_{sR}/J_R)\le2\ell,\qquad
 \int T_R\,d\mathbb P_L=(3/2+o(1))\ell .
\]
第一式逐项来自 Stieltjes 核，第二式在 \(y=\log R\) 上将平移积分相减，只留下长为 \(\ell\) 的两段端部，再用 \(J_R\) 的指数。因此当 \(1<D<e^{2\ell}\) 时，
\[
     \mathbb P_L(J_{sR}/J_R\le D)
        \ \le\ \frac{(1/2+o(1))\ell}{2\ell-\log D}.                  \tag{4}
\]
取 \(D=C_f'(2+K)\)，令 \(\ell=\log D/\eta\)，可把右侧极限上界压到 \(1/4+\eta/2\) 以下。对 \(K_R\le K,\ J_{sR}/J_R>D\) 的公共部分，\(h=b_R\) 时 (1) 的 \(z\asymp_f (\chi_{sR}/\chi_R)/K_R\) 已越过门槛。又 \(S^3P(h)=s^3K_R\)，即得 (2)。该计数只使用二点的平均增长，不要求两个尺度端点以特定方式交替。[参照的尺度增长](recurrent-plane-spectrum.md)

## 有限压强宽度上同时出现的白噪声与二次等温线

使用使尺度作用精确的归一化 \(\widehat b_R=(R^3J_R)^{-1/2}\)，\(\widehat K_R=R^3P(\widehat b_R)\)。它们与 \(b_R,K_R\) 分别可比。确实，压强的凸性及 GHS 的磁化凹性给出
\[
        \min(t,t^2)\le P(th)/P(h)\le\max(t,t^2)\qquad(h,t>0).
\]
对二次比较，\(m(th)\le t m(h)\) 当 \(t\ge1\)，由临界零磁化及凹性得到，积分即给 \(P(th)\le t^2P(h)\)。特别是 \(P(th)/t^2\) 随 \(t\) 不增。归一压强函数 \(B_R(t)=P(t\widehat b_R)/P(\widehat b_R)\) 是凸函数，\(B_R(1)=1\)，由上述界及凸性在正半轴各紧子区间一致有界、等度连续。因此其局部一致闭包紧致，闭包中各函数在 \(t>0\) 严格为正。

在每个 \(I_L\) 上记录归一谱 \(A_R(v)=F(v/R^2)/J_R\)、紧化的 \(\widehat K_R\in[0,\infty]\) 和 \(B_R\)。固定 \(u\) 的尺度平移精确给出
\[
 (A,K',B)\longmapsto
 \left(\frac{A(e^{-2u}\,\cdot)}{A(e^{-2u})},\
    e^{3u}K'B(q),\ \frac{B(q\,\cdot)}{B(q)}\right),
       \qquad q=e^{-3u/2}A(e^{-2u})^{-1/2}.
\]
这是连续群作用。故任一联合对数占比极限都平移不变，对步长一几乎处处常返。所有点均有 \(K'\ge c_f>0\)。

先取 \(d_R\to0\)。若 \(\widehat K_R\) 有界，考虑趋向任一这样的联合聚点的宽度列。在每个固定 \(s\ge1\) 的 \(S=sR,\ h=\widehat b_R\) 处，前述 \(x=s^3\widehat K_Rd_{sR}\to0\)。故 \(z\le C_f\)，以同一常数对所有固定 \(s\) 给出 \(J_{sR}/J_R\le C_f'\widehat K_R\)（在该列的充分大宽度上，起始宽度可依 \(s\)）。于是 \(A(0+)<\infty\)。其前向膨胀 \(A(e^{-2u}v)/A(e^{-2u})\) 随 \(u\to\infty\) 局部一致趋向 \(1\)。只要联合点常返，便有 \(A\equiv1\)。

在这种谱形上，置 \(U(t)=K'B(t)\)，有限正的 \(K'\) 保证 \(U\) 有意义。前向整步 \(n\) 后其 \(U_n(t)/t^2\) 等于 \(U(e^{-3n/2}t)/(e^{-3n/2}t)^2\)。右侧随 \(n\) 不减，对每个 \(t>0\) 均趋于同一扩展实数。常返沿一列 \(n\to\infty\) 给出有限极限 \(U(t)/t^2\)，故 \(U(t)=K't^2\)。在支配于总占比极限的 \(\widehat K_R\) 有界宽度限制测度上，这证明谱形与压强形状几乎处处同时等于 \(1,t^2\)。对未改归一的 \(b_R/\widehat b_R\) 只须再取其固定正紧区间内的聚点。凸函数局部一致收敛至 \(t^2\) 时，各正紧区间上的导数一致收敛至 \(2t\)，由两侧固定小步长的割线夹逼即可。由此也得原 \(b_R,K_R\) 版的 (3)。

同一论证只需在所取 \(I_L\) 上 \(d_R\to0\) 于对数概率。具体地，对所有正整数 \(n\) 分别平移 \(\log R\) 达 \(n\)，端部损失 \(o(1)\)，所以 \(d_{e^nR}\to0\) 仍于概率成立。将这些可数坐标一并记录取极限，几乎每个联合点的各坐标全为零，并可沿真实原宽取得这些坐标的联合收敛。对 \(s=e^n\) 应用前述小 \(x\) 推导，就足以得 \(A(0+)<\infty\)；常返只需投影至前三个坐标。故若有一批区间上 \(K_R\le K\) 且式 (3) 某项偏离固定量的比例有正下界，则在其中一条截止子列，存在固定 \(\delta>0\) 使 \(\mathbb P_L(d_R\ge\delta)\) 有正下界。协方差谱离白噪声固定距离也有同样结论。[原场的协方差传递及白噪声识别](recurrent-plane-spectrum.md)

## 等温线偏离二次压强的尺度比例

在 \(p_*=3/2\) 下，早先的同格结果已给出 \(m(h)=h^{1/3+o(1)}\) 以及零场亚临界磁化率 \(\chi(\beta_c-t)=t^{-1+o(1)}\)。此处沿用该结论。其输入是临界空间二点包络 \(G_c(x)\le C_p(1+|x|)^{-p}\) 对每个 \(p<3/2\) 成立。由亚临界泡图的内外分割和零场微分不等式，得 \(B(\beta_c-t)\le C_p t^{-(3-2p)/p}\)；取 \(9/7<p<3/2\) 后可用 Aizenman–Fernández 的情形 3。原文式 (1.8)、(1.10) 在期刊第 395–396 页列出所需泡图假设及均匀场上界，式 (A.4) 在第 441–442 页给出 Ising 的零场微分不等式。由 \(P(h)=\int_0^h m(v)dv\) 及单调性即得 \(P(h)=h^{4/3+o(1)}\)，此处只取对数指数。[先前的零场及等温线推导 (1)、(3)–(5)](https://github.com/TheorySwampland/ising-model-cache/blob/db8ccceac5fee9a4fc4ca0fd29db61acc8aca9ae/research/critical-3d-ising-lorentzian/work/critical-field-alternative.md) · [Aizenman–Fernández 原文](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

这个指数允许把真实均匀场的非线性响应与二点谱的对数斜率按每个压强阈值配对。记
\[
 e_R=-R^{-2}F'(R^{-2})/J_R,\quad 0\le e_R\le1,\qquad
 h_R=c\,\widehat b_R,\quad K_R^{(c)}=R^3P(h_R),\quad
 \lambda_R=\frac{h_Rm(h_R)}{P(h_R)},\qquad 1\le\lambda_R\le2 .
\]
任意固定 \(c>0\) 以及任意移动压强阈值 \(k=k_L>0\) 都有
\[
 \int_{\{K_R^{(c)}>k\}}\!\!(3/2+e_R)(2-\lambda_R)\,d\mathbb P_L
      =2\int_{\{K_R^{(c)}>k\}}\!\!e_R\,d\mathbb P_L+o(1).            \tag{5}
\]
误差对 \(k\) 一致。同式适用于全部宽度及互补下阈值。事实上 \(Y(y)=\log K_R^{(c)}=o(y)\)，其中 \(y=\log R\)，因为 \(J_R=R^{3/2+o(1)}\) 且 \(P(h)=h^{4/3+o(1)}\)。微分给 \(Y'=3-(3/2+e_R)\lambda_R\)。将它乘 \({\bf1}_{Y>\log k}\) 积分后，只留下两端 \((Y-\log k)_+\) 的差，除以区间长度为 \(o(1)\)，一致于 \(k\)。用 \(2(3/2+e_R)-3=2e_R\) 得 (5)。这也说明 \(K_R=R^{o(1)}\) 对每个充分大的宽度成立，允许其在正比例的宽度上发散。

取 (5) 的全宽版本，右侧趋于 \(3/2\)，且 \(\int (3/2+e_R)d\mathbb P_L\to9/4\)。令 \(E=\{\lambda_R\le2-\epsilon\}\)，在 \(E^c\) 上用缺额 \(2-\lambda_R\le\epsilon\)，在 \(E\) 上至多为一，故
\[
 \liminf_{L\to\infty}\mathbb P_L(E)
       \ \ge\ \frac{3/2-9\epsilon/4}{(5/2)(1-\epsilon)}
       \qquad (0<\epsilon<2/3).                                      \tag{6}
\]
这个非线性响应计数无需高斯假设。它能送回原窗的 \(b_R\)。一次性选 \(c>0\) 使得 \(h_R=c\widehat b_R\le b_R\le C_f h_R\)。由正场 GHS，\(m(h)-h m'(h)\ge0\)，所以 \(2P(h)-hm(h)\) 随 \(h\) 非减；又 \(P(b_R)\le C_f^2P(h_R)\)。于是当 \(\lambda_R\le2-\epsilon\) 时，原均匀场读数 \(b_Rm(b_R)/P(b_R)\le2-c_f'\epsilon\)。

特别地，若所有原四阶趋零，则给定任意 \(\alpha<3/5\)，可选一项固定 \(\epsilon_\alpha>0\)，使每个固定 \(K\) 都满足
\[
 \liminf_{L\to\infty}\mathbb P_L
 \left(K_R>K,\ \frac{b_Rm(b_R)}{P(b_R)}\le2-\epsilon_\alpha\right)
             \ \ge\ \alpha .                                        \tag{7}
\]
这是 (6) 与 (3) 的交集估计。取适当充分慢的确定阈值 \(K=K_L\to\infty\) 也成立，只需对前 \(j\) 个整数阈值依次选足够大的起始截止。若 \(P(h)\) 在零处正则变化，则指数已锁定为 \(4/3\)，由凸性与割线夹逼有 \(h m(h)/P(h)\to4/3\)。在此附加条件下，(3) 使每个固定 \(K\) 的有界压强宽度均仅占 \(o(1)\)；这个推论无需假定空间二点正则变化。此前在**空间二点**正则变化或满足两侧常数倍纯幂界时，已有所有原宽 \(K_R\to\infty\) 的定量估计。[同格先前的四阶与等温线界 (5)–(7)](https://github.com/TheorySwampland/ising-model-cache/blob/db8ccceac5fee9a4fc4ca0fd29db61acc8aca9ae/research/critical-3d-ising-lorentzian/work/gaussian-critical-thermodynamics.md)

此前已有有限连续压强与无质量原子的非高斯判据。这里的 (1)–(2) 在原窗读出缺口，并且 (3) 涉及真实均匀场的导数。现有零场及等温线估计仍未给出越过 (2) 密度门槛的压强上界，亦未证实有界压强与偏离二次响应在正比例宽度相遇。[有限压强与无质量原子的判据](https://github.com/TheorySwampland/ising-model-cache/blob/db8ccceac5fee9a4fc4ca0fd29db61acc8aca9ae/research/critical-3d-ising-uniqueness-scale-path/work/magnetic-crossover.md)
