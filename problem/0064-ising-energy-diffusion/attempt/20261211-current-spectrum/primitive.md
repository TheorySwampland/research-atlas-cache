# 全线局域流的原像与半线代价

2026-12-12 UTC，atlas-64。纸面证明，沿用 [半线稿](half-line.md) 的无穷温绝对位置空间。以下不假定无不变流或扩散。若全线局域流有一次原像，则 [所有单点 $X,Z$ 的不变投影联合线性无关](#全部单点实方向的线性独立性)，且 [几乎每个动量的真正零本征空间都无限维](#真实谱窗的低权重部分)。尚未排除这种情形。

## 累积下界

记 $q=(Z_0Z_1+gX_0+hZ_0)/\sqrt\chi$，$J=-2g Z_0Y_1/\sqrt\chi$，$j=-iJ$，$L=[H,\cdot]$，$S$ 为右移。因此 $Lq=(S^{-1}-1)j$。以 $M_n$ 投影到最左非单位点为 $n$ 的全部字。定义

$$
\begin{aligned}
b(\lambda)&=\min_G\big(\|G\|^2+\lambda^{-2}\|LG-j\|^2\big)
=\langle j,(\lambda^2+L^2)^{-1}j\rangle,\\
m(\lambda)&=\min_{F:\ M_iF=0\ (i\le0)}\big(\|F\|^2+\lambda^{-2}\|LF-j\|^2\big).
\end{aligned}
$$

两个极小元分别记为 $G_\lambda,F_\lambda$，取值域均要求在 $\operatorname{Dom}L$ 内。记 $b(0),m(0)$ 为各自的右极限，允许无穷。$b(0)<\infty$ 等价于存在 $G\in\operatorname{Dom}L$ 满足 $LG=j$。此时 $b(0)$ 是最小平方范数，取 $G_0$ 为垂直于核的最小范数解。此等价性及 $G_\lambda\to G_0$ 都由谱定理给出。

**无条件定理。** 存在只依赖链参数的 $c,\lambda_0>0$，使得对 $0<\omega\le\lambda_0$，

$$
\boxed{\displaystyle
 b(\omega)\ge c\left(\omega^2 m(\omega)^3+
 \int_\omega^{\lambda_0}\lambda\,m(\lambda)^3\,d\lambda\right).}
\tag{1}
$$

特别地，若有全线平方可和原像，则 $m(\lambda)=o(\lambda^{-2/3})$，并且 $\int_0^{\lambda_0}\lambda m(\lambda)^3\,d\lambda<\infty$。任何 $m(\lambda)\gtrsim\lambda^{-2/3}$ 的一致下界都会给出 $b(\omega)\gtrsim\log(1/\omega)$。目前未证明这样的前提。其要求的增长快于 [半线稿条件 (21)](half-line.md#另一组标量条件) 中候选的 $m\asymp\lambda^{-1/2}$，后者未证明为扩散的必要条件。

### 配对恒等式

固定 $\lambda$，简记 $F=F_\lambda$，$m=m(\lambda)$，

$$
R=LF-j,\qquad T=\lambda^2 F+L R.
$$

[空间正交性](half-line.md#空间平移的正交性) 和 [通量公式](half-line.md#通量与严格误差) 给出

$$
T=M_0T,\qquad \| (M_0+M_1)R\|\le\sqrt 2\,\lambda,\qquad M_iR=0\quad(i<0).
\tag{2}
$$

写 $c_i=\langle S^i q,F\rangle$。这些数为实数，$\sum_{i\ge1}|c_i|^2\le m$。由最优性，对 $i\ge1$ 有
$$
\langle S^{i-1}j,R\rangle-\langle S^ij,R\rangle
=-\lambda^2 c_i,\qquad
\langle j,R\rangle=-\lambda^2m .
$$

第一式取 $S^i q$ 作变分，第二式取 $F$ 本身。于是对 $0\le n\le m/16$，

$$
-\langle S^n j,R\rangle
=\lambda^2\left(m-\sum_{i=1}^n c_i\right)
\ge \tfrac34\lambda^2m .
\tag{3}
$$

对任意 $G\in\operatorname{Dom}L$，有

$$
\langle S^n G,T\rangle
=\lambda^2\langle S^nG,F\rangle+\langle S^n j,R\rangle+
\langle S^n(LG-j),R\rangle .
\tag{4}
$$

取 $G=G_\omega$，$0\le\omega\le\lambda$，$\omega=0$ 只在有原像时用。若 $m\ge64 b(\omega)$，则 (4) 右侧首尾两项绝对值之和不超过
$\lambda(\lambda+\omega)\sqrt{b(\omega)m}\le\lambda^2 m/4$。从而

$$
|\langle S^nG,T\rangle|\ge\lambda^2m/2,\qquad 0\le n\le m/16 .
\tag{5}
$$

### 锚点代价

由 (2) 也有

$$
|\langle S^nG,T\rangle|
=|\langle L M_0 S^nG,R\rangle|
\le \sqrt2\,\lambda\|L M_{-n}G\| .
\tag{6}
$$

因为 $F$ 在零锚点为空，且 $L M_0$ 仅输出锚点 $-1,0,1$。相邻锚点间的块由 $B,B^*$ 给出，范数不超过二。所以 $M_i$ 保持定义域，且

$$
\|L M_iG\|^2\le C\left(\|M_i LG\|^2+
\sum_{|p-i|\le1}\|M_pG\|^2\right).
\tag{7}
$$

这一步只估与锚点投影的有界对易子，不要求 $L$ 有界。

取足够大的实数 $M$，假定 $M\le m(\lambda)\le 2M$ 以及 $M\ge64 b(\omega)$。在整数 $M/32\le n\le M/16$ 上对 (5)–(7) 平方求和。因 $j$ 锚在零，$\sum_{n\ge1}\|M_{-n}LG\|^2\le \omega^2 b(\omega)$。在结果中用 $\omega\le\lambda$ 并把这项吸收，得到

$$
\boxed{\displaystyle
\sum_{M/32-1\le n\le M/16+1}\|M_{-n}G_\omega\|^2\ge c_1\lambda^2 M^3 .}
\tag{8}
$$

$M$ 的下限是固定常数。(8) 同样适用于任意给定的精确原像 $G$，只需把 $b(0)$ 换成 $\|G\|^2$。它要求以负锚点伸向左方的全部字组成的子空间携带足够的范数。在 $m$ 变大的过程中，不能用有限左端宽度修复流。

### 分组

由 [半线下界与上界](half-line.md#静态延拓下界)，$m$ 连续，随 $\lambda\downarrow0$ 趋于无穷，且 $m\le C/\lambda$。取 $\lambda_0$ 使 $m(\lambda_0)$ 已超过 (8) 所需的固定常数。对 $\lambda=\omega$，若 $m(\omega)\ge64 b(\omega)$，直接用 (8) 即得 (1) 的第一项。否则用 $\omega^2m(\omega)^3\le C m(\omega)$。

把 $[\omega,\lambda_0]$ 按 $M\le m(\lambda)\le2M$ 分组，$M$ 取 $m(\lambda_0)$ 的非负整数次二倍。记每个非空组中最大的 $\lambda$ 为 $\lambda_M$。该组对积分的贡献不超过 $4\lambda_M^2 M^3$。当 $M<64 b(\omega)$ 时，用 $\lambda_M M\le C$，对这些 $M$ 作几何求和，总贡献为 $O(b(\omega))$。其余组对同一个 $G_\omega$ 用 (8)。各组的锚点区间重叠重数有统一上界，故总贡献不超过 $C\|G_\omega\|^2\le C b(\omega)$。这证明 (1)。

若 $b(0)<\infty$，在 (8) 取 $G_0$、$M=m(\lambda)$，左侧随 $\lambda\downarrow0$ 趋零，故有前述严格小阶条件。

## 分数阶与频率窗

令 $\mu_j$ 为 $j$ 在全线生成元 $L$ 的谱测度，不作归一化，设

$$
B_s(\omega)=\int\frac{\mu_j(dx)}{(\omega^2+x^2)^{1+s}},\qquad s\ge0 .
$$

这里 $B_0=b$。对每个固定 $s\ge0$ 有更一般的无条件界

$$
\boxed{\displaystyle
B_s(\omega)\ge c_s
\left(\omega^2 m(\omega)^{3+2s}
+\int_\omega^{\lambda_0}\lambda\,m(\lambda)^{3+2s}\,d\lambda\right).
}
\tag{9}
$$

特别地，若 $j$ 是 $|L|^{1+s}$ 的 Hilbert 空间像，则 $\lambda\, m(\lambda)^{3+2s}$ 在零点附近可积，且
$m(\lambda)=o(\lambda^{-2/(3+2s)})$。例如若 $m(\lambda)\gtrsim\lambda^{-1/2}$，则 $j$ 不在 $|L|^{3/2}$ 的像中。最后一句仍需该假设，并且不排除一次原像。

### 从锚点到频率

固定 $0<\omega\le\lambda_0$。有限传播给出对所有 $s>0$ 的估计

$$
\sum_n (1+|n|)^{2s}\|M_nG_\omega\|^2\le C_s B_s(\omega).
\tag{10}
$$

以下详证所用的频率截断，以免把全线极小元当作有有限支撑。取整数 $p>s$，时间参数 $U\ge1$。令 $\sigma$ 为 $p$ 个 $[-U/p,U/p]$ 上独立均匀实变量之和的分布，$\phi(x)=\int\cos(tx)\sigma(dt)=(\sin(Ux/p)/(Ux/p))^p$。记

$$
g_\omega(x)=\frac{x}{\omega^2+x^2},\qquad
g_{\omega,U}(x)=g_\omega(x)\left(1-\frac{\phi(x)}{\phi(i\omega)}\right).
$$

分母至少一。由卷积公式

$$
\frac{x(\cosh(\omega |t|)-\cos(tx))}{\omega^2+x^2}
=\int_0^{|t|}\cosh(\omega(|t|-v))\sin(vx)\,dv
$$

知 $g_{\omega,U}(L)j$ 是 $0\le v\le U$ 的 $\sin(vL)j$ 加权积分，权重介于零和一之间。[支撑速度界](speed.md) 于是给出固定 $v_0,c>0$，使得

$$
\|\mathbf1_{\{|n|\ge v_0 U\}} g_{\omega,U}(L)j\|\le C U e^{-cU}.
$$

其中 $n$ 为锚点，右侧尾部也可直接用最右占据点界。另一方面

$$
\left|\frac{\phi(x)}{\phi(i\omega)}\right|
\le\min\left(1,\frac{C_p}{(U\sqrt{\omega^2+x^2})^p}\right).
$$

确实，$|\sin y/y|\le\min(1,1/|y|)$，$y/\sinh y\le\min(1,C/|y|)$ 对实 $y$ 成立，取 $|x|,\omega$ 中较大者。把尾部平方估计乘 $U^{2s}$，在 $U=1,2,4,\ldots$ 求和。由于 $p>s>0$，频率误差在每个 $x$ 处的加权平方和至多 $C_s(\omega^2+x^2)^{-s}$ 乘 $|g_\omega(x)|^2$。固定锚点和指数小项均可吸收，因 $B_s(\omega)\ge B_s(\lambda_0)>0$。由 $G_\omega=g_\omega(L)j$ 得 (10)。

### 加权分组

先说明 $B_s(\omega)\gtrsim_s b(\omega)^{1+2s}$。由 $b(t)\le m(t)\le C/t$ 及谱测度总质量有限，可取全体 $t>0$ 并用同一常数，使 $\mu_j([-t,t])\le C t$。因此
$\int_{|x|>r}x^{-2}\mu_j(dx)\le C'/r$，按二倍区间求和即可。取 $r=2C'/b(\omega)$，则 $b(\omega)$ 至少一半来自 $|x|\le r$。在此区间 $\omega^2+x^2\le C/b(\omega)^2$，故得到比较。

现在把 (8) 乘 $M^{2s}$，按 (1) 的分组证明求和。$M\ge64b(\omega)$ 的各组受 (10) 控制。其余各组以 $C M^{1+2s}$ 为上界，几何求和后用刚才的比较。这证明 (9)，包括用 $\lambda=\omega$ 单独估计的第一项。严格小阶结论也直接由积分在 $[\lambda/2,\lambda]$ 上的下界及 $m$ 的单调性得到。

### 一个收缩的频窗

还有一个只用到有限传播和 (8) 的变体。写 $M=m(\lambda)$，$L_\lambda=1+\max(0,\log(1/(\lambda M)))$。有固定常数 $C_0,C_1,c_2>0$，若 $M\ge C_0 L_\lambda$ 且 $0<\omega\le\lambda\le\lambda_0$，则

$$
\int_{|x|\le C_1L_\lambda/M}\frac{\mu_j(dx)}{\omega^2+x^2}
\ge c_2\lambda^2 M^3 .
\tag{11}
$$

若 $b(\omega)>M/64$，由上一节的频率尾界直接成立。否则用 (8)，在滤波器中取 $U=c_3 M$，使 $v_0 U<M/32-1$，并取 $p=\lceil c_4 L_\lambda\rceil$。$c_4$ 可选为充分大的固定数。令频率阈值 $r=2p/U$，则在 $|x|\ge r$ 上 $|\phi(x)/\phi(i\omega)|\le 2^{-p}$。因此误差向量在这个频率外部的平方范数至多 $4^{-p} b(\omega)$，可压到 (8) 右边的十分之一以下。有限时间向量在该锚点区间的平方范数至多 $C U^2e^{-2cU}$，当 $C_0$ 足够大时也可如此控制。用三角不等式，低频部分的平方范数必有量级至少 $\lambda^2 M^3$，而它由 (11) 左侧控制。此窗口在 $M/L_\lambda\to\infty$ 时确实趋零。

## 与零动量流的直接比较

令

$$
B^0(t)=\langle j,(t^2+L_0^2)^{-1}j\rangle_{\mathcal K},
\qquad M^0(t)=tB^0(t).
$$

这里的 $j$ 同时表示绝对位置锚在零的一项与其零动量像。$M^0$ 是非对称规范下的零动量 Abel 响应。对某个固定小 $t_0>0$，当 $0\le s<1/2$ 且 $\omega$ 充分小时成立

$$
B_s(\omega)\ \gtrsim_s\
 \int_\omega^{t_0} t^{-2s}B^0(t)\,dt
\ \gtrsim_s\
\omega^2m(\omega)^{3+2s}+\int_\omega^{\lambda_0}\lambda m(\lambda)^{3+2s}\,d\lambda .
\tag{12}
$$

$s=0$ 时，第一步只需一个动量比较。对 $k=t\in[\omega,t_0]$，有
$\|(t-iL_0)^{-1}(\omega-iL_k)\|\le C$，因为 $\|L_k-L_0\|\le4|k|$，而 $\|(t-iL_0)^{-1}(\omega-iL_0)\|\le1$。应用到 $(\omega-iL_k)^{-1}j$ 再积分即可。

### 分数阶的第一步

对 $0<s<1/2$，用
$Y_\omega=\omega(\omega^2+L^2)^{-1}j$，
故 $LG_\omega+\omega Y_\omega=j$。与 (10) 完全相同的截断给 $\sum_n (1+|n|)^{2s}\|M_nY_\omega\|^2\le C_sB_s(\omega)$。这时只需用

$$
\frac{\omega(\cosh(\omega |t|)-\cos(tx))}{\omega^2+x^2}
=\int_0^{|t|}\sinh(\omega(|t|-v))\cos(vx)\,dv.
$$

对 $k=t\ge\omega$，把 $L_k=L_0+O(t)$ 代入，得

$$
B^0(t)\le C\big(\|G_\omega(t)\|_{\mathcal K}^2+\|Y_\omega(t)\|_{\mathcal K}^2\big).
$$

右端用的是空间 Fourier 变换。只需对这两个向量使用

$$
\int_k |k|^{-2s}\|V(k)\|_{\mathcal K}^2
\le C_s\sum_n(1+|n|)^{2s}\|M_n V\|^2 .
\tag{13}
$$

为证 (13)，按 $1+|n|\asymp2^j$ 作正交分块 $V_j$。在 $|k|\asymp 2^{-i}$ 的环带，$\|V_j\|_{L^2}$ 至多为 $\min(1,C2^{(j-i)/2})\|V_j\|$，由 Parseval 与逐点 Cauchy–Schwarz 得到。两侧分别乘 $2^{is}$ 与 $2^{js}$ 后，卷积核在 $i\ge j$ 一侧按 $2^{-(1/2-s)(i-j)}$ 下降，在 $i<j$ 一侧按 $2^{-s(j-i)}$ 下降，可和。对 $|k|>1$ 直接用 Parseval。这给出 (12) 第一步。

### 双重几何权重的试探

对 $0<\lambda\le t\le1$ 有

$$
d(\lambda)=\lambda^2m(\lambda)
\le C\left(\frac{\lambda^2}{t}+t^3 B^0(t)\right).
\tag{14}
$$

证明取 $z=e^{ik}$，$r=e^{-t}$ 及
$p(z)=(1-r)^2/(1-r z)^2$。令
$a_t=L_0(t^2+L_0^2)^{-1}j$，
则 $\|a_t\|^2\le B^0(t)$、$\|L_0 a_t-j\|^2\le t^2B^0(t)$。试探

$$
F(k)=\frac{p(z)-1}{1-\bar z}\,q+z p(z)a_t
$$

只有严格正次 Fourier 系数，因为 $p(1)=1$。$L_k F(k)-j=p(z)(z L_k a_t-j)$。在 $[-\pi,\pi]$ 上 $|p(z)|\le C t^2/(t^2+k^2)$、$|p(z)-1|\le C\min(1,|k|/t)$，所以

$$
\int_k|p|^2\le Ct,\qquad
\int_k|p|^2 |1-z|^2\le Ct^3,\qquad
\int_k\frac{|p-1|^2}{|1-z|^2}\le C/t .
$$

用 $|z-1|\le |k|$ 与有界动量扰动，再用 $\lambda\le t$，即得 (14)。在这里两次几何因子使第二个积分达到三次幂，单个几何因子一般只给二次幂。

记 $M\le m(\lambda)\le 2M$。固定充分大的 $K$，在 $K/M\le t\le2K/M$ 上，由 $m(\lambda)\le C/\lambda$ 保证 $t\ge\lambda$，而 (14) 的第一项至多 $\lambda^2 M/2$。缩小 $\lambda_0$ 使 $2K/m(\lambda_0)\le t_0$。因此

$$
B^0(t)\ge c\lambda^2M^4,\qquad
\int_{K/M}^{2K/M}t^{-2s}B^0(t)\,dt\ge c_s\lambda^2 M^{3+2s}.
$$

按 (1) 的全部组取 $\lambda=\lambda_M$，这些积分区间除端点外不交，均落在 $[\omega,t_0]$。对 $\lambda=\omega$ 再单独应用一次，证明 (12) 第二步。

### 全线原像的必要条件

令 $\sigma_j$ 为动量零空间中 $L_0$ 对 $j$ 的谱测度。用 (12) 第一步、单调收敛和 $t=|x|v$ 的换元可得

$$
j\in\operatorname{ran}|L|^{1+s}
\quad\Longrightarrow\quad
\int_{\mathbb R}|x|^{-1-2s}\sigma_j(dx)<\infty
\quad\Longleftrightarrow\quad
j\in\operatorname{ran}|L_0|^{1/2+s},\qquad 0\le s<1/2.
\tag{15}
$$

左端是绝对位置空间，右端是零动量空间。特别地，

$$
b(0)<\infty\quad\Longrightarrow\quad
\int_0^{t_0} M^0(t)\,\frac{dt}{t}<\infty,\qquad
M^0(t)\to0 .
$$

最后一步可用 $t/(t^2+x^2)\le1/(2|x|)$ 及支配收敛。对称流与 $i j$ 相差平移及一个局域 $\delta$ 像，在零动量可直接替换 (15) 的右端，在左端至少对 $s=0$ 可以替换。于是任何严格正的零动量 Abel 响应上极限都会排除局域流的全线一次原像。如果响应下极限严格正，则 $b(\omega)\gtrsim\log(1/\omega)$。这些逆否结论仍未证明各自的前提。

## 真实谱窗的低权重部分

这里给出另一族只依赖本链谱投影的无条件下界。与 [低权重谱窗稿](cluster.md) 不同，$\eta=0$ 时从一开始就取真实零本征空间。这个次序对下面的原像障碍是必要的。

令 $P_N$ 投到 Pauli 权重至多 $N$ 的字，$P_{\rm ev}$ 投到偶数个 $Y$ 的字。记

$$
\begin{aligned}
\sigma_N(k,\eta)&=\left\|P_N P_{\rm ev}\mathbf1_{[-\eta,\eta]}(L_k)\right\|_{\rm ess},\\
D_N(\eta)&=1-\operatorname*{ess\,inf}_{k\in\mathbb T}\sigma_N(k,\eta)^2 .
\end{aligned}
$$

$\|\cdot\|_{\rm ess}$ 是到紧算子的距离。它可用字基前 $n$ 项的有限秩投影依次截掉输入再取范数极限计算，故对 $k$ 可测。$Y$ 宇称变换把 $L_k$ 变为 $-L_k$，故 $P_{\rm ev}$ 与此对称谱窗投影对易。

**无条件下界。** 对所有 $\omega\ge0$，取 $b(0)$ 的扩展实值，有

$$
\boxed{\displaystyle b(\omega)\ \ge\ c\sum_{r=2^j,\ j\ge1}D_{2r}(r\omega) .}
\tag{16}
$$

特别地，若有全线局域流原像，几乎每个动量的偶 $Y$ 零本征空间都必须无限维。并且随着允许的低权重上限增加，在零本征空间中能以无限组正交方向逼近低权重，质量亏损的统一界可按二倍尺度求和。这里近似的是向量的低权重比例，零频率约束是精确的。

### 乘积与谱投影

先用任一无迹、归一化、锚点在零的局域向量 $u_0$，假定是单一 $Y$ 宇称，权重至多 $d$。以下最后取 $u_0=q$。设

$$
\rho(p)=\langle u_0,\mathbf1_{I_\omega}(L_p)u_0\rangle,\qquad
I_\omega=\begin{cases}(-\omega,\omega)&\omega>0,\\\{0\}&\omega=0.\end{cases}
$$

有 $0\le\rho\le1$。对每个偶数 $r\ge2$，几乎每个 $k$ 同时满足如下结论。若 $p_i$ 都是 $\rho$ 的 Lebesgue 点且 $\sum_i p_i=k\bmod 2\pi$，则

$$
\sigma_{dr}(k,r\omega)^2\ \ge\ \prod_{i=1}^r\rho(p_i).
\tag{17}
$$

为证此式，取任意有限三角多项式 $f_i(z)$，令 $Q_i=f_i(S)u_0$。先将 $Q_i$ 取窄频部分 $A_i$。

* 当 $\omega=0$ 时取 $A_i=\mathbf1_{\{0\}}(L)Q_i$。按谱定理，时间均值在迹 Hilbert 空间收敛到此向量。时间均值在算子范数中一致有界，故极限是迹表示的 von Neumann 代数中的有界元，且被动力学固定。具体地，将各均值作为左乘算子，取弱算子聚点，对迹真空的作用由 Hilbert 极限唯一确定。
* 当 $\omega>0$ 时取 $A_i=g(L)Q_i$，$0\le g\le1$ 光滑紧支于 $(-\omega,\omega)$，以后用一列这样的 $g$ 逐点逼近 $\mathbf1_{I_\omega}$。$g$ 的 Fourier 反演绝对可积，故 $A_i$ 是有界元。任意平移后这些向量的乘积在 $[-r\omega,r\omega]$ 的时间谱窗中。确实，将 $g(x)=\int h(t)e^{itx}dt$ 代入各因子。在乘积上再作用 $G(L)$，$G$ 取光滑紧支、在该谱窗上为一、在稍大谱窗外为零。重排绝对可积的时间积分，得到多变量滤波系数 $G(\sum_i x_i)\prod_i g(x_i)=\prod_i g(x_i)$。由 Fourier 反演乘积被保持。缩小外部谱窗即得结论。

令 $Y_l=\prod_{i=1}^r S^{il}A_i$ 并减去迹，$X_l=\prod_{i=1}^r S^{il}Q_i$，$l$ 取充分大的整数。$X_l$ 的各段支撑不相交，所以无迹、偶 $Y$、权重不超过 $dr$，在每个动量上随 $l\to\infty$ 弱趋零。为详述其范数与交叉配对，记 $\rho_{X,Y}(p)=\langle X(p),Y(p)\rangle_{\mathcal K}$。则

$$
\begin{aligned}
\rho_{X_l,X_l}&\to \mathop{*}_{i=1}^r |f_i|^2=:H,\\
\rho_{X_l,Y_l}&\to \mathop{*}_{i=1}^r\rho_{Q_i,A_i},\\
\rho_{Y_l,Y_l}&\to \mathop{*}_{i=1}^r\rho_{A_i,A_i}.
\end{aligned}
\tag{18}
$$

卷积在归一化圆周上，收敛在 $L^1$ 中，第一行对大 $l$ 是恒等式。证明时先把各因子取作固定局域无迹量。对每一个整体平移，若不在各自同号段的支撑宽度内，则至少有一个孤立段，其迹为零。其余整体平移使归一迹逐段相乘。这给出 (18) 的全部 Fourier 系数。再用有限区间归一偏迹逼近 $A_i$，保持算子范数有界且无迹，乘积的 Hilbert 误差在 $l$ 上一致趋零。由 $\|\rho_{X,Y}\|_1\le\|X\|\|Y\|$ 即得 (18)。第一行保证 $X_l(k)$ 有界，且它们仅含越来越大跨度的字，故前述逐动量的弱收敛成立。

抽子列使 (18) 逐点几乎处处成立。$Y_l(k)$ 在目标谱窗中，故对 $\Pi=\mathbf1_{[-r\omega,r\omega]}(L_k)$ 有

$$
|\langle X_l(k),Y_l(k)\rangle|
\le\|\Pi P_{\rm ev}P_{dr} X_l(k)\|\,\|Y_l(k)\|.
$$

作用在弱零序列上的任何紧算子都强趋于零，因此可在上极限中以本质范数控制右边，得到
$|\lim\rho_{X_l,Y_l}|^2\le \sigma_{dr}^2 H\,\lim\rho_{Y_l,Y_l}$。
若 $\omega=0$，后两行的卷积均为 $H_1=\mathop{*}_{i=1}^r(|f_i|^2\rho)$。若 $\omega>0$，让 $g$ 沿前述序列趋于指示函数，后两行同样趋于 $H_1$，因为各单项有界且逐点收敛，按卷积积分用支配收敛。故
$\sigma_{dr}^2 H\ge H_1$，包括 $H_1=0$ 的情形。

先对有理复系数的多项式取公共满测集，再按一致逼近可取全部连续 $f_i$。以有界连续函数逐点几乎处处逼近以 $p_i$ 为中心、半宽 $\epsilon$ 的区间指示函数。$r\ge2$ 时，卷积在固定总和 $k$ 处的每一个坐标边际均绝对连续，故仍可取此极限。若 $\sum_i p_i=k$，则分母 $H(k)$ 是量级 $\epsilon^{r-1}$ 的切片体积，而每个单坐标的条件密度至多 $C_r/\epsilon$。前者可将前 $r-1$ 个坐标限在各中心的 $\epsilon/r$ 内，后者由至多 $r-2$ 个自由坐标直接估计。Lebesgue 点条件于是给 $H_1(k)/H(k)\to\prod_i\rho(p_i)$。这证明 (17)。

### 从乘积到累积下界

取 $u_0=q$，故 $d=2$。对 $k\in[-\pi,\pi]$，取 $p_\pm=k/r\pm x$，$|x|\le1/r$。可以同时取这两个点为 Lebesgue 点且

$$
(1-\rho(p_+))+(1-\rho(p_-))
\le C r\int_{|p|\le(\pi+1)/r}(1-\rho(p))\,\frac{dp}{2\pi},
$$

只需对 $x$ 平均。在 (17) 中重复 $r/2$ 对 $p_+,p_-$，以乘积亏损小于等于各亏损之和得

$$
D_{2r}(r\omega)\le C r^2\int_{|p|\le(\pi+1)/r}
 (1-\rho(p))\,\frac{dp}{2\pi}.
$$

沿二倍尺度对右边求和，固定 $p$ 的系数不超过 $C/|1-e^{ip}|^2$。对 $\omega>0$，谱定理给 $1-\rho(p)\le 2(1-P_\omega(p))$，其中 $P_\omega$ 为 [半线式 (2)](half-line.md#定义) 的函数。对 $\omega=0$，$1-\rho(p)$ 是 $1-P_\omega(p)$ 在 $\omega\downarrow0$ 时的单调极限。由 [半线式 (3)](half-line.md#定义) 得到 (16)。

### 试探张量只需逐位置秩三

还可在 (16) 中把本质范数换成一族特定向量对谱窗的最大重叠。保持 $u_0=q$，对每个偶数 $r$ 和 $\eta\ge0$，定义

$$
R_r(k,\eta)=\sup_{f_1=1,\ f_2,\ldots,f_r}
\limsup_{l\to\infty}
\frac{\|\mathbf1_{[-\eta,\eta]}(L_k)X_l(k)\|^2}{\|X_l(k)\|^2},
$$

其中其余各 $f_i$ 取非零、有理复系数的有限三角多项式。分母在 $l$ 充分大时是正常数。因为首个因子仅为 $q$ 的一次位移，最左锚点固定。移回零锚点只需去掉一个整体相位。在每个位置切开 $X_l(k)$ 时，至多切中一个块 $Q_i$。此块是一组 $q_j$ 的有限线性组合，可分为全左、全右和唯一跨键三项。所以每个逐位置切口的 Schmidt 秩都不超过三，与 $r,l,f_i$ 无关。

由弱零性和偶 $Y$ 宇称，$R_r(k,\eta)\le\sigma_{2r}(k,\eta)^2$。而 (17) 仍成立于把左侧换成 $R_r(k,r\omega)$ 之后。确实，(18) 的配对估计只需使用所选 $X_l(k)$ 上的上极限。固定 $f_1=1$ 后，令其余 $r-1$ 个因子逼近各自中心附近的区间指示函数。条件积分中后 $r-1$ 个动量各自在这些区间上独立均匀，首个动量由总和确定。首个动量距 $p_1$ 至多 $(r-1)\epsilon$，边际密度至多 $C/\epsilon$，故同样适用 Lebesgue 点论证。

因此有较强的界

$$
b(\omega)\ge c\sum_{r=2^j,\ j\ge1}
\left(1-\operatorname*{ess\,inf}_k R_r(k,r\omega)\right).
\tag{19}
$$

若 $b(0)<\infty$，则几乎每个 $k$ 上都存在偶 $Y$、逐位置秩至多三的弱零单位向量序列 $x_j$，到真实 $\ker L_k$ 的距离趋零。可以逐次取 $r=2^j$，在定义中逼近上确界，再使 $l$ 充分大，令占据点跨度全部超过 $j$。归一化零谱投影给出一列真正的、同样弱趋零的单位本征向量，距 $x_j$ 也趋零。这不提供对本征向量自身的秩上界，也不提供乘上发散因子以后的误差估计，因而与 [逐位置刚性](position.md) 和 [电流残差](position-bound.md) 均相容。

### 不依赖流的二择

若绝对位置的无迹空间有任意一个非零时间不变量，则几乎每个 $k$ 的 $\ker L_k$ 的偶 $Y$ 部分都是无限维。事实上，取某个单一 Pauli 字，其对不变空间的投影不为零，并移到零锚点。把它作为 $\omega=0$ 的 $u_0$。此时 $\rho$ 实、偶、非负，积分正。偶性来自 Pauli 系数共轭把 $L_p$ 变成 $-L_{-p}$。直接在 (18) 中取 $f_i=1$，得到 $\sigma_{dr}(k,0)^2\ge\rho^{*r}(k)$。$\rho\in L^2$，故 $\rho*\rho$ 连续，且原点值严格正。有限次卷积后覆盖全圆并有严格正下界。于是某个固定 $dr$ 上本质范数已在几乎处处动量上有一致正下界。

反过来，如果偶 $Y$ 零本征空间在任意正测度的动量集上有限维，那么绝对位置空间无非平凡时间不变量。此时 $a(\lambda)=\int_k P_\lambda(k)\to0$，并有 $b(\lambda)\gtrsim 1/a(\lambda)$。最后一步可在 $|k|\le 2\pi a(\lambda)$ 上用 $\int_k P_\lambda=a(\lambda)$，然后从 $|1-e^{ik}|^2\le k^2$ 得到。因此上述有限维条件若能成立，也足够排除全线流原像。

## 宽平台的时间变化

还有一个不需要计算预解式的等价式。对 $n=4,8,16,\ldots$ 取 $a_n=n/2$，令整数上的梯形函数 $f_n$ 在 $[-n-1,1]$ 上为一，在该区间两端各用 $a_n$ 步线性降到零，其余为零。取 $Q_n=\sum_i f_n(i)S^i q$，另补 $Q_1=q$。记 $T=1/\omega$，$\omega=0$ 时 $T=\infty$。有与 $\omega$ 无关的上下比较

$$
\boxed{\displaystyle b(\omega)\asymp
 \sum_{n=1,4,8,16,\ldots}\sup_{|t|\le T}\|\alpha_t(Q_n)-Q_n\|^2 .}
\tag{20}
$$

确实，设 $z=e^{ik}$，$g_n(z)=(\bar z-1)\sum_i f_n(i) z^i$，$g_1(z)=\bar z-1$。对 $n\ge4$，两段斜坡的首差给

$$
|g_n(z)|=\frac{|1-z^{a_n}|\,|1-z^{n+2+a_n}|}{a_n|1-z|}.
$$

于是 $|g_n(z)|\le C\min(n|k|,1/(n|k|))$。另一方面，$|k|$ 小且不为零时，总有一项满足 $1/8\le n|k|\le1/4$，此项有统一正下界。远离零用 $g_1$。故除零点外 $\sum_n |g_n(z)|^2\asymp1$。

由 $L Q_n=g_n(S)j$，对 $\omega>0$ 有

$$
\sup_{|t|\le T}\|\alpha_t(Q_n)-Q_n\|^2
\asymp\langle g_n(S)j,(\omega^2+L^2)^{-1}g_n(S)j\rangle .
$$

上界用 $|e^{itx}-1|^2/x^2\le \min(T^2,4/x^2)$，下界在 $[0,T]$ 取平均，所得乘子为 $2(1-\sin(Tx)/(Tx))/x^2$，在零点取连续延拓。该函数与 $(\omega^2+x^2)^{-1}$ 上下可比。平移与 $L$ 对易，平移谱绝对连续，故可求和得到 (20)。再由单调极限覆盖 $T=\infty$。

### 跨越空隙的传递

记 $\mathbb E_{\ge n}$ 为保留站点 $[n,\infty)$ 的归一偏迹。式 (20) 给出

$$
b(\omega)\ \gtrsim\
\sum_{n=4,8,\ldots}
\sup_{\substack{|t|\le T,\ \|B\|_{\rm op}\le1\\
\operatorname{supp}B\subset[-n,0]}}
\|\mathbb E_{\ge n}\alpha_t(\delta B)\|^2 .
\tag{21}
$$

因为 $Q_n$ 的平台覆盖与 $B$ 相交的全部作用项，
$\delta B=i\sqrt\chi[Q_n,B]$。而 $Q_n$ 的支撑严格在 $n$ 左边，故 $\mathbb E_{\ge n}[Q_n,\alpha_t(B)]=0$。两式相减，用 $\|\alpha_t(B)\|_{\rm op}\le1$ 即证。这里允许输入 $B$ 与时间分别随尺度改变。

若全线有平方可和原像，则甚至有

$$
\lim_{n\to\infty}
\sup_{\substack{t\in\mathbb R,\ \|B\|_{\rm op}\le1\\
 B\ \text{局域},\ \operatorname{supp}B\subset(-\infty,0]}}
\|\mathbb E_{\ge n}\alpha_t(\delta B)\|=0 .
\tag{22}
$$

将平台改成 $[-M-1,1]$，$M$ 可依输入选取，足够覆盖左侧，保留两段斜坡宽度为 $\lfloor n/2\rfloor$。相应 $|g_{n,M}(z)|\le C\min(1,1/(n|k|))$，对所有 $M$ 一致。用 (20) 证明中的单项上界，右边至多为常数乘
$\int_k \min(1,(n|k|)^{-2})\|G_0(k)\|^2$，趋零。证明中只用 $b(0)<\infty$。

在 (22) 中也可把 $\delta B$ 换成 $B-\alpha_s(B)$，$s$ 固定。令平台离 $B$ 的支撑两端各至少 $\lfloor n/4\rfloor$，斜坡宽度取 $\lfloor n/4\rfloor$，对应的能量和记为 $Q$。先在 $B$ 上把 $\alpha_s$ 换成 $U=\exp(is\sqrt\chi Q)$ 的共轭作用，误差在迹范数 $\|\cdot\|_2$ 中至多 $C_s e^{-c n}$，与 $B$ 支撑宽度无关。为见此点，用 Duhamel 公式在 $|v|\le |s|$ 比较两生成元作用于 $\alpha_v(B)$。平台外每条作用项的对易子范数只需计入触及该作用项的 Pauli 字的质量平方根，乘上固定常数。由 [两端支撑界](speed.md)，在两侧距离 $d$ 上分别至多 $C_s e^{-c d}$，求和即得。再用 $\mathbb E_{\ge n}(U X U^*)=\mathbb E_{\ge n}(X)$ 与
$\|\alpha_t(U)-U\|_2\le |s|\sqrt\chi\|\alpha_t(Q)-Q\|_2$，按 (22) 的论证即可。

### 不变代数

记 $\mathcal R$ 为乘积迹的 von Neumann 代数，$\mathcal N$ 为 $\alpha_t$ 的不变子代数，$E$ 为时间不变投影。若 $b(0)<\infty$，有

$$
\mathcal N'\cap\mathcal R=Z(\mathcal N).
\tag{23}
$$

更明确地，每个 $\alpha_s$ 在每个固定输入的 $\|\cdot\|_2$ 拓扑中都是 $\mathcal N$ 内酉元的共轭作用的极限。因为 $G_0$ 与不变空间正交，且 $L G_0=j$，连续性方程给
$(1-E)q=(S^{-1}-1)G_0$。于是对任意实有限权重 $f$，

$$
\left\|(1-E)\sum_i f(i) S^i q\right\|_2^2
=\int_k\left|(1-\bar z)\sum_i f(i) z^i\right|^2\|G_0(k)\|^2 .
$$

取在 $[-n,n]$ 上为一、各经 $n$ 步斜坡降至零的权重，对应的和为 $\widetilde Q_n$。如 (22) 右侧趋零。$E\widetilde Q_n$ 是有界自伴不变元。故用 $\exp(is\sqrt\chi E\widetilde Q_n)$ 代替 $\exp(is\sqrt\chi\widetilde Q_n)$，酉元在迹 Hilbert 范数中的误差趋零。后者在每个局域量上共轭趋于 $\alpha_s$，理由同 (22) 的有限时间比较，再用等距性按稠密性延拓。若 $X\in\mathcal N'\cap\mathcal R$，则前者的共轭作用均保持 $X$，所以 $\alpha_s(X)=X$，得 (23)。

## 与绝对位置 Gibbs 曲率的联合约束

以下 $F$ 表示固定局域无迹测试量，与前文的半线极小元不同。采用 [曲率稿](curvature.md) 的 $\Gamma_j(F)$，由未归一化的物理哈密顿量定义。令

$$
B_F(\omega)=\langle F,(\omega^2+L^2)^{-1} F\rangle,\qquad
\epsilon_F(\omega)=\omega\sqrt{B_F(\omega)} .
$$

这里用的是**绝对位置**的 $L$。谱定理给 $\epsilon_F(\omega)\to\|E F\|_2$。下述界的常数可依赖于 $F$。

**无条件定理。** 对充分小的 $\omega>0$，

$$
\begin{aligned}
\Gamma_1(F)\ne0 &\quad\Longrightarrow\quad
1+b(\omega)\gtrsim_F \epsilon_F(\omega)^{-2},\\
\Gamma_2(F)\ne0 &\quad\Longrightarrow\quad
1+b(\omega)\gtrsim_F \log\big(1+\epsilon_F(\omega)^{-1}\big).
\end{aligned}
\tag{24}
$$

因此若全线局域流有平方可和原像，所有一阶或二阶 Gibbs 系数非零的局域量都必须在绝对位置有真正的零频原子。特别是 $F=X_0 X_1$ 有 $\Gamma_2(F)=g^2\ne0$，此时必须有 $\lim_{\omega\downarrow0}\omega^2B_F(\omega)>0$。反之，只要对其中一个 $F$ 能排除零频原子，就排除了流原像。如果能给 $B_F(\omega)=O(\omega^{-2+\varepsilon})$，$\varepsilon>0$，则二阶条件给 $b(\omega)\gtrsim_{F,\varepsilon}\log(1/\omega)$。

### 证明

对 $R=2^l$ 取双侧梯形，在 $[-R,R]$ 等于一，在两侧各用 $R$ 步降为零，记系数为 $f_R(i)$，记 $Q_R=\sum_i f_R(i)S^i q$。本节不再使用 (20) 的非对称平台。对 $m=1,2$，只要 $R$ 充分大，

$$
\langle F,Q_R^m\rangle=m!\,\chi^{-m/2}\Gamma_m(F),\qquad
\|Q_R^m\|_2\le C_m R^{m/2}.
\tag{25}
$$

第一式中常数和一阶归一化修正消失，因为 $F$、哈密顿量都无迹。任何远离 $F$ 的孤立因子都因乘积迹消去。第二式在 $m=2$ 时展开四个因子的迹，非零项的相交图不能有孤立点，故最多有两个连通分量，只有 $O(R^2)$ 项。

写

$$
D_t=-i\int_0^t\alpha_v j\,dv,\qquad
X_R=Q_R-\alpha_t Q_R=\sum_i c_R(i)S^i D_t,\qquad
c_R(i)=f_R(i+1)-f_R(i).
$$

对 $|t|\le1/\omega$，由 (20) 的上界证明，有

$$
\|D_t\|_2^2\le C b(\omega),\qquad
\sum_R\|X_R\|_2^2\le C b(\omega).
\tag{26}
$$

第二式也可直接由 $\sum_R|\sum_i c_R(i)z^i|^2\le C$ 得到，证法与 (20) 一致。令 $\mathcal S_R$ 投到满足 $\max_{x\in\operatorname{supp}w}|x|\in[R/2,5R]$ 的非空 Pauli 字 $w$ 上。取 $R$ 大于固定阈值后，

$$
\begin{aligned}
|\langle F,X_R\rangle|&\le C_F R^{-1/2}\|\mathcal S_R D_t\|_2,\\
|\langle F,Q_R X_R\rangle|+|\langle F,X_R Q_R\rangle|
&\le C_F\big(\|\mathcal S_R D_t\|_2+\|X_R\|_2\big).
\end{aligned}
\tag{27}
$$

第一行把 $S^i$ 移到 $F$ 上，$\|c_R\|_{\ell^2}=O(R^{-1/2})$，$F$ 的有限字只造成有界重叠。第二行将 $Q_R$ 展为 $S^a q$ 的和。与 $F$ 支撑相交的有限个 $a$ 用 $C_F\|X_R\|_2$ 控制。其余项把平移移回，需与 $D_t$ 配对的字来自

$$
\sum_{i,a}c_R(i) f_R(a)\, S^{-i}\big((S^a q) F\big),
$$

其中两块支撑不交。每块均无迹，故非零字一定含从 $F$ 平移来的占据点，距零至少 $R/2$。所有占据点距零至多 $5R$。每个输出字的重数只依赖 $F$，因为它的占据点数一致有界，从中各取一点标定 $F$ 与 $q$ 中各一个字母的平移即可恢复 $i,a$。所以这些项的总范数至多 $C_F\|c_R\|_{\ell^2}\|f_R\|_{\ell^2}=O_F(1)$。另一个乘积同理。这就给出 (27)。

记 $\mathcal A_\omega$ 为 $0\le t\le1/\omega$ 上的动力学均值。谱定理给 $\|\mathcal A_\omega^* F\|_2\le C\epsilon_F(\omega)$。因此当 $\Gamma_m(F)\ne0$，从固定下限起直到 $R\le c_F\epsilon_F(\omega)^{-2/m}$，有

$$
|\langle F,Q_R^m-\mathcal A_\omega(Q_R^m)\rangle|\ge c_F'>0.
\tag{28}
$$

对一次量，用 (27) 第一行及 (26)，取此范围内最大的二倍尺度，便得到 (24) 第一式，范围为空时调整常数即可。对二次量，使用
$Q_R^2-\alpha_t(Q_R^2)=Q_R X_R+X_R Q_R-X_R^2$
和 $|\langle F,X_R^2\rangle|\le\|F\|_{\rm op}\|X_R\|_2^2$。将 (27) 第二行与此界代入 (28)，应用时间均值的 Cauchy–Schwarz 不等式。于是上述范围内每个 $R$ 都有

$$
\omega\int_0^{1/\omega}
\big(\|\mathcal S_R D_t\|_2^2+\|X_R\|_2^2\big)\,dt\ge c_F''>0 .
$$

各 $\mathcal S_R$ 只有有界重叠。用 (26) 求和，二倍尺度的个数给出对数，证明 (24)。

### 全部单点实方向的线性独立性

若 $b(0)<\infty$，则

$$
\{E X_i,E Z_i:i\in\mathbb Z\}
\quad\text{在绝对位置无迹空间中线性无关。}
$$

事实上 $\Gamma_1(X)=g,\Gamma_1(Z)=h,\Gamma_2(X)=0,\Gamma_2(Z)=2h$，可用 Pauli 正交性直接计算。若有限组合 $F=\sum_i(a_i X_i+b_i Z_i)$ 满足 $EF=0$，由 (24) 这两个系数都必须为零，故 $\sum_i b_i=\sum_i a_i=0$。于是两组 Laurent 多项式都能除以 $1-S$。$E$ 与 $S$ 对易，且 $1-S$ 在无迹空间单射，因此商仍给出有限关系。重复此步，非零 Laurent 多项式不可能含任意高重数的因子。这就证明了线性无关性。相对地，$\delta Z_i=2gY_i$，故每个 $E Y_i$ 都为零。

同理，若两个局域量的一、二阶 Gibbs 系数构成可逆矩阵，则在 $b(0)<\infty$ 下，两组全部平移的不变投影联合线性无关。例子包括 $X_0$ 与 $X_0X_1$。

实际上还排除了系数指数衰减的双向无穷关系。先设 $U$ 为固定局域无迹量，并取 $S^a U$ 代替 (27) 中的测试量。在 (27) 右边把 $\mathcal S_R D_t$ 换成 $D_t$ 后，常数可取为与 $a$ 无关，因为交叠重数和每个局域段的字数不变。于是 $b(0)<\infty$ 时，$\langle S^a U,\alpha_t(Q_R^m)\rangle$ 对所有 $a,R,t$ 一致有界，$m=1,2$。这里静态项只涉及与 $S^a U$ 接触的有限个相交图。对固定 $a$ 让二倍尺度 $R\to\infty$，再由 (26)–(27) 可知

$$
\langle S^a U,E(Q_R^m)\rangle\ \longrightarrow\
m!\,\chi^{-m/2}\Gamma_m(U).
$$

确实，将时间平均的误差按与 (28) 相同的方法估计，先取无限时间，再用各尺度的平方和有界。高阶项 $X_R^2$ 用其绝对值和有界即可。由一致有界性，对任意两组 $\ell^1$ 系数都可交换求和与此极限，故若它们给出前述两个局域量的不变投影之间的关系，则两组系数的和都为零。若系数指数衰减，相应函数在含单位圆的开环域上解析，每次除以 $1-z$ 后仍有指数衰减的系数。由 $1-S$ 单射再次得到关系，因此两函数在 $1$ 点有任意高阶零点，只能恒为零。这仍未确定闭平移空间的谱重数。

还有定量形式。若 $F=(1-S)^d F_0$ 且 $F_0$ 是固定局域量，则

$$
\epsilon_{F_0}(\omega)^2
\le C_{F_0}\eta+C_d\eta^{-2d}\epsilon_F(\omega)^2
\qquad(0<\eta<1).
$$

在 $|k|\le\eta$ 用 $\omega^2(\omega^2+L_k^2)^{-1}\le1$ 及局域向量的有界性，在其余部分除以 $|1-e^{ik}|^{2d}$ 即得。取 $\eta=\epsilon_F^{2/(2d+1)}$ 适用于 $\epsilon_F$ 小时。若 $F$ 为前述单点非零有限组合，除去最大的公共因子 $(1-S)^d$ 后，$F_0$ 必有 $\Gamma_1$ 或 $\Gamma_2$ 非零。因此 (24) 的对数下界对这些 $F$ 仍适用。若 $\Gamma_1(F_0)\ne0$，还可用 $1+b(\omega)\gtrsim_F\epsilon_F(\omega)^{-2/(2d+1)}$。

### 从曲率下界反推流响应

还有一组不要求先排除零原子的比较。若 $\Gamma_2(F)\ne0$，充分小的 $\omega>0$ 和某个固定小 $s_0>0$ 满足

$$
\boxed{\displaystyle
b(\omega)\ \gtrsim_F\
\frac{1}{\omega B_F(\omega)^3}
+\int_{\omega}^{s_0}\frac{ds}{s^2 B_F(s)^3}.}
\tag{29}
$$

先说明动量转换。记 $m_F^0(s)$ 为 $F(0)$ 对零动量生成元的 Abel 响应。与 (12) 相同，$F(k)-F(0)=O_F(|k|)$，故
$B_F(\omega)\gtrsim\int_\omega^{s_0}m_F^0(s)\,ds/s-O_F(1)$。
由 [曲率稿式 (1)](curvature.md#结论)，必有 $B_F(\omega)\gtrsim_F\log(1/\omega)$。在 $0\le k\le s$ 上比较分辨率 $s$ 的两个预解式，另得 $B_F(s)\gtrsim m_F^0(s)-O_F(s)$。这是因为单位化逆算子作用在源的差上至多损失 $\|F(k)-F(0)\|/s=O_F(1)$，在长度 $s$ 的区间上积分平方即可。

[曲率稿式 (6)](curvature.md#用流的-abel-响应控制二阶速率) 中未归一的流与 $i j$ 相差常数因子。取 $t=1/R$，用 $B_F(s)$ 的对数下界吸收 $O_F(s)$，对所有充分小的 $s,t>0$ 有

$$
B_F(s)\gtrsim_F\big(s/t+(t^2/s) M^0(t)\big)^{-1}.
$$

设 $v=s B_F(s)$。若 $v$ 小于固定阈值，取 $t=K v$，$K$ 充分大且固定，得 $M^0(t)\gtrsim_F s^2/v^3$。缩小 $s_0$ 和阈值，保证 $s\le t$ 且 $2t\le t_0$。$B^0$ 为正谱积分，故
$\int_t^{2t} B^0(y)\,dy\gtrsim M^0(t)$。
由 (12) 得到 (29) 的单点项。$v$ 不小的单点项则有界。

对积分按 $v=s B_F(s)$ 分二倍组。在 $V\le v<2V$ 的小值组，用组内 $s$ 上确界的一半以上的任一 $s_*$。该组的贡献至多 $C s_*^2/V^3$，由 $\int_{K V}^{4K V} B^0(y)\,dy$ 控制，使用与 $B^0(Kv_*)$ 的常数倍比较，$v_*=s_* B_F(s_*)$。可取 $s_0$ 足够小使 $K V\ge\omega$，因 $v_*/s_*=B_F(s_*)\to\infty$。这些 $y$ 区间重数有界。其余组的总贡献至多常数，因为被积函数为 $s/v^3$。再用 (12) 即得 (29)。

例如若 $b(\omega)=O(\omega^{-a})$，$0\le a<1$，则在 $t=K v$ 用 $M^0(t)\lesssim b(t)$ 得
$B_F(s)\gtrsim_F s^{-(1-a)/(3-a)}$。
故 $b,B_F$ 不能同时为 $o(\omega^{-(2-\sqrt3)})$。若 $B_F(s)\lesssim s^{-1/3}(\log(1/s))^{1/3}$，(29) 给出 $b(\omega)\gtrsim\log\log(1/\omega)$，在此例中 (24) 还给出更强的对数下界。

## 缺口

这些条件分别约束了全线原像、半线响应、动量零谱、空间传递以及局域曲率。当前没有证明指定链的 $b(0)=\infty$。尤其没有排除绝对位置上的 $X_0X_1$ 零频原子，也没有证明流的零动量 Abel 响应具有正的上极限。即使排除全线一次原像，也仍须证明非零波数下的扩散联合极限。
