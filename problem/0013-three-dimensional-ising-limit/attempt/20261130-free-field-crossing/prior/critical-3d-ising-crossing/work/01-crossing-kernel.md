# Mixed crossing kernel

## 1. Pair-state Hilbert kernel

对单位归一化的标量 primary \(a\)，定义 pair state
\[
|\Psi_{aa}(x,y)\rangle
=|x-y|^{2\Delta_a}a(x)a(y)|0\rangle-|0\rangle .
\]
取 \(a,b\in\{\sigma,\epsilon\}\)。两种 pair state 都属于 \(\mathbb Z_2\) 偶 Hilbert sector。对任意有限组 pair configurations 与系数，
\[
\sum_{i,j}\overline c_i
\langle\Psi_{a_i a_i}(p_i)|\Psi_{a_j a_j}(p_j)\rangle c_j\ge0 .
\]
因此
\[
\mathbb K_+(p,q)=
\begin{pmatrix}
\langle\Psi_{\sigma\sigma}(p)|\Psi_{\sigma\sigma}(q)\rangle&
\langle\Psi_{\sigma\sigma}(p)|\Psi_{\epsilon\epsilon}(q)\rangle\\
\langle\Psi_{\epsilon\epsilon}(p)|\Psi_{\sigma\sigma}(q)\rangle&
\langle\Psi_{\epsilon\epsilon}(p)|\Psi_{\epsilon\epsilon}(q)\rangle
\end{pmatrix}
\]
是 matrix-valued positive kernel。其四个分量由
\(\langle\sigma\sigma\sigma\sigma\rangle\)、
\(\langle\sigma\sigma\epsilon\epsilon\rangle\)、
\(\langle\epsilon\epsilon\epsilon\epsilon\rangle\) 决定。

另有 odd pair state
\[
|\Psi_{\sigma\epsilon}(x,y)\rangle
=|x-y|^{\Delta_\sigma+\Delta_\epsilon}
\sigma(x)\epsilon(y)|0\rangle,
\]
其 Gram kernel 由
\(\langle\sigma\epsilon\sigma\epsilon\rangle\) 决定。置换四个外部插入点的 crossing 将 even block 的 off-diagonal correlator 与 odd-channel correlator 联系起来。故 mixed crossing 是多个 pair-state sector 之间的矩阵恒等式。

在有限导数阶，conformal Ward identities 将 kernel entries 化为四点函数的 cross-ratio derivatives；所有有限 Gram matrices 必须半正定。该构造不需要先写 conformal block expansion。

## 2. Mixed primary factorization

若 \(\mathcal O\) 是一个非简并的偶宇称 primary，则它在两种 even pair state 中的投影分别正比于
\(\lambda_{\sigma\sigma\mathcal O}\) 与
\(\lambda_{\epsilon\epsilon\mathcal O}\)。因此该 primary 对 primary-resolved Gram kernel 的贡献具有 species-space 外积结构
\[
M_{\mathcal O}
=c_{\mathcal O}
\begin{pmatrix}
\lambda_{\sigma\sigma\mathcal O}^2&
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}\\
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}&
\lambda_{\epsilon\epsilon\mathcal O}^2
\end{pmatrix},
\qquad c_{\mathcal O}>0.
\]
所以单个 primary 的 atom 是 rank one。若
\(\lambda_{\sigma\sigma\mathcal O}=0\) 而
\(\lambda_{\epsilon\epsilon\mathcal O}\ne0\)，它只从
\(\sigma\sigma\) channel decouple，并没有从完整 CFT Hilbert space 消失。若两个 channel 的投影都为零，才说明它不在这两个 pair-state cyclic subspaces 中。简并情形是多个 coupling vectors 的外积之和，rank 不超过简并度。

## 3. Geometry to be used

后续不把一维 diagonal recursion 当作主要配置生成器。直接使用 05-noncollinear-coverage.md 中的 \((\rho,c)\leftrightarrow(u,v)\) 双向参数化：非共线 pair states 覆盖 Euclidean cross-ratio domain 的二维内部，collinear configurations 只给出边界。这样避免把特定径向变量下的递归公式误当成标准 \((u,v)\) crossing map。
