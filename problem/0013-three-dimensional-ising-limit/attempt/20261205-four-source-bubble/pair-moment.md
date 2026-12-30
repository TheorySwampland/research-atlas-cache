# 冻结两枚原磁根后，哪些二矩仍支付整个平方泡

取精确临界的普通宽窗 \(f_R(x)=f(x/R)\)，\(f\ge0\) 光滑、紧支且非零。按 \(f_R(a)f_R(b)G(a,b)/V_R\) 抽端，再抽一份有源电流，保留完整本色根 \(P\)。\(Q\) 是独立同律副本。固定工作窗 \(W=Q_{MR}\)，记 \(u_l=\chi_l,\ J_R=u_R^2/R^3,\ h_R=u_R/R^3,\ B_l=\sum_{Q_l}G^2\)。这里两个上盖分别涉及**看完两根才选择的端口权**和**各从一根取荷后计算的真实平滑二矩**。

## 所有长端口的真实一、二访

条件于 \(P,Q\)，额外抽一份独立的双真空。允许为 \(a\in P\cap W,\ b\in Q\cap W,\ |a-b|_\infty\ge s\) 的任意站对给非负权 \(w_{ab}\)，记 \(X_w=\sum w_{ab}\mathbf1_{a\leftrightarrow b}\)。设 \(\mathcal P_s=\sup_w(E_{00}X_w)^2/E_{00}X_w^2\)，无可用机会时读零。对 \(1\le s\le 2MR\)，有
\[
 E_{P,Q}\mathcal P_s
 \ \le\ C_M J_R\sum_{\substack{l\ {\rm 二幂}\\s/2\le l\le 2MR}}
                  \frac{l^3q(l)^2}{B_l^2}
 \ \le\ C_M\frac{J_R}{B_s}.                                          \tag{1}
\]
若 \(s=\delta R\)，更强的是 \(E\mathcal P_s\le C_{\delta,M}(J_R/B_R)^2\)。所有配对、支撑和权重都可在看完两根后选择，包括一站向许多另一色站连线。这里优化的是二矩给出的成功率下界；一次实际成功的概率仍可能高得多。

令 \(\nu_{ab}=w_{ab}G(a,b)^2/E X_w\)，故 \(\sum\nu=1\)。由[真实四站同簇下界](vacuum-cycle.md)，对 \(z=(a,b), z'=(c,d)\)，
\[
 \frac{E X_w^2}{(E X_w)^2}\ \ge\
 \sum_{z,z'} \nu_z\nu_{z'}
        \frac{G(a,c)G(b,d)}{G(a,b)G(c,d)}.                            \tag{2}
\]
将机会按 \(l\le |a-b|<2l\)、\(a,b\) 各自所在的边长 \(l\) 网格胞 \(D,D'\) 分组。每个 \(D\) 只配有界多个 \(D'\)。同组内 \(G(a,b)\le q(l)\)，且 (2) 全部项非负。

对有限集 \(A\) 用容量 \(\mathrm{Cap}_G(A)=\sup_{\mu\ge0}\mu(1)^2/(\mu^\mathsf T G\mu)\)，荷支撑于 \(A\)。正核 \(G\otimes G\) 下乘积集 \(A\times B\) 的正荷容量恰为 \(\mathrm{Cap}_G(A)\mathrm{Cap}_G(B)\)，即使允许联合荷有任意相关。确实，两岸各自的最小能量概率荷，其势在整个支撑集的容许站上不低于该最小能量，在带荷处取等号。这来自沿“加一枚点质量”的方向求导。两份荷的乘积满足同一最优条件，且 \(G\otimes G\) 半正定。对同一格胞组的所有机会应用这项能量下界，再对组总荷用一次 Cauchy–Schwarz，得逐样本的
\[
 \mathcal P_s\le \sum_{l,D,D'} q(l)^2\,
        \mathrm{Cap}_G(P\cap W\cap D)\,\mathrm{Cap}_G(Q\cap W\cap D').
\]

冻结单根后的真空覆盖估计给 \(E\,\mathrm{Cap}_G(P\cap D)\lesssim h_R l^3/B_l\)。具体地，在 \(D\) 的固定倍扩区中，一枚真空根触靶的概率求和至少为 \(c B_l\mathrm{Cap}_G(P\cap D)\)；对普通 \(P\) 平均后，该和至多为扩区内增广磁根一访的两倍之和，每站至多 \(C h_R\)。各半径用 \(O_M((R/l)^3+1)\) 个胞，且 \(P,Q\) 独立，得到 (1) 首式。[本色根容量的真空覆盖估计 (1)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/reflected-root-contact.md)

写 \(A_j=\sum_{i\le j}2^{3i}q(2^i)^2\asymp B_{2^j}\)（从 \(i=0\) 起），则 \(\sum_{j\ge k}(A_j-A_{j-1})/A_j^2\le1/A_{k-1}\)，首个小尺度可单算。\(B\) 在固定倍率半径可比，得到 (1) 末式。\(s=\delta R\) 时只有有界多项，而 \(l^3q(l)^2\lesssim_{\delta,M}J_R\)，给所述平方上盖。特别在 \(B_s\gg J_R\) 的范围，单靠长端口的确定非负选权及其真实双真空二访，无法留下常数。这是在原两根的普通抽样上积分得到的结论。

## 两根的平滑位移二矩本身有发散下界

对一根 \(P\) 的报告，可在成功时从 \(P\cap W\) 取任意概率荷 \(\mu\)，其每站质量至多 \(1/n\)，失败时置零。记成功概率为 \(p\)，\(m=n^2/R^3\)。令 \(\theta_r\) 是 \(Q_r\) 上的均匀概率，\(\check\mu(x)=\mu(-x)\)。对两份**独立同律**的普通根及选荷，原位移密度的平滑平方预算为
\[
 \mathcal F_R(r)
  =R^3 E\sum_v |(\mu_1*\check\mu_2*\theta_r)(v)|^2
  =R^3\|w*\theta_r\|_2^2,\qquad w=E[\mu*\check\mu].
\]
最后一式来自 Parseval 与两根独立。对 \(1\le r\le R\)，该实际量满足
\[
 \mathcal F_R(r)\ \ge\
 c_M\frac{B_R}{J_R}
       \left[p^2-C_M\frac{J_R}{B_R}\frac{B_{Cr}}{m}\right]_+^2.       \tag{3}
\]
这直接检验了以平滑位移的全二矩给原磁窗制造正概率近遇的提议。[原位移谱判据 (14) 与两访预算 (15)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/root-translation-volume.md)

事实上 \(\sum_v w(v)G(v)=E\mu^\mathsf T G\mu\ge p^2/E\,\mathrm{Cap}_G(P\cap W)\gtrsim p^2 B_R/u_R\)，用的是上面的**整根**容量界及 Cauchy–Schwarz。对 \(|v|\le2r\) 的部分，每站荷的上界与本色根包含于源加真空根，给
\[
 \sum_{|v|\le2r}w(v)G(v)
 \le n^{-2}\sum_{\substack{x,y\in W\\|x-y|\le2r}}
       G(x-y)\Pr(x,y\in P)
 \ \le\ C_M u_R B_{2r}/n^2 .
\]
末步用真实增广二访上盖 \(C h_R G(x-y)\)。若 \(|v|>2r,\ |z-v|\le r\)，则 \(G(v)\le q(\lfloor |z|/2\rfloor)\)。在 \(v\) 的平移 \(r\) 盒内平均这一上盖，再对 \(w*\theta_r\) 用 Cauchy–Schwarz，得到远部至多
\(C_M\sqrt{B_R}\,\|w*\theta_r\|_2\)。这里 \(|z|\le(2M+1)R\)，软化径向核的平方和 \(O_M(B_R)\)。三式相合即得 (3)。无需两点正则变化。[增广磁根的真实两访 (1)–(2)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/current-encounter.md)

特别地，在 \(q(r)=r^{-3/2+o(1)}, B_R/J_R\to\infty\) 的分支，若 \(p\ge p_0>0,\ m\to\infty\)，对于每个固定 \(A>0\) 及 \(r\le\min(R,m^A)\)，都有 \(\mathcal F_R(r)\gtrsim_{p_0,M} B_R/J_R\to\infty\)，因为 \(B_{Cr}=m^{o(1)}\) 至多。此下界允许先去掉任何一批单根报告，只要留下的成功概率有固定下界。在这个范围，要由两根的位移分布得到常数四点，必须直接保留实际近遇的概率份额；(3) 允许二矩的大部分出自少数位移。
