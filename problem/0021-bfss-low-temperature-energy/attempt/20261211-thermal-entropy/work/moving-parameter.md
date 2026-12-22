# 质量与温度随秩变化时的比较

设 $\beta\ge\beta_0>0,\ 0<m\le1$，写
$$
 A=1+\beta^{-1}\log(1/m),\quad L_j=\log(ej),\quad
 p_j=j^{-2}\log Z_{j,m}(\beta).
$$
本文追踪[实矩阵字](real-word.md)中的质量和温度常数。新估计不使用全空间热覆盖。给出的参数路径用于判断比较的分辨率，原题仍按三个顺序极限解释。

## 定理

若 $N=n+r,\ 1\le r\le n,\ n\ge2$，则存在只依赖 $\beta_0$ 的 $C$，使
$$
\boxed{\quad
 \frac{|p_N-p_n|}{\beta}\ \le\
 C\left[
     N^{-1/4}\sqrt r\,L_N A^{5/4}m^{-7/4}
      + (r/N)A^2m^{-4}
 \right].
 \quad}
\tag{1}
$$
特别地，固定 $m$ 时右端对所有大逆温一致。令 $\beta\to\infty$，同一界适用于两秩的基态能量密度差，取 $A=1$。若采用[旧单元的物理热迹上界](https://github.com/TheorySwampland/bfss-matrix-model/blob/c45a2abd2b4a6be62133d1b745aed043fb39ada8/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md)作为额外输入，可在 $m\ge n^{-1/2}$ 范围内令 $A=1$，见后文。

## 能窗与质量尺度

延用[同秩比较](same-rank.md)的符号。使用原算符的代数恒等式 $H_{n,0}^{\rm amb}=\frac1{16}\sum_\alpha Q_\alpha^2$，每个超荷的平方单独无需等于环境算符。对照[旧稿计算](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/operator-audit.md#positivity)，动能、势能分别由 CAR 和 $\operatorname{tr}(\Gamma^i\Gamma^j)=16\delta_{ij}$、$\operatorname{tr}((\Gamma^{ij})^T\Gamma^{kl})=16(\delta_{ik}\delta_{jl}-\delta_{il}\delta_{jk})$ 给出。混合项中的含动量项因三矩阵收缩迹为零消失，系数微分两次相同贡献，用 $\sum_i\Gamma^i\Gamma^{ij}=8\Gamma^j$ 得 $16F$。在全空间光滑紧支核上成立，故下界传到形式闭包。也可另添九个迹方向的正振子。于是无论添不添迹方向，哈密顿量 $H$ 都满足
$$
m^2 W\le H,\qquad
m(T+V+|F|)\le C(H+n^2).
\tag{2}
$$
第二式由 $m|F|\le Cmn^{3/2}|X|\le m^2 W+C'n^2$ 以及第一式得出。所有常数均独立于 $m$。

由 $H\ge c m(T+m W)-C n^2$，按频率 $\sqrt m$ 的振子比较，
$$
\log\operatorname{Tr}_{\rm amb}e^{-\beta H/2}
\le C\beta n^2+ C n^2\log(1/m)\le C_0\beta A n^2 .
$$
此处用 $1-e^{-c\beta m^{3/2}}\ge c_{\beta_0}m^{3/2}$ 及完整有限费米维数。频率一的 singlet 高斯试探给 $\log Z_{n,m}\ge-C\beta n^2$。故对足够大的固定 $D$，完整环境中 $E>D A n^2$ 的热迹至多 $e^{-\beta A n^2} Z_{n,m}$。物理 Gibbs 态也有 $\langle H^2\rangle\le C A^2 n^4$，从而
$$
\langle T+V+|F|\rangle\le C A n^2/m,\qquad
\langle |X|^2\rangle\le C A n/m^2,\qquad
\langle |X|^4\rangle\le C A^2 n^2/m^4.
\tag{3}
$$
末式用 $f=|X|$ 的加权本征函数恒等式及 $H\ge m^2W$，即 $nm^2\langle |X|^4\rangle_\phi/2\le E_\phi\langle|X|^2\rangle_\phi+1/(2n)$。

以下只需处理 $m\sqrt n\ge K_0$，$K_0$ 取充分大固定数。否则 $|p_j|/\beta\le C A$ 已给 (1)，因为 $N\le2n$。在需要证明的一侧，有 $m^{-1}\le\sqrt n$、$A\le C L_n$。

## 带外估计的重标度

仍用 $\mathcal H$ 表示附加了九个频率 $m$ 迹振子的环境算符，取能窗 $E\le 2D A n^2$。将[实矩阵字的四种正权字母](real-word.md)改为
$$
  mX,\qquad \sqrt m\,\Pi,\qquad \sqrt m\, B,\qquad \Psi .
$$
根据 (2)，四者都满足平方范数形式上界 $C(\mathcal H+n^2)/n$。由对易子规则，每次 $\mathcal D$ 的正权字母展开系数绝对和至多 $C/m$。指数乘子 $e^{itX_1}$ 的单次代价为 $|t|/\sqrt m$，故把原总时间乘以 $\sqrt m$ 作为新总时间 $s$。原递推变为
$$
 M_l(s)^2\le C n A M_{l-1}(s)^2+\frac{C(l+s)}{mn} M_{l-1}(s) M_l(s).
$$
于是 $l+s\le m n^{3/2}\sqrt A$ 时 $M_l(s)\le(C\sqrt{n A})^l$。在 $l+s+k\le m n^{3/2}\sqrt A$ 时，带外投影满足
$$
 \|R_\Delta U P_E\|\le(C\sqrt{n A})^l
    \left(\frac{C(l+s+k)\sqrt{n A}}{m\Delta}\right)^k
\tag{4}
$$
对每条上述链 $U$ 成立。由单个 $X$ 的重标度，若检验中仍用原始 $X$，还须额外乘 $m^{-l}$，在当前范围对数至多 $l L_n$。

## 实移位的定量范围

令 $B_*=n+n^{3/4}A^{1/4}\sqrt b\,L_n$。对 $b\ge1$ 先假定
$$
  \sqrt b L_n\le c_* m n^{3/4} A^{1/4} .
\tag{5}
$$
在实矩阵字的证明中，位置球半径现在取 $C\sqrt{n A}/m\le C n\sqrt{L_n}$。谱带向量的梯度上界是 $C n^{3/2}\sqrt{A/m}$。因此原来加入方差 $n^{-12}$ 小高斯的 $L^1$ 代价仍为 $o(1)$，标架网的误差仍小于 $2n^{-100}$，(5) 式的字展开损失仍为 $e^{C L_n^2}$（此处指[实矩阵字式 (5)](real-word.md)）。对秩一位移 $t vv^*$，$j$ 阶导数范数上界变为 $(C n^{3/2}\sqrt{A/m})^j$，因为每个动量需除以 $\sqrt m$。

取
$$
\delta=n^{-3/4}\sqrt m\, A^{-1/4}\sqrt b\,L_n .
$$
有 $\delta\ge n^{-1}$ 对充分大的 $n$ 成立，且 $\delta\le c_* m^{3/2}$。实插值所需阶数为 $C(n+n^{3/2}\sqrt{A/m}\,\delta)=C B_*$。由 $K_0$ 足够大且 $c_*$ 足够小，可在 $m n^{3/2}\sqrt A$ 范围内使用。插值给出的负对数代价为 $C B_*$。有限指数检验的间隔按放大后的位置球重新取值，列表长度仍为 $n^{O(1)}$，新总时间
$$
 s\le C\sqrt m\,b L_n^2/\delta\le C B_* .
$$
因 (5)，$b L_n^2\le C B_*$。按[实矩阵字 (9)–(10)](real-word.md)完成投影单射，取 $k=\lceil C B_*\rceil$、$\Delta=C'\sqrt{n A}\,B_*/m$，在 (4) 中先定两大常数再缩小 $c_*$ 和放大 $K_0$。迹振子计数上界变为 $(1+C A n^2/m)^9$，仍只需多项式维数。得到
$$
 \mathscr N_\lambda(E)
 \le e^{C b L_n}\mathscr N_n^s\left(E+
 C\left(n^{3/2}\sqrt A/m+n^{5/4} A^{3/4}\sqrt b\,L_n/m\right)\right),
 \qquad E\le D A n^2 .
\tag{6}
$$
取 $\Phi_n(b)$ 为括号内两项之和乘大常数 $K$，另定 $\Phi_n(0)=0$。若 (5) 不成立，第二项已使 $\Phi_n(b)\ge Kc_* A n^2$。与能窗上界配合，照[同秩证明](same-rank.md)用正积分和 Gibbs 变分得
$$
 S(\rho)-\beta\operatorname{Tr}\rho H\le \log Z_{n,m}
 +\frac{K\beta}{m}
 \left(n^{3/2}\sqrt A+n^{5/4}A^{3/4}L_n\sqrt{\langle\mathsf b_n\rangle_\rho}\right)
 +e^{-c n}.
\tag{7}
$$
该权重可以随 $\beta$ 选取，因为只在各个固定 $\beta$ 用一次变分。

## 两个角块态

[双向秩比较](two-way-rank.md)中的玻色占据数改用频率 $\sqrt m$，振子质量参数依旧在降秩时取 $N$、升秩时取 $n$。由 (3)，输入总占据数期望至多 $C j^2 A m^{-3/2}$。降秩仍按伴随不变性，升秩时 $B$ 取新频率的真空，所以两方向都有
$$
\langle\mathsf b_{\rm out}\rangle\le C Nr A m^{-3/2}.
\tag{8}
$$
降秩熵损失由 $B$ 侧的平均占据数控制在 $C Nr(1+\log(A m^{-3/2}))$。升秩无熵损失。

两方向的能量超额均至多 $C N r A^2m^{-4}$。具体地，

* 降秩的中心化 Haar 中间投影给四次势增量至多 $C N r\langle|X|^4\rangle/N^2$。其余动能和 Yukawa 项只需 $C N r A/m$，质量项下降。
* 升秩外侧方差改为 $1/(2n\sqrt m)$。混合对易子平方均值及外部平方的求和分别至多 $C N r A m^{-5/2}$ 和 $C Nr/m$（包括势能系数）。二次外部能至多 $C N r$，内部系数变化按 (3) 至多 $C N r A/m$，外部 Yukawa 均值仍为零。

在 (7) 代入 (8)，除以 $\beta$ 与秩平方，得 (1)。这里 $n^{-1/2}\sqrt A/m$ 被第一项吸收，熵损失及归一化改变均被第二项吸收。

## 使用既有热界时

若接受[全空间物理热迹上界](https://github.com/TheorySwampland/bfss-matrix-model/blob/c45a2abd2b4a6be62133d1b745aed043fb39ada8/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md)，则 $m\ge n^{-1/2}$ 时，物理 Gibbs 的 (3) 可直接取 $A=1$。要在 (7) 也取 $A=1$，须另处理环境热迹。该旧稿的式 (2) 允许与辅助表示 $V_\lambda^*$ 共同投影，取辅助能量零再乘表示维数，给出
$$
 Z_\lambda(\beta/2)\le(\dim V_\lambda)^2 e^{C n^2}m^{-9(n-1)} .
$$
这个界只能在控制表示和之后使用。具体做法是把 (7) 的罚项在不满足 (5) 的区域外加 $K' b L_n$，或为所有 $b$ 都外加此项。最高权数及维数平方的因子至多 $e^{6 b L_n}$，取 $K'>8/\beta_0$ 即可在原温度求和。先对各表示的 $E>D n^2$ 尾部用 $e^{-\beta D n^2/2}$ 及上述半温权重，再以完整原温罚项抑制表示数。低窗中未满足 (5) 的表示由 $\Phi_n(b)\ge Kc_*n^2$ 同样控制。这样得 (7) 取 $A=1$ 并增加 $\beta K' L_n\langle\mathsf b\rangle$。经 (8) 归一化多出 $C L_N(r/N)m^{-3/2}$，由 (1) 在 $A=1$ 时的第一项吸收。$m\sqrt n<K_0$ 的有限常数区间仍只需物理热压界。该小节明确依赖旧稿，前面的含 $A$ 版本不依赖。

## 温度分辨率

取 $m=N^{-\rho}$、$t=N^{-\tau}$、$1\le r\le N^\kappa$，$\rho,\kappa\ge0$、$\tau>0$。在同一对秩上使用同一数值 $m,t$，不可对较小秩重新代入另一质量。若
$$
 7\rho+2\kappa+\tfrac{56}{5}\tau<1 ,
\tag{9}
$$
则 (1) 给 $|p_N-p_n|=o(\beta^{-9/5})$，在 $\beta$ 的任何固定正倍数区间上一致。第一项由 (9) 直接得出，第二项用 $4\rho+\kappa+(14/5)\tau<1$。这意味着两秩可在低温目标的压力分辨率上比较。

例如若某个作为参照的秩序列 $n=N-r$ 有
$$
 p_n(c\beta,m^2)-p_n(\beta,m^2)
 =\tfrac59 A_{\rm BFSS}(c^{-9/5}-1)\beta^{-9/5}+o_c(\beta^{-9/5})
$$
对 $c$ 从两侧趋于一的固定数列成立，$A_{\rm BFSS}$ 为原题系数，则同式传给 $N$，由两侧割线可推出该路径 $\beta^{14/5}u_N\to A_{\rm BFSS}$。这个前提没有被证明。该推论只比较路径，不能用一次联合极限代替原题的逐点能量极限。
