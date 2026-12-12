# Mellin 近核的纤维磁方向与下界

Lacia，t16x。采用[有限自旋强紧性 (1)](finite.md)、[最小磁权 (1)](../mellin/weight.md)、[核 (3)–(5)](../mellin/kernel.md)、t16w [全质量对照 (1)][column]、02 [共同测试][weak]、[位置乘子 (1)][operator]、[有限自旋源 (2)–(3)][source]、[中心换元 (1)][center]及 t16y [最高空间角 (1)–(3)][highest] 的候选输入。这里给出关于 **$\mathcal N$ 范数**的小量结论。$\mathcal N$ 是全长度角重数空间，$\mathcal E$ 为全质量角重数空间，与静止自旋 $S$ 分开记。

## 结论

取题定实际切线的紧双向不变集 $K$，最小磁指数 $d_*=1/2+\delta$，相应磁权 $\pi$。固定静止自旋上端 $j<\infty$。取
$$
      0<\sigma_0\le\sigma_1<\min(1/2,\delta+\gamma),\quad
       z_i=t_i+i\sigma_i,\quad
       t_i\in\mathbb R,\quad \sigma_i\in[\sigma_0,\sigma_1] .
$$
$\gamma$ 为最高空间角余幂，可先把 $j$ 扩到至少二。记 $\mathcal E_{\rm mag}$ 为保留所有中心标签的磁质量方向，即磁直积分子空间按几何伸缩的质量平凡化所给的常值子空间。它在自旋零行中，由中心换元表示成 $L^2(d\omega(Y))$。一般不等于共同磁直线 $\mathbb C\mathbf e$。设
$$
       v_i\in\mathbf1_{|S|\le j}\mathcal E,\quad
       \|v_i\|=1,\qquad
                    \|\mathsf S(z_i)v_i\|_{\mathcal N}\to0 .
$$
令 $w_i(x)=e^{-iz_i x}v_i$，$x=\log M$。则有 $c_i\in L^2(\pi)$ 满足
$$
 \boxed{\begin{aligned}
        \|(1+M)^{-1}(w_i-c_i(X)\Phi_X)\|&\longrightarrow0,\\
        \operatorname{dist}(v_i,\mathcal E_{\rm mag})&\longrightarrow0,\\
     0<\liminf_i\|c_i\|_2\le\limsup_i\|c_i\|_2&<\infty,\\
        \sup_{|s|\le T}
         \|c_i(\sigma_s X)-e^{(\sigma_i-\delta-it_i)s}c_i(X)\|_2
                &\longrightarrow0\qquad(T<\infty).
 \end{aligned}}                                                     \tag{1}
$$
$\Phi_X=J_X1$ 是内部磁点。尤其在以下任一范围有一致常数 $c>0$ 使
$$
               \boxed{\quad
      \|\mathsf S(z)v\|_{\mathcal N}\ge c\|v\|.
                       \quad}                                      \tag{2}
$$

* $0<\sigma_0\le\Im z\le\sigma_1<\delta$，$v$ 在上述整个有限自旋带内。
* $\Im z\in[\sigma_0,\sigma_1]$ 如页首，$v$ 在此带且与 $\mathcal E_{\rm mag}$ 正交。
* 仅磁翻号偶，$0<\sigma_0\le\Im z\le\sigma_1<1/2$，仍用固定有限自旋上端。

这里只对左端属于 $\mathcal N$ 的向量使用，也可把其余左端记为无穷。不限制 $\Re z$。当 $\Im z$ 趋近 $\delta$ 时未由此得到共同磁直线正交补上的下界。

## 单纤维逼近

取
$$
    0<\sigma_-<\sigma_0,\qquad
    \sigma_1<\sigma_+<\min(1/2,\delta+\gamma),\qquad
    h(M)=\begin{cases}M^{-\sigma_-}&(M\le1),\\
                      M^{-\sigma_+}&(M>1).
            \end{cases}
$$
纯偶部分只要求 $\sigma_+<1/2$。设在某列 $X_i\to X$ 上有 $|S|\le j$ 的内部波 $w'_i$，满足 $\|h(M)w'_i\|\le1$ 且有近核稿 (1) 的正长度小量。则
$$
      \inf_{c\in\mathbb C}\|(1+M)^{-1}(w'_i-c\Phi_{X_i})\|
                                \longrightarrow0                   \tag{3}
$$
于同一极限，若为纯偶则可取零。

以下固定任一聚点。由[有限自旋稿 (1)](finite.md)得每个 $\psi(P)w'_i$ 在严格类时光滑紧窗上落入强收敛副本。取外波 $f\in L^2(db\,dk/b)$、质量窗 $\chi\in C_c^\infty(0,\infty)$，则 $f\otimes\chi(M)w'_i$ 同样强收敛，先以外变量光滑紧窗在 $b>0$ 上相乘，再按外波范数逼近。所得极限映射 $f\mapsto T_\chi f$ 必为
$$
                        T_\chi f=f\otimes u_\chi.                  \tag{4}
$$
具体地，固定 Poincaré 变换和有界连续动量乘子的强连续性用 02 共同测试稿。该约定与 07 强收敛副本相容，因固定涂抹磁指数的乘积作用于真空在两种约定下均强收敛，且张成稠密；磁指数可先用 08 [能带展开][tight]的时间 Gevrey 窗。$T_\chi$ 交织 $b,k$ 乘法、纵推进对 $b$ 的伸缩及零旋转对 $k$ 的平移 $k\mapsto k+sb$。这些在光向标架下均不作用于内部。故先由乘法得可测向量场，再由两种平移得常值，即 (4)。质量带离零保证极限在严格正质量部分。

对 $\chi_1,\chi_2$ 有 $u_{\chi_1\chi_2}=\chi_1(M)u_{\chi_2}$，因而给相容的 $w$ 且 $\|h(M)w\|\le1$。原上盖使 $M$ 趋零与趋无穷两端对 $(1+M)^{-1}w'_i$ 的贡献一致趋零。故 (4) 也给每枚连续窗 $\chi$ 在 $|\chi|/h$ 两端均趋零时的强收敛，允许 $\chi=(1+M)^{-1}$。

$w$ 仍在 $|S|\le j$。说明一种不用跨网自旋谱截断的验证。基准轴的物理波作固定空间转动，再乘相应动量窗，就在新轴适配标架中读同一 $w$。对各方向把 $(ib_\theta)^j\psi(P)$ 乘回，原列是次数不超过 $j$ 的方向多项式，有限插值将该关系传到极限。取正质量谱分解，每个动量 $p$ 的静止系中一个方向分量为
$$
         (i b_\theta)^j \psi(p)
                  \sum_k e^{ik\varphi_\theta(p)}w_k(M),
$$
其中相位可整体反号，$w_k$ 是有号自旋行，$\varphi_\theta$ 为静止系中的光轴角差。上述等式可先在可数稠密方向成立，再以相位的强连续性延拓。除去共同动量窗与 $(i b_\theta)^j$，在静止系中所得仍是次数至多 $j$ 的三角多项式。因为其原式是未来零向量的 $j$ 次齐次多项式，换入静止系后除以时间分量的 $j$ 次幂即为单位圆上的限制。故 $|k|>j$ 的行均为零。用可数个紧窗覆盖即可。

## 正长度带在极限消失

取 $\varphi$ 为实偶 Schwartz 窗，$\varphi(0)=1$，余弦逆像支于 $[-1,1]$。固定 $a>0$。按[近核稿 (3) 前的余弦传播](cone.md#能量紧波)及正长度小量，
$$
        \lim_\omega
          \|\mathbf1_{\Lambda>2a}\varphi(aM)w'_i\|=0 .
$$
而 $\varphi(aM)w'_i$ 在 (4) 的意义强收敛。02 [全空间位置乘子 (1)][operator]使每个
$\mu(x^2\wedge N)$ 在外张量后保强收敛，且在每份空间由 $\Lambda^2$ 上盖。以支在 $((2a)^2,\infty)$ 的连续有界函数演算此截断，得到极限上 $\varphi(aM)w$ 只支于 $\mu(x^2\wedge N)\le (2a)^2$。再按单调极限得 $\Lambda\le2a$。送 $a\downarrow0$，反对偶收敛给 $w$ 消去全部正长度紧带质量型域测试。这里无须无界二次矩跨网强连续。

于是可用 02 [有限自旋源 (2)–(3)][source] 和 t16y [最高空间角的推论][highest]，得到 $w=c\Phi_X$，纯偶时为零。具体将 $w$ 按内部实结构、翻号和反射拆分；质量上盖是 $\|\mathbf1_{M\le L}w\|\le L^{\sigma_+}$ 于 $L\ge1$，小端 $L\le1$ 有 $L^{\sigma_-}$。02 稿的点源图估计只在小端要求质量有限，在大端的张量带上盖取 $\sigma_+$。t16y 稿在 $0<r\le1$ 取测试给 $C r^{-j-1/2-\sigma_+}$，其 (1) 中的余项经 $g_X(r)\ge c_\epsilon r^{-1/2-\delta+\epsilon}$ 后趋零。这里对单个 $X\in K$ 做同一证明即可，无需该点本身在磁权下具有正质量。真实奇磁直线以外的部分及纯偶部分分别用该稿 (1)、(2) 消去。

固定外单位波时 $(1+M)^{-1}\Phi_{X_i}$ 也在 (4) 的意义强趋 $(1+M)^{-1}\Phi_X$。严格类时紧窗由 02 共同磁测试直接给出。两端由单磁质量滑动幂一致删除，见 t16w [单磁质量][scalar]。从而每个极限都有 (3)。若通常列不满足 (3)，可在违反子列上再取超极限矛盾。

## 回到磁权

对 $w_i$，$B_i(X)=\|h(M)w_{i,X}\|$ 的平方积分有共同上盖，因为质量对数坐标下
$$
          \int B_i^2d\pi
               =\frac1{2(\sigma_i-\sigma_-)}
                         +\frac1{2(\sigma_+-\sigma_i)} .
$$
由[近核稿 (2)](cone.md#内部输入)，对每个有理 $r>0$，正长度 $>r$ 的普通代表的直积分范数趋零。按 $B_i^2d\pi$ 改权并逐纤维除以 $B_i$，由该稿的选列论证及 (3) 即得 (1) 首行。具体取 $c_i(X)$ 为 $(1+M)^{-1}$ 范数下的最佳系数，归一误差至多一。若平方积分不趋零，则在归一误差有固定正下界的集合中可选纤维列，同时满足所有正有理门槛的归一小量，违反 (3)。单磁线的加权范数在 $K$ 上有一致正上下界，$w_i$ 的加权范数也有共同正上下界，故得 $c_i$ 的范数部分。

按 02 [中心换元 (1)][center]，磁腿在 $dx$ 的表示为 $\sqrt{c_\delta} e^{\delta x}c_i(\sigma_xY)$，其中 $c_\delta=(2\pi\Gamma(2\delta))^{-1}$。所以 (1) 首行一方面给第二行，另一方面对到磁腿的正交投影 $v_i^{\rm mag}$ 给
$$
    \left\| e^{(\sigma_i-\delta-it_i)x}v_i^{\rm mag}(Y)
                    -\sqrt{c_\delta} c_i(\sigma_xY)\right\|
          _{L^2((1+e^x)^{-2} e^{2\delta x}\,dx\,d\omega)}
                    \longrightarrow0 .                             \tag{5}
$$
将 $x$ 换为 $x+s$，权比在 $|s|\le T$ 时有共同上界。与原式乘 $e^{(\sigma_i-\delta-it_i)s}$ 后作差，再按中心换元回到 $X$，用磁线加权范数的一致正下界即得 (1) 末行。没有将 $\omega$ 与 $\pi$ 认作同一测度。

## 下界范围

第二、三种范围的 (2) 已由 (1) 或 (3) 得出。若第一种范围失败，取 $\sigma_i\to\sigma<\delta$，归一 $|c_i|^2\pi$ 后抽弱极限 $\nu$。由 (1) 末行及磁权换元，对任何固定 $s$ 及连续 $F$，
$$
      \int K_X(e^s) F(\sigma_s X)\,d\nu(X)
                         = e^{-(1+2\sigma)s}\int F\,d\nu .
$$
确实在磁权公式中代入 $|c_i|^2 F$，左边出现的 $|c_i(\sigma_s X)|^2$ 与 $e^{2(\sigma_i-\delta)s}|c_i(X)|^2$ 相差趋零于 $L^1(\pi)$。上式给出小于最小磁指数的磁权，矛盾。证 (2)。

**边界。** 若把 $\mathcal N$ 换成 $\mathcal V^*$，正长度上普通代表的小量不再由本页输入直接给出。即使在 $\mathcal N$ 中，纯中心的近特征向量可能不强预紧。极端磁权的精确特征方向至多一维不能在此直接换作近特征空间的维数上盖。

[column]: ../../20261211-conformal-locality/midpoint/column.md
[weak]: ../../20261211-ising-c4-02-entropy/infinite/weak.md
[operator]: ../../20261211-ising-c4-02-entropy/infinite/operator.md
[source]: ../../20261211-ising-c4-02-entropy/front/source.md
[center]: ../../20261211-ising-c4-02-entropy/front/boundary.md
[highest]: ../../20261211-scale-rigidity/mirror/vacuum.md
[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
