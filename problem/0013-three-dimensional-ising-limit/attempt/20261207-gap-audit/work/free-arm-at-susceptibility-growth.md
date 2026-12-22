# 磁化率首次增长处的自由单臂与原窗四阶

在三维最近邻零场临界 Ising 无限自由态中，写 \(Q_r=[-r,r]^3\cap\mathbb Z^3\)，\(g(x)=\langle\sigma_0\sigma_x\rangle\)，\(q(k)=g(ke_1)\)，
\[
 X=\chi_r=\sum_{Q_r}g(x),\qquad J_r=\sum_{k=0}^{r}(k+2)q(k).
\]
令 \(\pi(r)\) 为无限自由 FK 的原点到 \(\partial Q_r\) 的概率；\(w(r)\) 是有限盒外邻层全正时中心的磁化。固定非零非负光滑体窗，\(d_S\) 为该窗在宽 \(S\) 的归一负四阶。取足够大的固定 \(K\)，令 \(S\) 为首个满足 \(S=2^j\ge r,\ \chi_S\ge KX\) 的宽度。则对所有充分大的整数 \(r\)，
\[
 S\le C\sqrt{XJ_r},\qquad
 \pi(r)\ge\frac{c}{X^{1/4}J_r^{3/4}},\qquad
 d_S\ge\frac{c}{\sqrt X\,J_r^{3/2}w(r)^2}.                         \tag{1}
\]
特别地，若无界的半径列上 \(w(r)X^{1/4}J_r^{3/4}\) 有界，则对应的原宽 \(S\) 上有正常数缺口。这里 \(S/r\) 可以增长。

## 首次增长半径的上界

MMS 给 \(\chi_u\asymp\sum_{k\le u}(k+1)^2q(k)\)、\(q(u)\le C\chi_u/u^3\)，磁化率在任意固定倍径可比。临界磁化率发散；取 \(K\) 大到使首个覆盖 \(r\) 的二幂未过门槛，就有 \(KX\le\chi_S\le CKX\)。在 \(n=S\) 用 Duminil-Copin–Panis 定理 1.3 的反射下界及上述轴向上盖，有
\[
 S^3\le C\chi_{4S}(\chi_{4S}+S J_{4S}),\qquad
 J_{4S}-J_r\le (C/r)\chi_{4S}\le C_K X/r .
\]
又 \(X\le CrJ_r\)，所以 \(J_{4S}\le C_KJ_r\) 且 \(\chi_{4S}\le C_K S J_r\)。这证明 (1) 第一式。该反射下界在精确临界点对全部大尺度适用。[反射定理 (1.13)](https://arxiv.org/html/2404.05700v2) · [轴向壳和与滑动红外界](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)

令 \(Y=|C(0)\cap(Q_S\setminus Q_{r-1})|\)，在原无限自由 FK 律取期望。任意四站同簇的概率至多为其自旋四点函数。Lebowitz 配对上盖逐项求和给 \(EY^3\le3(EY)|Q_S|\chi_{2S}\)。由 Hölder 及 \(EY=\chi_S-\chi_{r-1}\)，
\[
 \pi(r)\ge P(Y>0)\ge (EY)^{3/2}/(EY^3)^{1/2}
              \ge c\sqrt{X/S^3}.
\]
而接线态由均匀实场比较有 \(d_S w(r)^2\ge c\chi_S/S^3\)。将首式的 \(S\) 上界分别代入便得 (1) 后两项。证明中两个边界条件各有自己的观测。[自由态环带三阶矩 (1b)](https://github.com/TheorySwampland/ising-model-cache/blob/db8ccceac5fee9a4fc4ca0fd29db61acc8aca9ae/research/critical-3d-ising-uniqueness-fk-geometry/work/one-arm.md) · [接线态实场比较 (2)](wired-arm-isotherm.md)

## 只用通常红外上界的显式改进

对每个充分大的 \(r\)，另有
\[
 \pi(r)\ge c\max\left\{X^{-5/8},\ \sqrt{X/r^3}\exp[-Cr/\sqrt X]\right\}.
                                                                         \tag{2}
\]
第一项只需 \(J_r\le C\sqrt X\)。确实，取 \(k_0=\lfloor\sqrt X\rfloor\)，前段由通常红外 \(q(k)\le C/(1+k)\) 给 \(C(1+k_0)\)，其后由带权轴向壳和给 \(CX/k_0\)。

为证第二项，置 \(l=\lfloor c_0\sqrt X\rfloor\)，取 \(c_0\) 小使 \(\chi_l\le C(1+l)^2\le X/2\)，且 \(64\le l\le r\)。由 MMS 的环带上盖，\(X/2\le C\sum_{k:\,t=2^kl\le r}t^3q(t)\)。因此其中有一个 \(t\) 满足 \(A(t)=t^3q(t)/X\ge c_1 e^{-t/l}\)，否则对所有壳求和即得矛盾。此前的两访不等式把 \(q(t)\) 向外延拓：在半径 \(t\) 内 \(g\ge q(t)\)，此后半径每增加 \(\lfloor t/8\rfloor\)，最低磁腿至少保留 \(\min(1,c A(t)^2)\) 倍。这里两访盒的行和至多 \(C X\)，因 \(t\le r\)。相对 \(X/r^3\) 的初值为 \(A(t)(r/t)^3\)，到半径 \(6r\) 的总负对数费用至多 \(C(1+r/t)(1+t/l)\le C'r/\sqrt X\)。在 \(Q_{2r}\setminus Q_{r-1}\) 用这个逐点下界估计 \(EY\)，用环带三阶矩及 \(\chi_{4r}\le CX\) 得 (2)。[两访递推的取球位置及分母估计](diameter-transfer.md)

因此即使只采用通常红外上盖，也有
\[
 \pi(r)\ge c\,r^{-5/4}(\log r)^{5/4},\qquad
 w(r)\ge c\,r^{-1}(\log r)^{3/2}.                                    \tag{3}
\]
当 \(X\le A r^2/(\log r)^2\)，第一式来自 (2) 第一项。对于第二式，若 \(X<r^{7/4}\)，已有 \(w(r)\ge c/\sqrt X\)；否则 Cauchy 给 \(B_r=\sum_{Q_r}g^2\ge X^2/|Q_r|\ge c r^{1/2}\)，用 \(w(r)^2X\ge c(1+\log B_r)\) 即得。当 \(X>A r^2/(\log r)^2\)，把 \(A\) 预取充分大使 (2) 的指数损失至多 \(r^{1/4}\)。在 \(Q_{2r}\setminus Q_r\) 用同一环带证明得到 \(\pi(r+1)\ge c r^{-3/4}/\log r\)，因为目标体积仍与 \(r^3\) 可比。边界单调性给 \(w(r)\ge\pi(r+1)\)，而 \(\pi(r)\ge\pi(r+1)\)。[接线界 (4)](wired-arm-isotherm.md)

## 采用已有伸缩对数红外估计时的增益

写 \(E(r)=(\log r)^{1/3}/[\log\log r]^{2/3}\)，以下只取充分大的 \(r\)。同项目 Lorentzian 单元的红外估计 (6) 给 \(q(r)\le Cr^{-1}e^{-cE(r)}\)、\(\chi_r\le Cr^2 e^{-cE(r)}\)。以该研究稿的估计为输入，有
\[
 \chi_r\ge c r^{4/3} e^{c'E(r)},\qquad
 \pi(r)\ge c r^{-5/4} e^{c'E(r)},\qquad
 w(r)\ge c r^{-1}\sqrt{\log r}\, e^{c'E(r)} .                       \tag{4}
\]
前式用已知磁化率插值式 (11)，在 \(n=\lfloor r/4\rfloor\) 取截止 \(k=\lfloor\sqrt n\rfloor\)。其中前两项 \(n^{3/2}, n^2/J_k\) 均至少为 \(c n^{3/2}\)，第三项由 \(\chi_k/k^2\le Ce^{-c E(k)}\) 得所示增益；\(E(k)\asymp E(r)\)。对自由单臂，由 \(J_r\le C r e^{-c' E(r)}\) 与 (1) 即得，该轴和上盖只需在 \(\sqrt r\) 处分段。对接线单臂，当 \(X\ge r^{7/4}\) 时在 \(w(r)^2 X\) 的下界中保留 \(\log B_r\ge c\log r\)；当 \(X<r^{7/4}\) 时 \(w(r)\ge c r^{-7/8}\) 更强。(1)–(3) 的证明独立于此项跨单元红外输入。[伸缩对数红外估计 (6)](https://github.com/TheorySwampland/ising-model-cache/blob/db8ccceac5fee9a4fc4ca0fd29db61acc8aca9ae/research/critical-3d-ising-lorentzian/work/stretched-infrared-bound.md) · [磁化率插值式 (11)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)

## 用自由态实簇读原四阶

在同一个 \(S\) 将正窗自旋和按方差一归一，称为 \(F\)。给它一个平衡的 Edwards–Sokal 键样本，令 \(u_C\) 为自由 FK 簇 \(C\) 在窗内的非负权和。令 \(F_0,F_1\) 是该键样本两次独立公平着色的窗值，也就是平衡 Swendsen–Wang 链中一次更新前后的读数。置
\[
                     A=\frac{\chi_S}{S^3\pi(r)^2}.
\]
在原无限自由态中有一个完全使用自由簇的有限尺度读数
\[
 d_S+3\operatorname{Cov}(F_0^2,F_1^2)
      =2E\sum_Cu_C^4\ \ge c A
      \ \ge\frac{c'}{\sqrt X\,J_r^{3/2}\pi(r)^2}.                      \tag{5}
\]
而且，以至少 \(c_f>0\) 的概率，直径至少为 \(2r\)、质量 \(u_C\ge c_f\sqrt A\) 的实簇，合计承载至少 \(c_f\) 的平方质量。

确实，写 \(Q=\sum_Cu_C^2\)。条件着色给 \(EQ=1\)，\(E(F^4\mid\mathrm{FK})=3Q^2-2\sum_Cu_C^4\)，\(\operatorname{Cov}(F_0^2,F_1^2)=\operatorname{Var}Q\)。条件 Jensen 给 \(EQ^2\le EF^4\le3\)。直径小于 \(2r\) 的簇承载的平方质量期望至多为 \(C_f\chi_{2r}/\chi_S\le1/2\)，由窗行和及门槛 \(K\) 的选择。每枚其余簇的每个顶点均有到自身半径 \(r\) 的臂；故其一次质量总和的期望至多 \(C_f\pi(r)\sqrt{S^3/\chi_S}=C_f/\sqrt A\)。取 \(t=c_0\sqrt A\)，使这些长簇中质量低于 \(t\) 的平方质量期望至多 \(1/4\)。于是高于此门槛的长簇平方质量 \(Z\) 有 \(EZ\ge1/4\)，且 \(EZ^2\le3\)。Paley–Zygmund 给所述统一正概率，而 \(\sum_Cu_C^4\ge t^2 Z\) 即证 (5)。这也给 \(A\le C_f\)，与自由单臂的环带证明相容。

若无界半径上 \(\pi(r)X^{1/4}J_r^{3/4}\le M\)，则 (5) 的右端至少为 \(c/M^2\)。若同时 \(d_S\to0\)，平衡更新后的平方磁化必须保留一致正的相关。具体地，若 \(C_k=\operatorname{Cov}(F_0^2,F_k^2)\)，条件期望分解使自旋链的转移算子为正自伴收缩。故 \(C_k\ge C_0(C_1/C_0)^k\) 对每个固定整数 \(k\ge1\) 成立，这是对 \([0,1]\) 上的归一谱测度用 Jensen；\(C_0=2-d_S\)。因此在同一列上只要某个固定步数的平方磁化协方差趋零，就有 \(\liminf d_S>0\)（对任何趋零四阶的子列用前述反推）。这些比较仍需关于原单臂或实簇更新的额外上界才能判定目标。

## 自由单臂在四分之三幂附近的对数尺度平均

令 \(a_j=2^{3j/4}\pi(2^j)\)。对任意固定 \(0<\gamma<1/15\) 和充分大的整数 \(N\)，有
\[
 \frac1N\sum_{j=\lceil\theta N\rceil}^{N} a_j^4
                       \ge c_{\theta,\gamma}(\log N)^\gamma            \tag{6}
\]
在一般情形可取 \(0<\theta<3/8\)，在待解的 \(p_*=3/2\) 分支可取每个 \(0<\theta<1\)。特别地，在每个这样的区间，有一个真实半径 \(r=2^j\) 满足 \(r^{3/4}\pi(r)\ge c(\log\log r)^{\gamma/4}\)。这是关于四次幂平均的下界，其中允许少数尺度给出很大贡献。

写 \(b_j=2^{-3j/4}\sqrt{\chi_{2^j}}\)。自由环带矩式 (1b) 中取外半径 \(2r\)、内半径 \(r\)，则
\(\sqrt{\chi_{2r}}-\sqrt{\chi_r}\le C r^{3/2}\pi(r)\)。令 \(m=\lceil\theta N\rceil\)，迭代得
\[
 b_j\le 2^{-3(j-m)/4}b_m+
       C\sum_{i=m}^{j-1}2^{-3(j-1-i)/4}a_i \qquad(j\ge m).
\]
由 MMS，\(B_{2^{j+1}}-B_{2^j}\le C2^{3j}q(2^j)^2\le C b_j^4\)。对 \(n=\lceil\nu N\rceil\) 至 \(N-1\) 求和，核在 \(\ell^1\) 中，离散 Young 不等式给
\[
 B_{2^N}-B_{2^n}\le C2^{-3(n-m)} b_m^4+
                                  C\sum_{i=m}^{N-1}a_i^4.
\]
在一般情形，红外上盖给 \(b_m^4\le C2^m\)，可取 \(4\theta/3<\nu<1/2\) 使端部项趋零。平方边际有 \(b_m^4=2^{o(m)}\)，故只需 \(\theta<\nu<1\)。在这两个范围内，本尝试此前的泡图环带下界均给左边至少 \(cN(\log N)^\gamma\)；向上取整的内截止可用稍大的固定 \(\nu'\) 处理。此即 (6)。[同一原格的泡图环带增长 (9)–(10)](distributed-source.md)

若进一步假设平方边际的全尺度协方差唯一，则每个充分大半径都满足
\[
 r^{3/4}\pi(r)\ge c\max\{(1+\log B_r)^{1/60},\ d_r^{-1/56}\}.
\]
事实上 Stieltjes 参照的正则变化和 \(\chi_r\) 与之可比，保证有固定 \(s\) 使 \(\chi_{\lceil sr\rceil}\ge K\chi_r\) 对全部大半径成立。环带三阶矩给 \(r^{3/4}\pi(r)\ge c\sqrt{\chi_r/r^{3/2}}\)。再用同一来源的 (8)，其中 \(H=\chi_r/r^{3/2}\ge c\)，\(d_r\ge c_f(1+H)^{-28}\) 且 \(H\ge c_f(1+\log B_r)^{1/30}\)。这一步的额外唯一性条件没有用于 (5) 或 (6)。
