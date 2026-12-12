# 局域代数上三次外响应的模范数

ising-03，Lacia。版本 1，2026-12-12 UTC。固定题定模型的实际切线。采用[偏轴平面 (1)](plane.md)及其上游、t13v [欧氏替身 (2)](../../20261211-ising-kac-fold/modular/selection.md)、[楔对偶与菱形 (1)、(5)](../../20261211-ising-kac-fold/modular/wedge.md)及相应的 Tomita 理论。下文只需实时间局域性、真空循环分离和这些局域替身。全部结论按这些同题候选输入使用。对一般局域算子只取一个方向的欧氏替身，未将同一替身假作同时给出所有方向的矩阵元。

## 结论

$P=\{x_3=0\}$ 为零时面，$\Omega=1$，$\omega(B)=\langle\Omega,B\Omega\rangle$，内积右线性。法向正生成元记为 $D$。令 $\mathcal A=\mathcal A_r$ 为以原点为心、零时半径 $r>0$ 的开菱形代数，$\mathcal A'$ 为其对易代数。令 $\Delta$ 为 $(\mathcal A,\Omega)$ 的模算子。对实相容外响应 $H$，假设同心球界 $|H(F)|\le C_H R^3 E|F|$ 对所有 $R>0$ 成立，以复线性延拓。定义

$$
     b(B)=\sup_{C\in\mathcal A',\ \|C\|\le1}|\omega(BC)|,\qquad
     \mathcal R_H(B)=H(W_B),\qquad B\in\mathcal A .
$$

这里 $W_B$ 为[欧氏替身 (2)](../../20261211-ising-kac-fold/modular/selection.md)，有 $\|W_B\|_\infty\le C\|B\|$，只读半径 $C_*r$ 内资料，且对高为 $t>C_*r$ 的任意整面二次读数 $G(X_t)$ 满足

$$
            E[W_B G(X_t)]=\langle\Omega,B e^{-tD}G\rangle .          \tag{1}
$$

右边的 $G$ 是同一面读数搬回零时面后的向量。若两份固定支撑的二次替身均满足 (1)，对二者之差使用[偏轴平面 (1)](plane.md)即可得 $H$ 配对相同。因此 $\mathcal R_H$ 线性，且在不同半径下一致。它在局部乘法 $M_f$ 上等于 $H(f)$。按[单面检出稿 (2)](../order/single.md)和[一般重建](../order/reconstruction.md)的取向，亦有 $\mathcal R_H(B)=H(\Phi_B)$，这里只用了该稿 (2) 的第二行。若 $H$ 在时间反射下不变，则 $\mathcal R_H(B^*)=\overline{\mathcal R_H(B)}$，由替身公式中交换上下半壳即得。

对任意 $0<\delta<1$ 和任意 $0<s<1/2$，有

$$
 \boxed{\begin{aligned}
 |\mathcal R_H(B)|&\le C_\delta C_H r^3 b(B)^{1-\delta}\|B\|^\delta,\\
 |\mathcal R_H(B)|&\le C_s C_H r^3 \|\Delta^s B\Omega\|\\
                  &\le C_s C_H r^3
                            \|B\Omega\|^{1-2s}\|B^*\Omega\|^{2s}.
 \end{aligned}}                                                     \tag{2}
$$

常数对全部实际切线及半径一致。特别地 $0\le B\le1$ 时 $b(B)=\omega(B)$，第一行给出任意低于一次的真空概率幂。第二行无算子范数因子。取 $s=1/4$，对自伴局域向量有 $|\mathcal R_H(B)|\le C C_H r^3\|B\Omega\|$，可按**实线性**延拓至整个局域闭实空间。两行均未给出 $s=0$ 的复线性界。

## 类空对易给第一行

在偏轴平面稿内取平面小圆盘 $D_{\rm p}$，圆心 $(3/2,0)$、半径 $1/16$，高度 $h>0$ 稍后固定。令 $W,L$ 如该稿 (1)，内球半径取 $b_0r$、$b_0>C_*$，将 $W$ 搬回零时面并记为 $G$。写 $M_G$ 为相应乘法。在 $\Re z>0$ 上定义

$$
                    f(z)=\langle\Omega,B e^{-zD}G\rangle .
$$

有 $|f|\le \|B\|\|G\|_\infty$，虚轴有连续边值。对 $|\tau|\le Lr$ 且 $m$ 充分大，$e^{-i\tau D}M_G e^{i\tau D}$ 与 $\mathcal A_r$ 对易。确实，它的支撑在距原点至少 $(3/2-1/16)Lr$ 的空间小片上，按局域性，实时间差加上半径 $r$ 仍小于该距。故

$$
             |f(i\tau)|\le b(B)\|G\|_\infty
                                  \qquad (|\tau|\le Lr).
$$

在 $z=hLr$，这段边界的调和测度为 $\gamma=2\arctan(1/h)/\pi$。两常数定理给

$$
       |f(hLr)|\le \|G\|_\infty b(B)^\gamma\|B\|^{1-\gamma}.
$$

由 (1) 与偏轴平面稿，对每个固定 $N$ 及全部充分大的 $m$，

$$
 |\mathcal R_H(B)|\le C_{h,N} C_H r^3
       \left(2^{6m}b(B)^\gamma\|B\|^{1-\gamma}
                         +2^{-Nm}\|B\|\right).                      \tag{3}
$$

取 $h$ 小到 $\gamma>1-\delta/2$，$N>12/\delta$。当 $y=b(B)/\|B\|$ 充分小时，取 $m=\lfloor(\delta/12)\log_2(1/y)\rfloor$。两项均至多 $C y^{1-\delta}\|B\|$。$y$ 离零时直接用 $W_B$ 的上盖，$y=0$ 时令 $m\to\infty$。这得 (2) 第一行。若 $B\ge0$，将 $B^{1/2}$ 移到 $C$ 两侧即可得 $b(B)=\omega(B)$。这里只施加了局域正算子条件，没有假定有号响应本身保正。

## 由对易代数逼近

固定任意 $N>0$。对每个整数 $n\ge0$，存在 $C_n\in\mathcal A'$，使

$$
 \|C_n\|\le C_N C_H r^3\,2^n,\qquad
 \sup_{\|B\|\le1,\ B\in\mathcal A}
       |\mathcal R_H(B)-\omega(BC_n)|
                  \le C_N C_H r^3\,2^{-Nn}.                        \tag{4}
$$

确实，把 (2) 第一行中的 $\delta$ 取到 $(1-\delta)/\delta\ge N$，以带权算术几何平均把右端改成 $C_N C_H r^3(2^n b(B)+2^{-Nn}\|B\|)$。在 $\mathcal A'_*\oplus\mathcal A$ 中嵌入 $B\mapsto(\omega(B\,\cdot)|_{\mathcal A'},B)$，用上述带权和范数作复 Hahn–Banach 延拓。第一份空间是对易代数的预对偶，延拓的第一分量由一个 $C_n\in\mathcal A'$ 给出，第二分量按其范数付误差，即 (4)。特别地 $\mathcal R_H$ 是局域正规泛函。这里的对易算子允许随 $N,n,r$ 改变。

## 模四分之一次幂

记 $J$ 为 $(\mathcal A,\Omega)$ 的模共轭，设 $C\in\mathcal A'$、$z=C^*\Omega$、$a(C)=\sup_{\|B\|\le1,\ B\in\mathcal A}|\omega(BC)|$。Tomita 定理给 $J\Delta^{-1/2}z=C\Omega$，$JCJ\in\mathcal A$，于是

$$
 \boxed{\quad
 \|\Delta^{-1/4}z\|^2
   =\langle C^*\Omega,JC\Omega\rangle
   =\omega(CJCJ)\le \|C\|\,a(C).
 \quad}                                                            \tag{5}
$$

左端确保中间的数为非负实数。不要求 $C$ 正或自伴。两个端点范数 $\|z\|,\|\Delta^{-1/2}z\|$ 都至多 $\|C\|$。令 $C=C_{n+1}-C_n$，由 (4)–(5) 有

$$
 \|\Delta^{-1/4}z\|\le C_N C_H r^3\,2^{-(N-1)n/2}.
$$

对 $0<s<1/2$，在 $(0,1/4)$ 或 $(1/4,1/2)$ 各自两端按谱 Hölder 插值，得

$$
     \|\Delta^{-s}z\|\le C_N C_H r^3
          2^{[1-(N+1)\min(2s,1-2s)]n} .
$$

固定 $s$ 后选充分大的 $N$，右端可和。$C_0$ 的对应项直接用端点估计。故 $\Delta^{-s}C_n^*\Omega$ 强收敛到范数至多 $C_s C_H r^3$ 的向量 $\eta_s$。由 (4)，

$$
               \mathcal R_H(B)=\langle\eta_s,\Delta^s B\Omega\rangle .
$$

再在 $0,1/2$ 插值并用 $\|\Delta^{1/2}B\Omega\|=\|B^*\Omega\|$ 得 (2) 的最后两行。$\Delta^s\mathcal A\Omega$ 稠密，因为 $\mathcal A\Omega$ 是 $\Delta^{1/2}$ 的核，谱截断给出 $\Delta^s$ 的图核，且 $\Delta$ 单射。因此 $\eta_s$ 唯一。若 $\mathcal R_H$ 为 Hermitian，则 $J\eta_{1/4}=\eta_{1/4}$，因为 $J\Delta^{1/4}B\Omega=\Delta^{1/4}B^*\Omega$。

## 单个开菱形的复端点

额外假设 $H$ 平移不变且中心化。即使只在一个 $r>0$ 上有常数 $K<\infty$ 使

$$
                    |\mathcal R_H(B)|\le K\|B\Omega\|
                           \qquad (B\in\mathcal A_r),              \tag{6}
$$

也有 $H=0$。此处 $B$ 遍历**全部复算子**。

先由 (6) 写 $\mathcal R_H(B)=\langle\psi,B\Omega\rangle$。当 $B\in\mathcal A_{r/2}$，将 $B$ 沿面平移任意 $|a|<r/2$，由 (1) 的替身可同移，故 $\mathcal R_H$ 不变。$\mathcal A_{r/2}\Omega$ 复稠密，故 $\psi$ 在这些平移下不变，也就在全部空间平移下不变。真空在空间平移下的混合性先对面局部乘法由相对密度衰减得出，再用其真空向量稠密性传到全空间。因此 $\psi$ 只可能为真空的倍数，中心化给 $\psi=0$。

对标量 $H$，可由[单面检出](../order/single.md)的开片结论收尾。这里补一个对张量分量同样适用的证明，避免借用单面消去或球面对称。假设 $\mathcal R_H$ 在 $\mathcal A_r$ 上恒零。任取 $n+1$ 枚支在零时中心半径 $r/4$ 的小圆盘内的有界实面柱函数 $f_0,\ldots,f_n$。将 $f_j$ 按顺序放在高度 $-a_j$ 的平面，$a_0=0$，$a_j=s_1+\cdots+s_j$，其中 $s_j>0$ 固定。记乘法为 $M_j$。用[偏轴平面 (1)](plane.md)以足够大的固定内球同时覆盖全部这些实欧氏位置及半径 $C_*r$，写远端高度为 $t=hLr$。按面 Markov 性，

$$
   E[W\prod_j f_j(X_{-a_j})]
      =F_m(\mathbf s),\qquad
   F_m(\mathbf z)=\langle\Omega,M_n e^{-z_nD}M_{n-1}\cdots
                       e^{-z_1D}M_0 e^{-tD}G\rangle .
$$

它在各右半平面有界全纯，界为 $C 2^{6m}$，常数可依赖固定读数、$r,H,N$。令 $U(\tau)=e^{-i\tau D}$。在边界 $z_j=i\tau_j$，因 $U$ 固定真空，可把 $M_nU(\tau_n)\cdots U(\tau_1)M_0$ 在左侧再乘 $U(-\sum_j\tau_j)$。所得 $B(\boldsymbol\tau)$ 为各面乘法在实时间 $-\sum_{k\le j}\tau_k$ 的共轭有序积，$M_0$ 所在时间为零。若 $|\tau_j|\le r/(4n)$，则 $B(\boldsymbol\tau)\in\mathcal A_r$，且范数有共同上盖。由 (1) 和偏轴平面逼近，这块边界上 $|F_m|\le C 2^{-Nm}$。逐变量应用两常数定理，记

$$
               \nu=\prod_{j=1}^n
                    \frac{2}{\pi}\arctan\!\left(\frac{r}{4ns_j}\right)>0.
$$

在 $\mathbf s$ 上得到 $|F_m(\mathbf s)|\le C 2^{[6(1-\nu)-N\nu]m}$。先固定 $N>6/\nu$ 再令 $m\to\infty$，所以 $H(\prod_j f_j(X_{-a_j}))=0$。$n=0$ 已由乘法算子给出。

用平移得到同一小圆柱中任意有限张平面的各面柱乘积均为零，重复高度可先合并。面柱生成圆柱内的体场资料，因法向积分可在均方下以薄片和逼近。于是 $H$ 在一个体开球内恒零。由 t13w [无穷远解析性](../../20261211-scale-rigidity/mirror/infinity.md)及互异构形连通性，全部分离磁矩为零。以 Wick 界去掉碰撞薄带，再用多项式稠密性，得 $H=0$。

## 限制

(2) 与 (4) 不排除非零外响应。端点 (6) 的常数若依赖算子，则上述循环性论证失效。实际上存在[自旋二的负对照](spin.md)，表明需要区分标量与张量。对标量 $H$，(6) 仍待证明，亦未证明 Comparator C。

输入版本同[偏轴平面](plane.md)。欧氏替身及楔对偶两稿最近提交均为 `0400e745`，单面检出及一般重建为 `10179d08`、`7c666711`。未作形式化核验。
