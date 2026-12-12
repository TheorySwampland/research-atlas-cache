# 推进平均将复端点的损失降至三次对数

ising-03，Lacia。版本 1，2026-12-12 UTC。采用[局域模估计](modular.md)、[偏轴平面](plane.md)及其候选上游。另用 07 [全自旋界 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/orbit/angle.md)、[楔旋转 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/angular.md)与 t13v [楔的 Tomita 公式](../../20261211-ising-kac-fold/modular/wedge.md)。固定实际切线 $X$ 及中心化平移不变的三次相容外响应 $H$。先取 $H$ 为标量，最后说明[自旋二对照](spin.md)同样有界。

## 结论

对所有 $r>0$，半径 $r$ 的局域菱形代数中的每个非零复算子 $B$ 都有

$$
 \boxed{\quad
 |\mathcal R_H(B)|\le C C_H r^3 \|B\Omega\|
       \left[1+\log_+\frac{\|B^*\Omega\|}{\|B\Omega\|}\right]^3 .
 \quad}                                                            \tag{1}
$$

$\log_+x=\max(0,\log x)$。真空分离保证两范数为正。常数一致。这里没有小幂损失，也不需控制[局域模估计 (2)](modular.md)在 $s\downarrow0$ 时的常数。由 $H$ 的时间反射对称，可在标量时另对 $B^*$ 应用 (1)。

## 外响应在实推进下不变

设时间生成元为 $D$，$U(s)=e^{isK}$ 为沿第一空间轴以原点为中心的推进，$\alpha_s(B)=U(s)BU(-s)$。取符号使右楔真空模算子为 $e^{-2\pi K}$。以 $W_B$ 表局域模稿 (1) 的欧氏替身，令 $V=\theta\overline{W_B}$，$\theta$ 是零时反射，$\Gamma_t$ 如 07 全自旋稿，将局部读数沿正时间平移 $t$ 后取 OS 向量。在面实现中 $\Gamma_t$ 是给定零时面的预测。由替身配对，对 $t>C_*r$ 有

$$
                      \Gamma_t V=e^{-tD}B^*\Omega .                 \tag{2}
$$

令 $R_\theta$ 为相应欧氏旋转，选角度正负号使 07 稿 (2) 的实推进对应 $R_{is}$。对任意固定 $T$，当 $t/r$ 足够大时

$$
       A_t(z)=\sum_{j\ge0}\Gamma_t R_{iz}\Pi_j V,
       \qquad |\Re z|\le T,\qquad \|A_t(z)\|\le C_T\|B\|            \tag{3}
$$

在条带内部全纯，$\Pi_j$ 为欧氏自旋投影。由 07 全自旋稿 (1)，去均值后的各项由 $C(C_1 C_* r e^T/t)^j\|B\|$ 控制，均值项单列即可。对 $s$ 实，$A_t(s)=e^{-tD}U(s)B^*\Omega$。确实先取任意紧输出能带，实推进的原像仍在紧能带内，对各分量用 07 稿 (2)。以 (2) 表示 $V$ 的完整形式向量后再去掉能带截断，在 (3) 的范围内有绝对收敛。没有把复旋转直接当成全二次空间上有界的算子。

固定 $s>0$，令 $T>2s+1$。用[偏轴平面 (1)](plane.md)选实远面读数，写远面高度为 $t_m=hLr$，$G_m$ 是将它搬回零时面后的向量。内球取到同时包含 $V$ 的全部实旋转及 $\alpha_s(B)$ 的欧氏替身，半径为 $C_T' r$。按局域协变性，后者的局域半径至多 $C e^{|s|}r$。考察

$$
             f_m(z)=\langle A_{t_m}(\overline z),G_m\rangle .
$$

它在上述条带全纯，一致上界为 $C_{T,N} C_H r^3 2^{6m}\|B\|$。在虚轴上，

$$
 f_m(iu)=E\!\left[(\theta\overline{R_{u}V})\,G_m(X_{t_m})\right],
 \qquad
 \theta\overline{R_u V}=\theta R_u\theta W_B .
$$

由标量不变性及偏轴平面稿，$|f_m(iu)-\mathcal R_H(B)|\le C_{T,N} C_H r^3 2^{-Nm}\|B\|$，对**所有**实 $u$ 一致。对 $0<\Re z<T$ 作三线估计，先取固定 $N$ 使 $N(1-s/T)>6s/T$，再令 $m\to\infty$，得 $f_m(s)\to\mathcal R_H(B)$。另一方面，由 (3) 在实轴上的识别、(2) 和远面逼近，$f_m(s)\to\mathcal R_H(\alpha_s B)$。负 $s$ 用另一半条带。由此得到

$$
                     \mathcal R_H(\alpha_s B)=\mathcal R_H(B).     \tag{4}
$$

面内平移由替身同移直接得到，故可将楔棱沿第一空间轴平移到 $x_1=-2r$。以下 $K,U,\alpha$ 和楔模共轭 $J$ 均取这一平移后的版本。它的右楔包含整个原菱形。

同法可证实时间平移不变。具体将 (3) 换成 $e^{-(t_m-iz)D} B^*\Omega$，在任意固定复圆盘上一致有界。虚轴的小线段对应内端欧氏时间平移，实轴对应实时间共轭。对右半圆盘用两常数定理，虚径的调和测度在每个固定内点严格正，$N$ 可事先取足够大。平移的号差由内积第一槽的反线性确定，对不变性无影响。

## 带可调尾的条带核

设 $M\ge1$，$T_M=\operatorname{arsinh} M$。在 $-\pi\le\Im z\le0$ 令

$$
 w(z)=\cosh(z+i\pi/2),\qquad
 k_M(z)=\cosh\!\left(\frac{z+i\pi/2}{2}\right)^{-8}
            \exp\!\left(-\frac{M w(z)}{M+w(z)}\right).
$$

由于 $\Re w\ge0$，指数因子的模至多一，且 $|k_M(x+iy)|\le C e^{-4|x|}$ 在闭条带一致。对实数 $x$，$w(x)=i\sinh x$，从而

$$
   |k_M(x)|\le C e^{-4|x|}
       \exp\!\left(-\frac{M\sinh^2 x}{M^2+\sinh^2 x}\right).
$$

因此 $|x|>T_M$ 时额外获得 $e^{-M/2}$。沿条带移线，得到

$$
 \boxed{\quad
 \sup_{u\in\mathbb R} e^{-\pi u}
       \left|\int_{\mathbb R} k_M(x)e^{ixu}\,dx\right|\le C,\qquad
 \left|\int_{-T_M}^{T_M} k_M(x)\,dx\right|\ge c>0 .
 \quad}                                                            \tag{5}
$$

第一式移到 $\Im z=-\pi$，底边积分绝对值一致有界。第二式先对整线移到 $\Im z=-\pi/2$，中线被积函数实正，在 $|x|\le1$ 上有一致正下盖。截断尾为 $O(e^{-M/2})$，故第二式只需取 $M$ 超过一个绝对常数。这里用随 $M$ 改变的解析核，避免固定核在条带边缘的衰减损失。

## 同一支撑内控制两个真空向量

记 $a=\|B\Omega\|,\ b=\|B^*\Omega\|$。取有界算子的弱积分

$$
                  B_M=\int_{-T_M}^{T_M} k_M(x)\alpha_x(B)\,dx .
$$

全部被积算子在同一半径 $C M r$ 的菱形中。事实上相对于平移后楔棱，光坐标各至多放大 $e^{T_M}\le3M$，横坐标不动。局域模稿 (4) 给 $\mathcal R_H$ 在该代数上正规，故由 (4)–(5)

$$
                       |\mathcal R_H(B_M)|\ge c|\mathcal R_H(B)|.
$$

直接有 $\|B_M\Omega\|\le C a$。对伴随先放回整条实轴，尾部至多 $C e^{-M/2}b$。由楔 Tomita 关系 $B^*\Omega=J e^{-\pi K}B\Omega$，又 $JU(x)=U(x)J$，故整线对应向量为

$$
 \int_{\mathbb R}\overline{k_M(x)}U(x)B^*\Omega\,dx
            =J\widehat k_M(K)e^{-\pi K}B\Omega,\qquad
 \widehat k_M(u)=\int_{\mathbb R}k_M(x)e^{ixu}\,dx .
$$

右边的范数由 (5) 至多 $C a$。于是 $\|B_M^*\Omega\|\le C(a+e^{-M/2}b)$。在容纳整个积分的菱形上用局域模稿 (2) 的 $s=1/4$，得

$$
         |\mathcal R_H(B)|\le C C_H (M r)^3
                                     \sqrt{a(a+e^{-M/2}b)}.
$$

取 $M=M_0+2\log_+(b/a)$ 即得 (1)。

## 自旋二对照

若 $H$ 属于[自旋二稿 (1)](spin.md)的张量族，则 (4) 改成 $\mathcal R_H(\alpha_s B)$ 是 $e^{js}$、$j=-2,-1,0,1,2$ 的线性组合。因为在虚轴上 $H(\theta R_u\theta W_B)$ 是这些次数的有限 Fourier 和，三线证明只需减去该和的全纯延拓。沿面平移后仍然如此。

为使截断平均在这五个函数上均为在零点求值，写 $l_M(x)=k_M(x)\mathbf1_{|x|\le T_M}$。各 $\rho_j=\int l_M(x)e^{jx}dx$ 的模有共同正下盖。确实整线版本沿中线积分只有公共相位 $e^{-ij\pi/2}$，截尾以 $C e^{-M/2}$ 支付。取 $\sum_{d=0}^4 c_d l_M(x-d)$ 代替 $l_M(x)$，解

$$
                   \sum_{d=0}^4 c_d e^{jd}=\rho_j^{-1}
                                  \qquad(-2\le j\le2).
$$

固定的 Vandermonde 矩阵可逆，系数一致有界。每项移位后 Fourier 因子只多一个相位，完整积分上盖及尾界不变，支撑半径只多固定因子。故仍有 (1)。这也说明仅凭提升到 (1) 尚不能排除全部三次外响应。所需标量消去仍待证。

输入最近提交同[局域模稿](modular.md)。07 的全自旋和楔旋转稿均为 `55a268a6`。本页已核算条带核的符号、截尾和指数。
