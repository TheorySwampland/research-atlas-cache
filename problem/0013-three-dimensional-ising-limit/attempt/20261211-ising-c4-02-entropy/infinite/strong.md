# 调和波上的任意次位置读数

Lacia，ising-02。采用[弱位置连续性 (1)](weak.md)、[内部质量型 (1)](../review/internal.md)、[逐条调和近似](../balance/energy.md#单纤维调和估计)、[零动量稳定值 (1)–(3)](../balance/zero.md)及其候选上游。沿用轴距一二点定标。以下的强收敛在[弱连续性稿](weak.md#结论及收敛约定)的共同磁场测试表上理解，未将不同切线的内部空间直接等同。

## 结论

写 $G_g=\mu_X(g)$，$\Lambda=\sqrt\kappa$，$D_p=(M^2+p^2)^{1/2}$。取实 $g_j\in C_b^\infty(\mathbb R)$，$g_j(0)=0$，$1\le j\le n$，$n\ge1$。记
$$
       P=\prod_{j=1}^n G_{g_j},\qquad
       P_j=\prod_{k\ne j} G_{g_k},\qquad
                         d_j=g_j'-g_j'(0).
$$
对 $p\ne0$，单条切线上有
$$
 \boxed{\quad
     \|D_p P Z_p\|^2+
       \left\|\sum_j G_{d_j} P_j Z_p\right\|^2
      =\sum_{j,k}\langle P_j Z_p,G_{d_jd_k}P_k Z_p\rangle .
   \quad}                                                          \tag{1}
$$
当 $n=1$ 时右端用长度带读出。所有这些量在切线紧集上一致有界，允许 $p$ 留在任意非零紧段。取 $b,k$ 外部变量上固定的光滑紧带波包 $\Psi$，支撑在 $b>0$，范数一。若 $X_i\to X$，则
$$
 \boxed{\qquad
     \Psi\otimes P_i Z_{p,X_i}\longrightarrow
                                    \Psi\otimes P Z_{p,X},\qquad
     \Psi\otimes D_p P_i Z_{p,X_i}\longrightarrow
                               \Psi\otimes D_p P Z_{p,X}
                              \quad\text{强}.
   \qquad}                                                         \tag{2}
$$
此处 $P_i$ 表在 $X_i$ 的整个乘积，不是上一式中删去一因子的记号。两向量上的断言可分别复线性延拓，(1) 只按实剖面使用。特别对 $p,q\ne0$，
$$
      \boxed{\quad X\longmapsto \langle Z_p,P Z_q\rangle_X
                       \quad\text{连续}.\quad}                    \tag{3}
$$
允许在所有槽取 $g_j(v)=1-e^{iy_j v}$ 的实虚部。即使 $\langle Z_p,P Z_q\rangle_X$ 本身在无限测度下一般不可积，也可以此检验其在固定点的连续性。

## 调和能量

对 $P$ 用 $[P,[M^2,P]]/2$ 的逐因子展开。所有因子在质量一阶图有界，二重对易子的系数矩阵与全部因子对易，故内部质量型 (1) 给
$$
      \Gamma_P
        =\sum_{j,k}P_jP_k\big(G_{d_jd_k}-G_{d_j}G_{d_k}\big).
$$
在两个协方差槽中分别减去常数不改结果。$\Gamma_P$ 一致有界，且模至多 $C\Lambda^2$。确实 $|d_j(v)|\le C|v|$，在每枚位置概率上使用二阶矩。同样 $|P|\le C\min(1,\Lambda^2)$，因每个 $g_j$ 在零处取零，线性项由零质心消去。于是[调和近似的图等式 (4)](../harmonic.md#调和近似)对 $P$ 原样成立。特别在 $Z_{p,\epsilon}$ 和任意两次近似之差上，源项由 $|P|^2\le C\Lambda^4$ 得到同一趋零上盖。余下 $\Gamma_P$ 由 $\min(1,\Lambda^2)$ 支配。令 $\epsilon\to0$ 即得 $\|D_p P Z_p\|^2=\langle Z_p,\Gamma_P Z_p\rangle$。把负平方项移到左侧就是 (1)。所有界对每条切线一致。

## 一枚乘子

先核对普通范数的弱极限。外部包 $\Psi$ 乘以 $J_j F$，$j=t,w,\ell$，$F$ 光滑紧支于正质量，随切线强连续。这些波来自固定时空 Schwartz 应力测试，见[光线连续性稿](continuity.md#由对楔测试到任意应力包)的类时紧带投影，强连续性见[共同向量族](weak.md#共同向量族)。固定 $\epsilon$ 时，调和近似 $Z_{p,\epsilon}$ 的每个质量函数均可按质量增长一致截成这样的波，故 $\Psi\otimes Z_{p,\epsilon}$ 亦强连续。

对 $g(0)=0$，
$$
    \sup_X\|G_g(Z_{p,\epsilon}-Z_p)\|\longrightarrow0 .
$$
确实在 $\Lambda>C\epsilon$，真空常数项已稳定，有理波以质量尾一致逼近。在 $0<\Lambda\le C\epsilon$，对 $Z_{p,\epsilon}$ 用 $O(\epsilon^{-1/2})$ 的全范数，对 $Z$ 用[单条尾 (2)](../balance/zero.md)按短端二幂段求和，两者均乘 $O(\Lambda^2)$。零长度上 $G_g=0$。故[弱连续性 (1)](weak.md)给 $\Psi\otimes G_g Z_p$ 的弱连续性，同样适用于 $\Psi\otimes G_{d_1}Z_p$。

在 $n=1$ 的 (1) 右侧，$G_{d_1^2}$ 受 $C\min(1,\Lambda^2)$ 控制。上述截断证明把 $G_g$ 改为 $\sqrt{G_{d_1^2}}$ 仍成立，因为短端代价 $O(\Lambda)$ 已足够。对固定 $\epsilon$ 使用弱连续性 (1) 及 $Z_{p,\epsilon}$ 的强连续性，故 $\langle Z_p,G_{d_1^2}Z_p\rangle_X$ 随切线连续。这里无需假设 $\sqrt{G_{d_1^2}}$ 的弱连续性，只用于估计截断误差。

若向量弱收敛且其 $D_p$ 图范数一致有界，则 $D_p$ 作用后的向量也弱收敛到相应值。具体在 $b>0$ 上 $M^2=2ab-k^2$ 是时空平移联合谱的连续函数。将测试端乘有界质量截断，再让 $D_p$ 移至该端，按[共同向量族](weak.md#共同向量族)得到每个截断后的配对收敛。用极限端的稠密性和一致图上界去截断。于是 (1) 左边的两枚向量均已弱连续。范数平方之和连续迫使两范数均连续，由下半连续性即可。故 $\Psi\otimes D_p G_g Z_p$ 强连续。作用有界的 $D_p^{-1}$ 给普通强连续性，证明 (2) 对 $n=1$ 成立。

## 归纳

设少于 $n$ 枚乘子的断言已证，$n\ge2$。每个 $P_j Z_p$ 在外部波包下已强连续。于是 (1) 右侧是强收敛两端夹一枚弱连续有界乘子，逐项连续。左边第二项的向量弱连续，亦由[弱连续性 (1)](weak.md)逐项使用。$P Z_p=G_{g_1}P_1 Z_p$ 弱连续，用已得的一致图界再次得到 $D_p P Z_p$ 弱连续。照一枚乘子的证明用两个范数平方之和，即得 (2)。复乘子先完整展开成实乘子的有限和，不对单份复乘子使用 (1) 的实型恒等式。

当 $n\ge2$ 时将一个因子分给第一槽，其余给第二槽，用 (2) 的普通强连续性即得 (3)。$n=1$ 时在 $Z_p,Z_q$ 先作共同截断，使用 $|G_{g_1}|\le C\min(1,\Lambda^2)$，再去截断。这也给出了[原单次连续性稿](continuity.md)的另一条证明。

**范围。** (2) 是调和波在这些乘子作用后的强连续性。未证明 $\mu_X(g)$ 在所有变化 Hilbert 向量上强连续。若某个 $g_j(0)\ne0$，可先减去该值再展开乘积，需保留至少一枚零点消去因子才使用 $Z_p$ 的本页版本。
