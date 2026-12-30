# 给每组外端分别选取共同点权重的极限

沿用[固定四源不等式 (2)](four-point.md)。在原格上取 \(f_x=\varphi(x/R)\)，其中 \(\varphi\ge0\) 光滑紧支撑，在一枚有内点的立方上有正下界。写 \(M=\sum f_x\sigma_x\)，\(V=\operatorname{Var} M\)，\(\chi_R=\sum_{Q_R}G\)。给定四个有序端 \(a=(a_i)_{1\le i\le4}\)，令
\[
 {\cal L}(a)=\sup_{w,\ \pi\ne\pi'}
       \frac{T(w)^2}{(\sqrt{D_\pi(w)}+\sqrt{D_{\pi'}(w)})^2},
 \qquad
 S_R=\frac1{V^2}\sum_a\left(\prod_i f_{a_i}\right){\cal L}(a).
\]
权 \(w\) 非负、非零、有限支撑，可在看见全部四端后选择，支撑可遍及整个格点空间。对于各和有限的无限支撑权，截断和收敛给同样界。取 supremum 时点权、配对都可随四端改变。

**定理。** 在原临界态，对所有充分大的 \(R\)，
\[
             c_\varphi\,\frac{\chi_R^2}{R^3 B_R}
       \ \le\ S_R\ \le\
             C_\varphi\,\frac{\chi_R^2}{R^3 B_R}.                    \tag{1}
\]
右侧是这项四点**下界**经过逐端优化后所能取得的上限。真实的 \(-\kappa_4(M)/V^2\) 可以更大。式 (1) 包含碰撞、任意速率的端点融合及远离原磁窗的共同点。无需两点正则变化。原有平台上共同点分布的局部代价是下面证明的输入之一。[平台估计 (7)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marginal-contact-scale.md#L81-L103)

## 一个径向求和估计

令 \(q_j=q(2^j)\)，\(U_j=\sum_{i=0}^j2^{3i}q_i\)，\(A_j=\sum_{i=0}^j2^{3i}q_i^2\)。MMS 和轴向单调性给 \(U_j\asymp\chi_{2^j}\)，\(A_j\asymp B_{2^j}\)。下界可在每个尺度用内接菱形的壳，相差有限个二幂步；上界直接沿最大范数壳求和。原点和格距一的贡献是固定正数。两种累积量在任何固定倍数的半径上可比。

Aizenman–Duminil-Copin 的滑动尺度红外界在固定 \(\beta_c\) 给 \(U_j/U_k\le C 2^{2(j-k)}\)，常数独立于 \(j\ge k\)。于是
\[
 q_j\le U_j\,2^{-3j}
 \le C\,U_k2^{-3k}\sqrt{U_k/U_j}
 \le C\,\frac{A_k}{U_k}\sqrt{U_k/U_j}.
\]
最后一步用 \(U_k^2\le C2^{3k}A_k\)。令 \(U_{-1}=0\)，\(\Delta U_j=U_j-U_{j-1}\)。由于 \(\Delta A_j=q_j\Delta U_j\)，求和并用 \(\sum_{j\le n}\Delta U_j/\sqrt{U_j}\le2\sqrt{U_n}\)，得到
\[
 \frac{A_n}{A_k}\le C\sqrt{\frac{U_n}{U_k}},\qquad
 \sum_{j\le n}\frac{\Delta U_j}{A_j}\le C\frac{U_n}{A_n}.            \tag{2}
\]
第二式由第一式给 \(A_j^{-1}\le C\sqrt{U_n/U_j}/A_n\) 后再求和。此步使所有半径上的比较都能处理不规则的磁振幅。[Aizenman–Duminil-Copin，滑动尺度红外界](https://www.ihes.fr/~duminil/publi/20194dising.pdf#page=27)

## 对固定端优化

对于支撑于直径至多 \(C_0 l\) 的盒中的任意非负质量 \(z_x\)，有
\[
       \sum z_x z_y G(x,y)^2\ \ge\
       c\,\frac{B_l}{l^3}\left(\sum z_x\right)^2,\qquad l\ge1.        \tag{3}
\]
证明可在 \(2^j\le l\) 的各尺度将盒分为 \(O((l/2^j)^3)\) 枚小立方，同胞点对质量至少为 \(c(2^j/l)^3(\sum z)^2\)。取嵌套分割，将各级乘 \(q(C2^j)^2-q(C2^{j+1})^2\) 后求和，另加在全盒有效的末级 \(q(C' l)^2\) 项（或将盒放入边长可比于 \(l\) 的单个二进根胞，常数统一）。对每个点对，所计的嵌套核由 MMS 逐点上盖于 \(G(x,y)^2\)。分部求和给出的系数与 \(l^{-3}\sum_{2^j\le l}2^{3j}q(C2^j)^2\) 同阶，由固定步平移及 MMS 可比于 \(B_l/l^3\)。[原格立方的平方泡容量估计](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/critical-flux-feedback.md#L12-L22)

记 \(m(x)=1+\min_i|x-a_i|_\infty\)。按最近端 \(i\) 及 \(l\le m(x)<2l\) 分片，\(l=1,2,4,\ldots\)，平局固定处理。记这一片为 \(P\)，令 \(t_P=\sup_P t_x\)，空片略去。对任一配对，算术几何均值给
\[
 D_\pi(w)\ge 4\sum_{x,y}z_xz_yG(x,y)^2,\qquad z_x=w_x\sqrt{t_x}.
\]
对每片用 (3)，再对 \(T\le\sum_P\sqrt{t_P}\sum_{x\in P} z_x\) 用一次 Cauchy–Schwarz，得 \(T^2/D_\pi\le C\sum_P l^3 t_P/B_l\)。以下将这个上盖写成可在原四端权下求和的形式。设 \(\widetilde G(v)=q(\lfloor |v|_\infty/32\rfloor)\)，\(q(0)=1\)。有
\[
 {\cal L}(a)\le C\sum_x\frac{\prod_j\widetilde G(x-a_j)}{B_{m(x)}}.  \tag{4}
\]
事实上，若 \(y\in P\)，\(1+|y-a_j|\ge l\)，且 \(|a_i-a_j|\le 2|y-a_j|\)。对于整枚壳 \(l\le1+|x-a_i|<2l\) 中任一 \(x\)，有 \(|x-a_j|\le 2l+|a_i-a_j|\le 4(1+|y-a_j|)\)。取整后 \(\widetilde G(x-a_j)\ge G(y,a_j)\)，包括 \(y=a_j\) 的情形。整壳有 \(\asymp l^3\) 个站且 \(B_{m(x)}\le B_{2l}\le C B_l\)。各 \(i\) 的整壳族只覆盖空间一次，合计最多四次，即得 (4)。

## 按原磁窗的全部外端积分

设 \(F_x=\sum_a f_a\widetilde G(x-a)\)，\(K_x=\sum_a f_a\widetilde G(x-a)/B_{1+|x-a|}\)。由 \(B\) 单调，\(1/B_{m(x)}\le\sum_j1/B_{1+|x-a_j|}\)。对 (4) 中四端独立求和，可得分子上盖 \(C\sum_x F_x^3 K_x\)。

取固定 \(C_0\) 盖住磁窗支撑并留一倍余量。在 \(Q_{C_0R}\) 内按壳求和，\(F_x\le C\chi_R\)，由 (2) 得 \(K_x\le C\chi_R/B_R\)。软核中的除数 32 与 \(C_0\) 只移动有限个二幂步，\(\chi,B\) 的固定倍率比较保持这些不等式。内区贡献至多 \(CR^3\chi_R^4/B_R\)。

在 \(|x|\asymp l\ge C_0R\) 的壳内，所有磁腿长度 \(\asymp l\)，所以 \(K_x\le C F_x/B_R\)。MMS 给 \(q(\lfloor c l\rfloor)\lesssim \chi_l/l^3\)；滑动尺度红外界再给
\[
             F_x\le C R^3\chi_l/l^3\le C\chi_R\,R/l .
\]
每个二幂壳的四次和至多 \(C l^3 (\chi_R R/l)^4/B_R\)。从 \(l\asymp R\) 到无穷是公比 \(1/2\) 的可和上界。用 \(V\asymp R^3\chi_R\) 除回原窗方差平方即为 (1) 的上界。方差比较用 \(f\) 的固定内平台、紧支撑上界与 MMS 固定倍率比较。

为得反向不等式，对每组外端使用同一对配对和同一个 \(w\)，取 \(w\) 为内平台的一枚较小格盒指标。现在记 \(L_x=\sum_a f_aG(x,a)\)，在此盒 \(L_x\asymp\chi_R\)。对四端乘积测度 \(\prod f_{a_i}\)（无需归一）求和，\(\sum_a(\prod f)T=\sum_x w_x L_x^4\gtrsim R^3\chi_R^4\)，同时
\[
 \sum_a(\prod f)D_\pi=
    4\sum_{x,y}w_xw_yG(x,y)^2 L_x^2 L_y^2
       \ \le C R^3 B_R\chi_R^4 .
\]
Cauchy–Schwarz 给 \(\sum (\prod f) T^2/D_*\ge [\sum (\prod f)T]^2/\sum(\prod f)D_*\)，其中 \(D_*=(\sqrt{D_\pi}+\sqrt{D_{\pi'}})^2\)，且 \((\sqrt{D_\pi}+\sqrt{D_{\pi'}})^2\le2D_\pi+2D_{\pi'}\)。由此得到 (1) 的下界。

## 真实的二访矩

这里可以核对失去的量级是否来自估计二访矩时放松了原电流权重。对一个 \(ij\) 源电流加一份独立真空，令 \(K\) 为带标源分量。令 \(D_y\) 为从同图删去双真空的 \(y\) 簇后的随机余图，自旋二点在删去的站补零。有限自由图中的换源、再揭整簇给
\[
 G(a_i,a_j)\Pr(x,y\in K)=g_i(x)g_j(x)
      -E[G_{D_y}(a_i,x)G_{D_y}(a_j,x)] .
\]
只留一个源对同样给 \(g_i(x)-E G_{D_y}(a_i,x)=G(x,y)g_i(y)\)。两访等式来自先在 \(x\) 换为 \(a_i x,a_j x\) 两源，再从总权中扣去两根避 \(y\) 的权；后者可在双真空揭出的同一余图中加入两源。由于每个余图因子位于零和原值之间，乘积差介于两个单因子损失乘另一原因子的最大值与其和之间。故
\[
 \tfrac12 G(x,y)H_{ij}(x,y)
 \ \le\ G(a_i,a_j)\Pr(x,y\in K)\ \le\ G(x,y)H_{ij}(x,y).
\]
两套源加真空独立。固定配对，令 \(P_\pi=G(a_i,a_j)G(a_k,a_l)\)，\(N=\sum w_x1_{\{x\in K_1\cap K_2\}}\)。则 \(P_\pi EN=T\)，\(D_\pi/4\le P_\pi EN^2\le D_\pi\)。可先在有限宿主应用，再在固定 \(w,a\) 下耗尽自由盒。这说明把 (2) 的二访上界换成实际矩，至多改变固定因子。这里的结论专指两条各补一份真空的磁根与非负确定站权。剩余的改进可以来自首碰位置、按已揭电流选权或对命中事件本身的估计。[删簇与真实二访等式](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/current-encounter.md)

例如 \(q(r)\asymp r^{-3/2}(\log r)^a\)，\(a>0\)，则 \(S_R\asymp1/\log R\)。对一般慢变平方泡，取固定 \(0<\rho<1\)，由 Cauchy–Schwarz 分别估计 \(Q_{\rho R}\) 和外壳，
\[
 \frac{\chi_R}{R^{3/2}\sqrt{B_R}}
 \ \le\ C\rho^{3/2}+C\sqrt{1-B_{\lfloor\rho R\rfloor}/B_R}.
\]
先取 \(R\to\infty\) 再令 \(\rho\downarrow0\)，即得 \(S_R\to0\)。这是对这种首、二矩方法在全部未决慢变端点的限制。
