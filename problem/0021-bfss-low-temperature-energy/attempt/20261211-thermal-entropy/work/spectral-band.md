# 原哈密顿量下矩阵字的能量转移

## 算符与适用范围

在固定 $m>0$ 下，用 $n$ 表示本节秩。暂时将九个实迹方向的独立谐振子添回玻色空间，仍用原来的 $16(n^2-1)$ 个 Majorana。记环境算符为 $\mathcal H$，保留 $SU(n)$ 所有表示，用全 Hermitian 坐标

$$
X_i=\sum_{a=0}^{n^2-1}x_i^at^a,\qquad
\Pi_i=\frac1n\sum_a p_i^at^a,\qquad
\Psi_\alpha=\frac1{\sqrt n}\sum_{a>0}\psi_\alpha^a t^a,\qquad t^0=I/\sqrt n.
$$

于是 $\mathcal H=H^{\rm amb}_{n,m}+H_{\rm cen}$，迹向的 $H_{\rm cen}$ 是频率 $m$、质量参数 $n$ 的九个一维振子。后面采用频率一的 Bargmann 基，并不改变 $\mathcal H$。

写 $T,V,F,sW$ 为动能、正四次项、Yukawa 项和质量项，$s=m^2$。对 $a,a'>0$ 有 $\sum_{bc} f_{abc} f_{a'bc}=2n\delta_{aa'}$，中心方向的结构常数为零。结合 $\operatorname{Tr}(\Gamma^i\Gamma^j)=16\delta_{ij}$，实反对称费米子系数矩阵的 HS 范数至多 $\sqrt{32n}|X|$。前一式可由完整矩阵基的 $\sum_a t^a B t^a=\operatorname{Tr}(B)I$ 展开两个对易子得到。成对正交化 Majorana 后取绝对值，得 $\|F(X)\|\le C n^{3/2}|X|$。Young 不等式给出形式界

$$
\mathcal H\ge T+V+\tfrac12sW-C_m n^2,
\qquad
\sum_{i,a}\big((x_i^a)^2+(p_i^a/n)^2\big)
\le C_m n^{-1}(\mathcal H+C_m' n^2).
\tag{1}
$$

这里 $|X|^2=\sum_i\operatorname{Tr}X_i^2$。有限秩由此有紧预解和有限热迹。下文只需 (1) 的下界，未对带荷扇区假设超荷平方中每个 Gauss 项为零。

固定 $E_*>0$。令 $P_E=\mathbf1_{(-\infty,E]}(\mathcal H)$，取 $E\le E_* n^2$。在矩阵字中把 $X_i,\Psi_\alpha$ 的权设为一，$\Pi_i$ 的权设为二。每个矩阵字在 $\mathbb C^n\otimes\mathscr H$ 上按矩阵乘法作用，$\mathscr H$ 为全环境空间。还允许把若干矩阵字的指定矩阵元依序相乘。下文的常数可依赖 $m,E_*$。

## 对易子的代数

在 Schwartz 核上设 $\mathcal D A=i[\mathcal H,A]$。直接展开得

$$
\begin{aligned}
\mathcal D X_i&=\Pi_i,\\
\mathcal D\Pi_i&=\sum_j[X_j,[X_i,X_j]]-m^2 X_i
 -\sum_{\alpha,\beta}\Gamma^i_{\alpha\beta}\Psi_\alpha\Psi_\beta,\\
\mathcal D\Psi_\alpha&=i\sum_{j,\beta}\Gamma^j_{\alpha\beta}[X_j,\Psi_\beta].
\end{aligned}
\tag{2}
$$

具体地，取 $[t^a,t^b]=if_{abc}t^c$，则 $F=(i/2)\sum f_{abc}x_i^a\Gamma^i_{\alpha\beta}\psi_\alpha^b\psi_\beta^c$。负梯度除以 $n$ 后的矩阵为 $-(2n)^{-1}\sum\Gamma^i_{\alpha\beta}[t^b,t^c]\psi_\alpha^b\psi_\beta^c$。交换第二项的 $(b,\alpha),(c,\beta)$ 并用 CAR，接触项含 $\operatorname{Tr}\Gamma^i=0$，所以得到 (2) 的乘积。第三式用 $[\psi_b\psi_c,\psi_d]=\psi_b\{\psi_c,\psi_d\}-\{\psi_b,\psi_d\}\psi_c$，此处复合下标包含自旋。特别是 (2) 没有未计入的秩因子。每求一次导，字的权最多增加一，展开系数绝对和的增长因子至多 $C$ 乘原权。矩阵元内部的颜色求和一直保留为矩阵乘法。

以下不需要秩一致的先验本征函数正则性。固定秩的本征向量为 Schwartz 函数，理由如下。对 $\mathcal H\phi=E'\phi$，实截断乘子 $f$ 给

$$
\langle f\phi,(\mathcal H-E')f\phi\rangle
=(2n)^{-1}\||\nabla f|\phi\|^2.
$$

取 $\langle X\rangle^j$ 乘上尺度 $R$ 的光滑截断，梯度由 $C_j\langle X\rangle^{j-1}$ 控制。用 (1) 从 $j=0$ 逐次得任意多项式权的 $L^2$ 范数及加权一阶导数。把方程写成 $\Delta\phi$ 等于矩阵多项式乘 $\phi$，对带权函数使用 $\|\nabla^2 g\|_2=\|\Delta g\|_2$ 的全空间 Fourier 估计，再微分方程归纳得任意加权 Sobolev 范数。Sobolev 嵌入给出断言。因此所有后续字和对易子在有限谱子空间上都有定义。

## 对所有字的统一界

为准确处理多个指定矩阵元，在辅助颜色空间允许插入任意常数收缩矩阵，权记作零。相邻两次插入可合并。指定矩阵元的乘积是这样一条链在单位向量之间的矩阵元，中间插入秩一矩阵即可。令 $M_l$ 为所有权至多 $l$ 的链右乘 $I\otimes P_E$ 后的算符范数上确界。若谱子空间为空无须估计，否则 $M_0=1$，固定秩和 $l$ 时有限。

对任意向量值分量 $u_j$，在位置表象逐点用算符范数不超过 HS 范数及基正交性得

$$
\|X_i u\|^2\le\sum_{k,l,j}\|(X_i)_{kl}u_j\|^2
=\sum_{a,j}\|x_i^a u_j\|^2,
$$

对 $\Pi$ 在 Fourier 表象作相同估计。非交换的费米矩阵须另算。由 CAR 和无迹基完备性，$A=(\Psi_\alpha)_{kl}$ 满足 $\{A,A^*\}=n^{-1}(1-\delta_{kl}/n)I$，故 $\|A\|\le n^{-1/2}$，从而
$$
\|\Psi_\alpha u\|^2\le\sum_k\left(n^{-1/2}\sum_l\|u_l\|\right)^2\le n\|u\|^2 .
$$
对最左端是 $X$ 或 $\Pi$ 的链，令其余部分为 $B$，$u=B P_E v$（省略辅助单位），$\|v\|\le1$。最左端之前的收缩因子直接丢去。由 (1)、(2) 和 $\|\mathcal H P_E\|\le C n^2$，

$$
\begin{aligned}
\|X_i u\|^2+\|\Pi_i u\|^2
&\le Cn^{-1}\langle u,(\mathcal H+C'n^2)u\rangle\\
&\le C n M_{l-1}^2+C(l/n)M_{l-1}M_l.
\end{aligned}
$$

因为 $[\mathcal H,B]P_E$ 的每一项权至多 $l$，第二项没有出现 $M_{l+1}$。连同 $\Psi$ 的界，解二次不等式得

$$
M_l\le C(\sqrt n+l/n)M_{l-1},\qquad
M_l\le(C_0\sqrt n)^l\quad(0\le l\le n^{3/2}).
\tag{3}
$$

同样的证明允许链作用在额外不参与 $\mathcal H$ 的有限维空间上。

## 能量带外估计

令 $A$ 为 $X,\Pi,\Psi$ 的矩阵字或矩阵元乘积的线性组合，权至多 $l\ge1$，系数绝对和至多 $B$。若 $l+k\le n^{3/2}$，(2)、(3) 给出

$$
\|(\operatorname{ad}_{\mathcal H})^k(A)P_E\|
\le B [C(l+k)]^k(C_0\sqrt n)^{l+k}.
\tag{4}
$$

对 $\Delta>0$，高能投影 $R=\mathbf1_{(E+\Delta,\infty)}(\mathcal H)$ 满足

$$
\|R A P_E\|\le\Delta^{-k}\|R(\operatorname{ad}_{\mathcal H})^k(A)P_E\|.
\tag{5}
$$

事实上高低谱之间 $L(B)=\mathcal H_R B-B\mathcal H_P$ 的逆由 $\int_0^\infty e^{-t(\mathcal H_R-E)} B e^{t(\mathcal H_P-E)}dt$ 给出，范数至多 $1/\Delta$。可先取有限高能带再强收敛。该估计不会付出低能带维数。

固定 $0<\eta<1/2$。取 $\Delta=n^{2-\eta}$、$k=\lfloor c n^{3/2-\eta}\rfloor$，其中 $c>0$ 仅依赖常数且足够小。若 $l\log n+\log^+ B=o(n^{3/2-\eta})$，则 (4)、(5) 的右侧至多

$$
B(C_0\sqrt n)^l\left(\frac{C'(l+k)\sqrt n}{\Delta}\right)^k
\le e^{-c' n^{3/2-\eta}} .
\tag{6}
$$

把有限多个这样的映射从不同输入分量相加或堆叠到不同输出，只要总项数的对数也为 $o(n^{3/2-\eta})$ 且上述界一致，同一结论仍成立，可减小 $c'$。

在频率一的 Bargmann 表示中，矩阵 $Z_i$ 乘法对应 $(X_i-i\Pi_i)/\sqrt2$。若使用实正交 Hermitian 基，每一坐标的归一化产生算符为 $\sqrt{n/2}(x-ip/n)$，而方差 $1/n$ 的全纯坐标对应此产生算符除以 $\sqrt n$。从系数矩阵到通常矩阵元的复线性变换是酉的。因而 $b$ 个长度至多 $D$ 的全纯字的指定矩阵元之积，在 (4) 中可取 $l=\max(1,2bD)$、$B=2^{bD/2}$，无需另算内部颜色指标的组合数。
