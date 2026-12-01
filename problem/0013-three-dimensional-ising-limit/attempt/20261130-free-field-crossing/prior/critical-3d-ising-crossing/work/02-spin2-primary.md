# Spin-2 primary filter 与 decoupling atom

## 1. Conformal-generator primary selector

在三维径向 Hilbert space 中，记 \(D\) 为 dilation generator，\(J^2\) 为 \(SO(3)\) quadratic Casimir，\(C_2\) 为 \(SO(3,2)\) quadratic conformal Casimir。采用径向 adjoint \(K_\mu=P_\mu^\dagger\)，定义

\[
Q=\sum_{\mu=1}^3K_\mu^\dagger K_\mu
=D(D-3)+J^2-C_2\ge0.
\]

\(\ker Q\) 正是被所有 special conformal generators annihilate 的 primary states。对三维 spin \(\ell=2\)，\(J^2=\ell(\ell+1)=6\)。定义

\[
A_2=Q+(J^2-6)^2\ge0.
\]

于是
\[
\ker A_2
=\ker Q\cap\ker(J^2-6)
=\{\text{spin-2 conformal primary states}\}.
\]

这是精确的 kernel 识别，不依赖 conformal blocks。

## 2. 偶自旋 pair-state sector 的有限 gap

对 \(\sigma\sigma\) 或 \(\epsilon\epsilon\) pair states，Bose symmetry 使 OPE primary spin \(\ell_0\) 为偶数。一个来自 \((\Delta_0,\ell_0)\) primary multiplet 的 level-\(n\) descendant，若其 dilation eigenvalue 为 \(\Delta_0+n\)、旋转 spin 为 \(j\)，则

\[
q_{n,j}
= n(2\Delta_0+n-3)+j(j+1)-\ell_0(\ell_0+1)
\]

是 \(Q\) 的本征值。

若 \(j\ne2\)，则整数自旋谱给出
\((j(j+1)-6)^2\ge16\)。若 \(j=2\) 且是 descendant：
- \(\ell_0=0\) 时 \(n\ge2\)，且非真空 scalar 满足 \(\Delta_0\ge1/2\)，故 \(q_{n,2}\ge6\)；
- \(\ell_0=2\) 时 \(n\ge1\)、\(\Delta_0\ge3\)，故 \(q_{n,2}\ge4\)；
- \(\ell_0=4\) 时 \(n\ge2\)、\(\Delta_0\ge5\)，故 \(q_{n,2}\ge4\)；
- \(\ell_0\ge6\) 时 \(n\ge\ell_0-2\)、\(\Delta_0\ge\ell_0+1\)，从而
\(q_{n,2}\ge2(\ell_0-2)(\ell_0-3)\ge24\)。

因此，在由 even-spin primary multiplets 生成的 pair-state sector 中，

\[
A_2=0\quad\text{on spin-2 primaries},\qquad
A_2\ge4\quad\text{on all other states}.
\]

故 \(A_2\) 不仅识别 spin-2 primaries，而且具有显式有限谱隙 \(A_{2,\min}=4\)。该下界使用了三维幺正界与 Bose even-spin selection rule；不能不加修改地用于 \(\sigma\epsilon\) odd sector。特别地，
\[
\|e^{-tA_2}-P_{\ker A_2}\|_{\text{even sector}}\le e^{-4t}.
\]
所以 primary projection 的 heat-filter 误差有显式指数控制。

## 3. Spin-2 primary gap localizer

设 stress tensor 是唯一的 \(\Delta=3,\ell=2\) primary，下一偶 spin-2 primary 的候选 gap 为 \(\Delta_{T'}\ge3\)。定义

\[
B_2=(D-3)(D-\Delta_{T'})
+\frac{(\Delta_{T'}-3)^2}{16}A_2.
\]

在 spin-2 primary sector 上，\(A_2=0\)，而 \(D=3\) 或 \(D\ge\Delta_{T'}\)，故第一项非负。对其它 states，\(A_2\ge4\)，同时

\[
(D-3)(D-\Delta_{T'})
\ge-\frac{(\Delta_{T'}-3)^2}{4}.
\]

第二项至少补偿这个负下界，因此 \(B_2\ge0\)。于是任意 probe family \(\{v_i\}\) 都必须满足

\[
\big(\langle v_i|B_2|v_j\rangle\big)_{ij}\succeq0.
\]

这给出一个显式的 spin-2-primary gap localizer，和 Chiang–Poland 的 scalar-primary localizer 同型。它编码一个给定的 gap 假设；**它本身不证明 Ising 的 \(\Delta_{T'}\ge11/2\)**。若目标是不假设 spin-2 gap 的 exponent island，最终 mixed crossing 系统必须保留该 sector，而不是把上述 gap 当输入。

## 4. Primary spectral atom 与 mixed OPE vector

令 \(P_{\Delta,2}\) 为 pair-state cyclic Hilbert space 中的 joint spectral projector：
\[
P_{\Delta,2}
=\mathbf1_{\{\Delta\}}(D)\,\mathbf1_{\{0\}}(A_2).
\]
若 dilation spectrum 为 pure point 且有限重数，则由谱定理

\[
P_{\Delta,2}
=\mathrm{s}\!-\!\lim_{s,t\to\infty}
e^{-s(D-\Delta)^2}e^{-tA_2}.
\]

在同一 antipodal configuration 上，定义两种 pair-state 的投影矩阵
\[
M_{ab}(\Delta)
=\langle\Psi_{aa}|P_{\Delta,2}|\Psi_{bb}\rangle,
\qquad a,b\in\{\sigma,\epsilon\}.
\]

对一个非简并 primary \(\mathcal O_{\Delta,2}\)，径向 OPE 与 Ward identities 给出

\[
M(\Delta)
=c_{\Delta}(r)
\begin{pmatrix}
\lambda_{\sigma\sigma\mathcal O}^2&
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}\\
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}&
\lambda_{\epsilon\epsilon\mathcal O}^2
\end{pmatrix},
\qquad c_{\Delta}(r)>0.
\]

因此 \(M\) 是 rank one，且 \(M_{11}M_{22}=M_{12}^2\)。若
\(\lambda_{\sigma\sigma\mathcal O}=0\)，第一行和第一列消失，但 \(M_{22}\) 可以非零；这只表示该 primary 从 \(\sigma\sigma\) OPE decouple。简并谱原子是多个 coupling vectors 外积之和，rank 可大于一。

## 5. 从 spectral projector 回到 crossing data

\(D\)、\(J^2\)、\(C_2\) 由 conformal generators 构成；有限阶的 \(D,J^2,Q,A_2\) 多项式作用在 pair states 上，所得 Gram entries 可通过 Ward identities 写成四点函数的有限阶导数。因此 \(P_{\Delta,2}\) 可尝试由有限多项式 spectral filters 逼近。

严格闭合仍需证明：
1. pair-state probe space 对目标 cyclic subspace 足够稠密；
2. radial/OPE convergence 控制高能尾，使多项式滤波极限可交换；
3. 对候选 \(\Delta\) 的 spectral window 可分辨，或明确处理简并与谱聚点。

若这些条件成立，\(M_{11}(\Delta)=0\) 是 \(\sigma\sigma\) channel decoupling 的精确 Gram-kernel criterion。单个有限阶矩阵的近零特征值只提供候选线索，不能替代极限投影证明。
