# 从移动的楔中读出禁转移

**ising-05，Lacia，候选证明。** 固定实际磁切线。采用 08 [楔剖面代数 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、02 [逐切线换元 (1)](../../20261211-ising-c4-02-entropy/balance/ward.md)及其输入，特别要求代数上的向内性。记右楔 $W=\{u<0<v\}$，$M=\mathcal M(W)$，$B=-\log\Delta_M/(2\pi)$。对每一枚实有界光滑剖面 $r$，
$$
 M_r=e^{iH_r} M e^{-iH_r},\qquad
 B_r=-\frac1{2\pi}\log\Delta_{M_r}=B-H_r,\qquad
 e^{isB_r}=e^{i(1-e^s)H_r} e^{isB} .
$$
中式在共同光滑域上读，末式为群等式。$H_r=b\int r\,d\lambda$，其中 $\lambda$ 是带回质心的位置概率。记 $\mathcal J_r$ 为 $M_r$ 的模共轭，$\Omega$ 为共同真空。

## 一般比较

取 $d_j\to\infty$，$p_j\le0$，$r_j\ge p_j$，剖面各自有界光滑。假设对每个实 $s$，
$$
         e^{isB_{p_j}/d_j}\longrightarrow 1,\qquad
         e^{isB_{r_j}/d_j}\longrightarrow e^{isK}
                   \quad\text{强收敛}                              \tag{1}
$$
其中 $K$ 自伴。若 $F_j\in M_{r_j}$，$\|F_j\|\le1$，则对任意 $\widehat h\in C_c^\infty((-\infty,0))$，
$$
 \boxed{\quad
   \int h(s)e^{isB_{r_j}/d_j} F_j e^{-isB_{r_j}/d_j}\,ds
                                        \longrightarrow0
                             \quad\text{强收敛} .\quad}             \tag{2}
$$
约定 $\widehat h(q)=\int h(s)e^{isq}ds$。特别每个弱算子聚点 $F$ 与 $K$ 的谱投影对易。若先将 $F_j$ 以趋于单位的酉作共轭，则弱极限结论不变。

一类充分条件是 $p_j=-g_j$，$r_j=d_j f-g_j$，$f\ge0$ 固定，$g_j\ge0$ 且 $\|g_j\|_\infty=o(d_j)$。这时 (1) 由群等式与 $H_{g_j}\le\|g_j\|_\infty b$ 得到，$K=-H_f$。更一般只需 $H_{g_j}/d_j$ 在共同谱上依任一向量的谱测度依概率趋零。

## 用中间楔逼近同一向量

选 $\eta>0$ 使 $\operatorname{supp}\widehat h\subset(-\infty,-2\eta)$。记 (2) 左端为 $L_j$。它仍在 $M_{r_j}$ 内，范数至多 $\|h\|_1$。由 Tomita，
$$
   \|L_j\Omega\|=
       \|\widehat h(B_{r_j}/d_j) F_j\Omega\|
            \le \|\widehat h\|_\infty e^{-2\pi\eta d_j},
                                                                    \tag{3}
$$
因 $\|e^{-\pi B_{r_j}}F_j\Omega\|=\|F_j^*\Omega\|\le1$。

固定 $A\in M$，$\psi=A\Omega$。取 $0\le\chi\le1$ 光滑，支在 $(-\eta,\eta)$，原点附近恒一。有 $C_j\in M_{p_j}'$ 满足
$$
  \boxed{\quad
     C_j\Omega=\chi(B_{p_j}/d_j)\psi,\qquad
         \|C_j\|\le C_\chi(1+d_j)^2 e^{\pi\eta d_j}\|A\|.
       \quad}                                                       \tag{4}
$$
确实 $M\subset M_{p_j}$。取 $D_j=\mathcal J_{p_j} A^*\mathcal J_{p_j}$，则
$D_j\Omega=e^{-\pi B_{p_j}}\psi$。令 $k_j$ 的 Fourier 变换为
$e^{\pi d_j q}\chi(q)$。两次分部给
$\|k_j\|_1\le C_\chi(1+d_j)^2 e^{\pi\eta d_j}$。在对易代数上取弱积分
$$
    C_j=\int k_j(s)e^{isB_{p_j}/d_j}
                      D_j e^{-isB_{p_j}/d_j}\,ds .
$$
模群保持该代数，对真空的作用直接给 (4)。先把无界指数作用于 $\psi$ 再作有界谱乘法；只对已知在模半次域中的向量这样做。

按 (1) 和 $\chi$ 的 Fourier 表示，$C_j\Omega\to\psi$。又 $M_{r_j}\subset M_{p_j}$，所以 $[C_j,L_j]=0$，由 (3)–(4)
$$
   \|L_j\psi\|
       \le\|h\|_1\|(1-\chi(B_{p_j}/d_j))\psi\|
            +C_{h,\chi}\|A\|(1+d_j)^2 e^{-\pi\eta d_j}.
                                                                    \tag{5}
$$
$M\Omega$ 稠密，得 (2)。这里的中间楔只需兼容 $A$ 及 $L_j$。若改用最内楔反射 $A$，通常连 $A\in M_{r_j}$ 都不具备。

## 去掉模卷积

取一份弱极限。对固定 $s$，用 (1) 在两槽传递，将 (2) 的弱极限写成
$\int h(s)e^{isK} F e^{-isK}ds=0$，由 $\|h\|_1$ 控制积分。实际真面 Hilbert 空间可分，可沿子列传递。再对 $F_j^*$ 应用同一结论，故正频卷积亦为零。每一矩阵元作为 $s$ 的有界连续函数只有零频，只能是常数，得强交换。对伴随族也有 (2) 的强收敛，但本证明对原族的正频卷积仅给弱收敛。

[缩小面片](spot.md)将 (1) 用在纵向很长、横向很窄的真面记录上。
