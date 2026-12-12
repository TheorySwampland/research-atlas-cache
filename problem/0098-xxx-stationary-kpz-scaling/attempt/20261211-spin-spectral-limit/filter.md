# 静态载体平均与时间生成元的算子核

端名 `atlas-98`，Lacia，2026-12-12。新纸面推导，待复核。对所有足够小的空间尺度同时施加一个静态平均。得到普通概率二阶范数下的流逼近，并给出一个不使用物理时间的时间生成元算子核。这里的强逼近带有明确指定的载体平均，不声称原始近邻流在普通二阶范数有有限极限。

## 平均

设 $h$ 表示空间长度，$\xi=\sqrt h$，$H=1/h$。本篇令
\[
 R=H^{1/58},\qquad
 P(h)=\prod_{i=1}^6\left(\frac1{m_i}\sum_{j=0}^{m_i-1} S_{c_i,j}\right),
 \quad
 \begin{cases}
 r_i=2^{i-1},\ B_i=r_i+1+i/8,\\
 m_i=\lceil R^{r_i}\rceil,\ c_i=\xi R^{B_i/2}.
 \end{cases}
\]
沿用 [多时刻弱方程](weak.md) 的 $S_{c,j}$，$j=0$ 取恒等。所有算子在双侧概率空间上使用，均与时空群对易。取二进尺度 $\lambda=2^{-k}$，$0<\lambda\le1$，令
\[
 A_\lambda=\prod_{h=2^{-j}\le\lambda}P(h).
 \tag{1}
\]
此乘积按强极限存在，$A_\lambda$ 及其伴随在 $\lambda\downarrow0$ 时强趋于恒等。在一次场上有
\[
 \boxed{\displaystyle
 \|(I-A_\lambda)W^a(f)\|_2
       \le C \lambda^{1/25}\|f'\|_2 .}
 \tag{2}
\]
事实上 [有序配对](ordered.md) 式 (4) 在 $p$ 处给出
\[
 \|1-P(h)\|_{2,p}
 \le C |p| H^{-1} R^{55.2}\le C |p| h^{1/25}.
 \tag{3}
\]
这里用 $B_6+(2/3)r_6=33.75+64/3<55.2$，留出的幂可吸收 $\Lambda$。前一不等式对展开的任一子词也成立。$\|\cdot\|_{2,p}$ 指在单自旋的联合谱中给定 $p_0=p$ 的条件二阶范数。于是在任何光滑一次场上，逐尺度的位移误差可和。有限个一次场的有界 Lipschitz 函数也如此，由保测拉回和逐词取平均得到。此类函数稠密，部分乘积为收缩，故得到强极限及其趋于恒等。伴随平均用逆位移同理。式 (2) 由 (3) 逐尺度求和及 Plancherel 得到。

## 二阶范数下的时间导数

令 $\mathcal D=iH_{\rm ph}$，即 $\partial_t\mathcal T_t|_0$ 的闭生成元。对实光滑紧支或 Schwartz 测试 $f$，
\[
 \boxed{\begin{aligned}
 A_\lambda W^a(f)&\in\operatorname{Dom}\mathcal D,\\
 \|\mathcal D A_\lambda W^a(f)-A_\lambda C_l^a(f)\|_2
       &\le C_f\, l^{1/25},\qquad
             l=2^{-j}\le\lambda^2 .
 \end{aligned}}
 \tag{4}
\]
这里 $C_l(f)=J_l(f')$，可用 [任意时间接触项](response.md) 的任一固定允许核。收敛为整个概率空间的二阶收敛。特别地，
\[
 \left\|\mathcal T_tW^a(f)-W^a(f)
          -\int_0^t\mathcal T_s A_\lambda C_l^a(f)\,ds\right\|_2
 \le C_f\big(\lambda^{1/25}+|t|l^{1/25}\big).
 \tag{5}
\]
这项由 (2)、(4) 和时间积分直接给出。

先在 [切口输出](output.md) 的核上保留式 (2) 的全部矩条件。用
$Y[f']=\int f'(x)T_xYdx$。
令 $Z$ 为下列两个差之一，
\[
 \begin{split}
 &\big(J_k^{\rm sp}(\sqrt h)-J_*(\sqrt h)\big)[f'],\\
 &\big(J_*(\sqrt h)-J_*(\sqrt{h/2})\big)[f'] .
 \end{split}
\]
对 $h=2^{-j}\le\lambda$，有
\[
 \|A_\lambda Z\|_2\le\|P(h) Z\|_2
     \le C_f\sqrt{H\log(eH)}\,R^{-63/2}
     \le C'_f h^{1/25}.
 \tag{6}
\]
在这里直接用 [多时刻弱方程](weak.md) 式 (5) 的第二行证明，原来 $R$ 的上限只用于第三行。点范数、左右两端和中间投影的估计不需该上限，所需 $R^{448-63}\ge H$ 仍成立。尺度比为固定常数时，低次压缩的小参数、左尾指数和右侧消去仍只变固定倍数，所以第二种差也可统一在较大的 $h$ 使用 $P(h)$。最后 $1/2-63/116=-5/116<-1/25$。有界 $H$ 用普通二阶界，允许固定的核常数。

因此 $A_\lambda J_*^a(\sqrt h)[f']$ 在二阶范数有极限。它在单场空间的谱中就是 $iL(\sqrt h)$ 乘 $A_\lambda W^a(f)$。由 [时间极限](limit.md) 式 (5)，$L(\sqrt h)$ 在各固定动量包依概率收敛到 $\Omega$。因此上述二阶极限只能为 $i\Omega$ 乘该向量。特别地它确实属于二阶空间，证明了定义域的断言。几何求和及第一种差给出两个流在每个 $h\le\lambda$ 时到此极限的 $O_f(h^{1/25})$ 界。另外用 $h=\lambda$ 的普通范数还得到
\[
 \|\mathcal D A_\lambda W^a(f)\|_2\le C_f\lambda^{-1/2}.
 \tag{7}
\]

## 外推逆与去矩

对总积分一的一般三角核，用 [任意时间接触项](response.md) 的
$P(E)=\prod_{i=1}^{1024}(1-2^{-i}E)/(1-2^{-i})$
及其逆 $\sum_{j\ge0}b_j E^j$，$E$ 将空间长度加倍。使用同一固定 $A_\lambda$。作用 $P(E)$ 后的核在最大长度 $2^{1024}h$ 满足全部消去矩，故上述估计在 $h\le c_0\lambda$ 上有效，$c_0$ 是固定二进小常数。对逆级数的这一段只需 $\sum |b_j|2^{j/25}<\infty$。对其余 $2^j h>c_0\lambda$ 的尾项，用 $|b_j|\le C2^{-0.9j}$、(7) 及普通二阶范数，总代价至多
\[
 C_f\sum_{2^j h>c_0\lambda}
         2^{-0.9j}\big((2^j h)^{-1/2}+\lambda^{-1/2}\big)
 \le C'_f \lambda^{-1/2}(h/\lambda)^{0.9}.
\]
当 $h\le C\lambda^2$ 时为 $O_f(h^{0.2})$。求逆合法，因为固定起始尺度及平均后，全部正向位移的误差向量有一致有限界。最后在 [任意时间接触项](response.md) 式 (5) 中取 $M$ 为足够大的固定二进整数，$h=Ml$，其普通二阶误差 $O_f(\sqrt l)$ 仍可吸收。这就证明 (4)。

## 只用静态变量的算子核

取 $f$ 为实 Schwartz 函数，$a$ 为任一颜色，$B$ 为下面的任意有限有符号位移词，
\[
 T_x,\qquad D_{j2^{-n}(\pm1+i)},\qquad
        n\ge1,\quad 2\le j\le1026,\quad j\text{ 为整数}.
\]
令 $\mathscr X$ 为这些实向量的集合，
\[
 B A_\lambda W^a(f)\qquad(\lambda=2^{-k},\ k\ge0).
\]
静态平均 (1) 中的位移也按定义使用，不要求在词 $B$ 的标签表内。定义 $\mathscr A$ 为常数和
$\Psi(X_1,\ldots,X_m)$ 的复线性张成，其中 $X_i\in\mathscr X$，$\Psi$ 取光滑有界且一阶导数有界的函数。则
\[
 \boxed{\displaystyle
 \mathscr A\text{ 是 }\mathcal D\text{ 的算子核},\qquad
 \mathcal D\Psi(X_1,\ldots,X_m)
   =\sum_i (\partial_i\Psi)(X_1,\ldots,X_m)\,\mathcal D X_i .}
 \tag{8}
\]
每个 $\mathcal D X_i$ 都由 (4) 逐项再施 $B$ 得到，即可用带明确误差的静态二重积分平均求得。这里的算子核是指在 $\|X\|_2+\|\mathcal D X\|_2$ 下稠密于整个定义域。

先证明链式法则。把 $\mathcal T_t$ 移进 $\Psi$，用两端之间的平均微分。各输入差商在二阶范数收敛，平均微分有界且依概率收敛，因此乘积在二阶范数收敛。这也说明若各输入在图范数收敛，同一固定的 $\Psi$ 输出也在图范数收敛。

记 $\mathscr C$ 为 $\mathscr A$ 的图闭包。按 (2) 和白噪声生成性，它在普通二阶空间稠密。对每个 $X\in\mathscr X$，$\mathcal T_t X$ 在图范数下可由 $\mathscr X$ 的实线性组合逼近。确实在 $X$ 的有限联合谱乘以 $1+\Omega^2$ 的测度下，$e^{it\Omega}$ 是上述静态位移词坐标的可测函数，由 [对称选择](selection.md) 的 $h(E)$ 表示可知。这个测度有限由 (4) 保证，且在 $p_0$ 非零处对单场联合谱绝对连续。位移词的复线性组合在该加权测度的相应坐标空间中稠密，由有限维 Fourier 唯一性及柱函数逼近即可。因此有图范数逼近，取实部保持收敛，因为 $\mathcal D$ 与复共轭交换。这里 $B$ 的逆允许把 $X$ 本身已含的位移并入词中。

再用链式法则的图连续性，就得到 $\mathcal T_t\mathscr A\subset\mathscr C$，因为各实线性组合可以在 $\Psi$ 内部形成。由图等距性知 $\mathscr C$ 对整个群不变。对任一光滑紧支时间核 $\psi$，算子 $\int\psi(t)\mathcal T_tdt$ 把普通二阶空间连续送进图空间，导数用 $-\psi'$。先在普通二阶空间用 $\mathscr C$ 逼近，再用图不变性及闭性，得此时间平均的整个像都在 $\mathscr C$。最后以时间近似恒等核作用在任一图向量上，就在图范数下恢复原向量。故 $\mathscr C=\operatorname{Dom}\mathcal D$。证明中用时间群验证稠密性，(8) 的测试集合及其上的作用只用静态位移给定。
