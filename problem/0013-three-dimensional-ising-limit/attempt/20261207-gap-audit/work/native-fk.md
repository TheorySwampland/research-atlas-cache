# 原 FK 权下的两窗符号与有界四阶检验

以下只用有限零场铁磁 Ising 自由盒的原测度。对非负原窗 \(F,G\)，以 \(\operatorname{Var}(Y)=1,\ Y=F+G\) 定单位，记 \(d=-\kappa_4(Y)\)。\(F,G\) 也可以各由两个分离正窗组成。用两个窗之和证明非高斯子列，只需这个标量；四个不同标签的混合累积量要单独估计。

## 所有频率的有限图界

对任一非负磁源 \(X\)，写 \(v=E X^2,\ k=-\kappa_4(X)\)。其特征函数满足
\[
 \left|E e^{isX}-e^{-vs^2/2}\right|\le k s^4/24
 \qquad(s\in\mathbb R).                                               \tag{1}
\]
这个系数由 \(s=0\) 的四阶展开达到。有限图的 Lee–Yang 乘积给 \(E e^{isX}=\prod_j(1-u_j)\)，其中 \(u_j=s^2a_j,\ a_j\ge0,\ \sum u_j=vs^2/2,\ \sum u_j^2=ks^4/12\)。若各 \(u_j\le2\)，每个因子的模都至多为一，在绝对收敛乘积中逐项与 \(e^{-u_j}\) 比较，使用 \(0\le e^{-u}-1+u\le u^2/2\) 即得 (1)。有一项 \(u_j>2\) 时右侧已大于二。平凡零磁源也满足 (1)。

对 \(\tau>0\)、独立标准高斯 \(Z\)，由 \(E|X|=(2/\pi)\int_0^\infty(1-E\cos(sX))s^{-2}\,ds\) 得
\[
 \left|E|X+\tau Z|-\sqrt{2(v+\tau^2)/\pi}\right|
 \le \frac{\sqrt{2/\pi}}{24\tau^3}k .                                \tag{2}
\]
不平滑时，对 \(\min(2,ks^4/24)\) 精确积分可得上界 \(C k^{1/4}\)，其中 \(C=16/(3\pi\,48^{1/4})\)。

## 同一枚原 FK 簇能否决定两窗的取向

在一张原 Edwards–Sokal 图上，\(a_C,b_C\) 分别为簇 \(C\) 在两窗的磁权。给定图，各簇的取向是独立公平号。给 \(F,G\) 各加一份独立的 \(N(0,\tau^2)\) 噪声，所得记为 \(F',G'\)。定义
\[
 D_\tau=E(|F'|+|G'|-|F'+G'|),\qquad
 D_\tau^{\mathrm G}=\sqrt{2/\pi}\left[
  \sqrt{E F^2+\tau^2}+\sqrt{E G^2+\tau^2}-\sqrt{1+2\tau^2}\right].
\]
前者是两窗异号时较小绝对磁量的两倍的期望，后者由原窗二点算得。四阶负核逐站非负，故 \(k(F)+k(G)\le d\)。对这三个线性组合使用 (2)，得到
\[
 |D_\tau-D_\tau^{\mathrm G}|
 \le \frac{\sqrt{2/\pi}\,(1+2^{-3/2})}{24\tau^3}\,d .                \tag{3}
\]

在每张原图选任意一枚簇 \(C\)，容许选择依赖全图但不看簇号。设
\[
 s_F^2=\tau^2+\sum_{B\ne C}a_B^2,\quad
 s_G^2=\tau^2+\sum_{B\ne C}b_B^2,\quad
 H(A,s)=\min\!\left(s,\ 2\int_A^\infty e^{-u^2/(2s^2)}\,du\right)
\]
并定义 \(H(A,0)=0\)。以 \(\xi\) 为该簇的取向，逐样本有
\[
 |F'|+|G'|-|F'+G'|\le (|F'|-\xi F')+(|G'|-\xi G').
\]
给定 FK 图，将 \(F'\) 写作 \(a_C\xi+\eta\)，其中余项对称、独立于 \(\xi\)，方差为 \(s_F^2\)，生成函数至多 \(e^{u^2s_F^2/2}\)。右边第一项的条件期望严格等于 \(E[(|\eta|-a_C)_+\mid\omega]\)，由方差与次高斯尾分别上盖于 \(H(a_C,s_F)\)；第二窗同理。故有完全在原权下的有限图下界
\[
 d\ \ge\ \frac{24\tau^3}{\sqrt{2/\pi}(1+2^{-3/2})}
 \left[D_\tau^{\mathrm G}-
  E_{\rm FK}\min_C\{H(a_C,s_F)+H(b_C,s_G)\}\right]_+.                \tag{4}
\]
若 \(\tau=0\)，以相同的未平滑几何上界 \(U_0\) 可得 \(d\ge [(D_0^{\mathrm G}-E_{\rm FK}U_0)_+/(C(1+2^{3/4}))]^4\)，这里用 \(k(F)^{1/4}+k(G)^{1/4}\le2^{3/4}d^{1/4}\)。几何上界在两窗由同一簇决定符号而余量很小时尤其直接，允许该簇的幅度随样本改变。两窗的高斯基准同时读取它们的真实相关。尚未在三维自由盒的无界好尺度列上证明 (4) 的括号为固定正量。

## 一个有统一截断误差的原权读数

另一条标量读数来自 \(Y=\sum_C w_C\xi_C\)。任意 \(s\ne0\)，
\[
 d\ge\frac{24}{s^4}
 \left|e^{-s^2/2}-E_{\rm FK}\prod_C\cos(s w_C)\right|.               \tag{5}
\]
将 \(w_C\) 降序排为 \(w_j\)，\(T=\sum_jw_j^2\)。只对前 \(m\) 枚簇取余弦，把其余簇替换为 \(\exp[-s^2(T-\sum_{j\le m}w_j^2)/2]\)，得一项绝对值至多为一的函数 \(A_m\)。因为 \(|\cos x-e^{-x^2/2}|\le x^4/6\) 且 \(\sum_{j>m}w_j^4\le T^2/(m+1)\)，又 \(E_{\rm FK}T^2\le E Y^4\le3\)，故
\[
 d\ge\frac{24}{s^4}
 \left[\left|e^{-s^2/2}-E_{\rm FK}A_m\right|
       -\frac{s^4}{2(m+1)}\right]_+.                                 \tag{6}
\]
这直接量原 FK 图，不需要从修改端撤回外场。与已有的固定剂量比较 \(1/v_{1/4}-1/2\ge7d/48\) 结合，(4) 或 (6) 的数值下界 \(\underline d>0\) 将给出 \(v_{1/4}\le(1/2+7\underline d/48)^{-1}\)。

仓内已有实场末端磁化与 Lee–Yang 零点的比较，也已经用最大簇和剩余二次质量计算过修改模型的平滑绝对磁化。这里 (4) 读取两窗**同一枚原簇的符号**，(6) 为原模型单频特征函数给双侧截断误差。单窗中一枚大型簇本身不足以支付 (4)，而原图两窗二点的固定份额也没有证明这枚共同簇能压过其它簇造成的翻号。[已有实场判据](https://github.com/TheorySwampland/research-atlas-cache/blob/d4a3a55733cdb87aae0db7528021f70ac4b6fccc/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/terminal-response.md) · [已有簇质量与 Fourier 计算](https://github.com/TheorySwampland/research-atlas-cache/blob/d4a3a55733cdb87aae0db7528021f70ac4b6fccc/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/deep-outlook.md) · [原簇幅度波动与稀疏物理读数](https://github.com/TheorySwampland/research-atlas-cache/blob/d4a3a55733cdb87aae0db7528021f70ac4b6fccc/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/seam-sign-geometry.md)


## 保留未接通报告的高斯对照

令 \(X_1,X_2\) 是方差一、相关系数 \(0<\rho<1\) 的联合高斯变量。给定幅度 \(r=|X_1|,s=|X_2|\)，两个符号的条件律恰是两站间耦合 \(J=\rho rs/(1-\rho^2)\) 的零场 Ising 律。在其 Edwards–Sokal 表示中，给定幅度后的原 FK 连边率为 \(\tanh J\)。所以在 \(1\le r,s\le2\) 且边打开的报告上，两窗全部磁量同时落在同一簇，余簇磁量恰为零。这样的报告有严格正概率。总体连边率还等于 \(E(\operatorname{sgn}X_1\operatorname{sgn}X_2)=2\arcsin(\rho)/\pi\)，最后一式由标准二维正态的旋转对称性得到。

这个对照的站幅度是随机的，两窗的联合四阶累积量恒为零。它准确保留了幅度对开边率的影响，以及未接通时的两枚独立符号。因此仅在一组正概率报告上证出“两窗共用一枚大簇，且余簇很小”不足以保证 (4) 中的原权期望严格低于高斯基准。三维原格还需同时控制其它报告对两窗异号读数的贡献。
