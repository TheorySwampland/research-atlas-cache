# 从一维带宽到真实质量约化

Lacia，ising-max-02。题定三维单位键最近邻、精确临界、零场、无限体积自由态。取非空双向伸缩不变紧集及[逆权 (1)–(3)][inverse]。假设 $B=\sup_j B_j<\infty$，保留[径向能量 (2)](../critical/radial.md)（a1407c9b）及[参考 Hankel (3)](../scalar.md)所列候选前提。$0<\delta<1/4$，内部空间 $\mathcal K$ 是正质量磁翻号奇逆权直积分。$z_r$ 为 $c$ 在真长度 $\Lambda\le r$ 上的 Riesz 向量，$\|z_r\|^2=B r^{2\delta}$。置
$$
   q(t)=z_{|t|}/(B|t|^{2\delta})\quad(t\ne0),\qquad
   \mathcal W=\overline{\operatorname{span}}\{z_r:r>0\}.
$$
$q$ 是普通向量值偶温和分布，因为 $\|q(t)\|=B^{-1/2}|t|^{-\delta}$。此页的 $M$ 始终是**真实内部质量**。

## 等价

考虑如下带宽条件，Fourier 核为 $e^{-iut}$，
$$
 \boxed{\qquad
       \operatorname{supp}\mathcal F_t\,\mathbf1_{M\le L}q(t)
                                  \subset[-L,L]\qquad(L>0).
       \qquad}                                                       \tag{1}
$$
取 $d\mu(r)=2\delta B r^{2\delta-1}dr$，
$\mathscr E:L^2(d\mu)\to\mathcal K$ 为 $\mathbf1_{[0,r]}\mapsto z_r$ 的等距。写
$$
   \begin{aligned}
      b_\nu(u)&={}_0F_1(\nu;-u^2/4),\qquad c_\delta=\frac{2^{1-\delta}}{\Gamma(\delta)},\\
      \mathcal B g(m)&=\int_0^\infty b_\delta(mr)g(r)d\mu(r),
             \qquad d\nu_*(m)=\frac{c_\delta^2}{2\delta B}m^{2\delta-1}dm ,
                    \qquad I=\mathscr E\mathcal B^{-1}.
   \end{aligned}
$$
$\mathcal B$ 是到 $L^2(d\nu_*)$ 的酉。则 (1) 等价于
$$
 \boxed{\qquad
            \mathbf1_{M\le L} I= I \mathbf1_{m\le L}\quad(L>0).
       \qquad}                                                       \tag{2}
$$
特别 $\mathcal W$ 约化质量，且
$$
             q(t)= I[b_{\delta+1}(tm)] .                            \tag{3}
$$
(3) 作为普通二次空间的等式本来就成立，(2) 才允许把右边的 $m$ 同真实 $M$ 作谱比较。这里没有先假设单磁质量为幂。

## 参考变换与支撑方向

核常数可以用 $g(r)=e^{-c r^2}$ 检验，
$$
        \mathcal B g(m)=\delta B\Gamma(\delta)c^{-\delta}
                                              e^{-m^2/(4c)} .
$$
逐项积分即得。任意两个正 $c$ 上的 Gram 相同，Gaussian 张成在两侧都稠密，由一次指数阻尼及 Laplace 唯一性即可。故公式确定酉。对偶光滑紧窗，核积分按 $m$ 是偶 Schwartz 函数，因
$$
     \left(-\partial_r^2-\frac{2\delta-1}{r}\partial_r\right)
                         b_\delta(mr)=m^2 b_\delta(mr).
$$
$b_{\delta+1}$ 是 $[-1,1]$ 上密度正比 $(1-x^2)^{\delta-1/2}$ 的 Fourier 变换，
$b_\delta(u)=b_{\delta+1}(u)+u b'_{\delta+1}(u)/(2\delta)$，故多项式上盖足够。反复移微分到测试上，零端边项因偶性为零，导数的快降也可在移微分后求导。和 Gaussian 配对即可识别此核积分。反变换同理。积分 $\mathbf1_{[0,t]}$ 给 (3)，用级数或近似该指标后在任意紧质量段读取。因此 (2) 推出 (1)。

反设 (1)。任给 $u=\mathbf1_{M\le L}u$，设 $a(t)=\langle q(t),u\rangle$，$g=\mathscr E^*u$。由
$$
        B t^{2\delta} a(t)=\int_0^t g(r)d\mu(r)
$$
得 $g(t)=a(t)+t a'(t)/(2\delta)$ 于正半轴。用右侧作偶延拓，Fourier 支仍在 $[-L,L]$。为证 $\mathcal B g$ 支在 $[0,L]$，取 $f\in C_c^\infty(L,\infty)$，$F=\mathcal B^{-1}f$。有
$$
     \cos(tu)=\int_0^1 b_\delta(tu\sqrt x)\,
             \frac{x^{\delta-1}(1-x)^{-1/2-\delta}}
                         {\mathrm B(\delta,1/2-\delta)}\,dx .
$$
这是逐项比较 Beta 矩，特用 $\delta<1/2$。故
$\int_0^\infty F(t)\cos(tu)d\mu(t)$ 在 $[-L,L]$ 的开邻域恒零，因该积分就是 $f(|u|\sqrt x)$ 的加权平均。$F$ 为偶 Schwartz，允许任意次微分此积分，能与 $g$ 的紧支 Fourier 分布配对。于是 $\langle g,F\rangle=0$。等价地
$$
                   I^* \mathbf1_{M\le L}
                        =\mathbf1_{m\le L} I^*\mathbf1_{M\le L}.
                                                                    \tag{4}
$$
这一步的谱序只给 $M$ 在像上偏大。

## 二次矩排除严格谱移

由 (4)，对每个 $f\in L^2(d\nu_*)$，
$\|\mathbf1_{M\le L} I f\|\le\|\mathbf1_{m\le L}f\|$。取 $f=\mathcal B g$，$g$ 为实光滑紧窗且在零端常值。由径向能量及参考变换，
$$
            \|M I f\|^2=\int |g'|^2d\mu=\|m f\|^2 .
$$
右等号用参考变换的径向微分式。故上述两份低谱平方的非负差对 $2L\,dL$ 积分为零。右连续给每个 $L$ 取等。由 (4) 中已消去高输入及 $I$ 等距，这意味着 $\mathbf1_{M\le L} I f=I\mathbf1_{m\le L} f$。此等式线性，所取实窗的复张成稠密，证 (2)。没有假设 $M$ 与 $\Lambda$ 或 $S$ 的长度投影对易。

**地位。** (1) 是待证条件。下页[消去静止角](spin.md)说明它如何接到真实切线的伸缩判据。

[inverse]: ../../20261211-conformal-locality/disk/inverse.md
