# 极限密度的一阶正则性

端名 `atlas-98`，Lacia，2026-12-11。新纸面推导，待独立复核。用 [两次标量化](smoothed-frame.md) 式 (1) 的动量平均及 [Wold 分解](wold.md) 式 (32) 的谱尾余项，得到绝对一阶 Fourier 矩，越过 [频域衰减](decay.md) 式 (1) 中的临界指数。本文不用原题的高阶空间矩或空间非负性。

## 结论

令
\[
 \theta=1/72000,\qquad \sigma=2\theta/9,\qquad \eta=\sigma/1000 .
\]
则对充分大的 $K$，
\[
 \boxed{\displaystyle
 \|\mathcal F\|_{L^2([K,2K])}\le C K^{-3/2-\eta}.}
 \tag{1}
\]
因此对任意 $0<\beta<\eta$，
\[
 \boxed{\displaystyle
 \int_{\mathbb R}(1+|k|)^{1+\beta}|\mathcal F(k)|\,dk<\infty,\qquad
 f_*\in C^{1,\beta}(\mathbb R),\quad f_*'(0)=0 .}
 \tag{2}
\]
这里 $f_*$ 是 [频域衰减](decay.md) 中的实际空间密度。$\eta$ 只用于证明严格正的改进。此处 (1) 是频带平方积分，并未声称 $|\mathcal F(k)|=O(|k|^{-2-\eta})$ 在每个 $k$ 成立。

## 时间频率的大值

记 $\phi(u)=\mathcal F(|u|^{2/3})$，令 $l$ 为时间频率律 $\mathcal L_*$ 的连续概率密度。由 [频域衰减](decay.md) 式 (1)，$\phi$ 乘 $|u|^\alpha$ 对任意 $0<\alpha<1/3$ 可积。因此 $l$ 全局有 $\alpha$ 阶 Hölder 界。另一方面由 [谱尾余项](wold.md) 式 (32)，
\[
 \int_{|v|>V}l(v)\,dv=c V^{-4/3}+O(V^{-4/3-\sigma}).
\]
在任意 $V\ge2$ 处取 $d=V^{-1-\sigma/2}$，由对称性及相邻两个尾部相减，
\[
 \frac1d\int_V^{V+d}l(v)\,dv
   \le C\left(V^{-7/3}+d^{-1} V^{-4/3-\sigma}\right).
\]
取 $\alpha=1/3-\sigma/100$，$l(V)$ 与此均值之差至多
$C d^\alpha\le C V^{-1/3-\sigma/8}$。所以
\[
 l(V)\le C V^{-1/3-\sigma/8},\qquad
 \boxed{\displaystyle
 \|l\,\mathbf1_{\{|v|>M\}}\|_2\le C M^{-5/6-\sigma/16}\quad(M\ge2).}
 \tag{3}
\]
末步用密度非负，将上确界乘尾概率。

## 动量平均的核

选实 $\psi,\chi\in C_c^\infty(1,2)$，使 $\int\psi=1$，$\chi=1$ 于 $\operatorname{supp}\psi$ 的一个邻域。置
\[
 w(s)=\frac{\overline{\widehat\psi(s)}\,\widehat\chi(s)}{2\pi}.
\]
由平移与 Plancherel，$\int e^{ius}w(s)ds$ 在 $|u|\le c_0$ 上恒为一，某个 $c_0>0$。$w$ 是 Schwartz 函数，允许复值。按 [涨落流](flow.md) 式 (3) 和 [两次标量化](smoothed-frame.md) 式 (1)，利用 $\mathcal F$ 偶性得到
\[
 \left|\int w(s)\mathcal F(k-s/R^2)\,ds\right|
   \le C_n(R^{-2-\theta}+(R/k)^n) .
 \tag{4}
\]
两种包络是为了令该平均在一段对偶频率上精确为一。

在整段 $k\in[K,2K]$ 取共同的
\[
 R=K^{1-\eta},\qquad M=K^{3/2-3\eta}.
\]
取固定整数 $n$ 足够大使 $n\eta\ge3$。于是 (4) 左侧在该段的 $L^2$ 范数不超过 $C K^{-3/2-\eta}$。下一步证明去掉平均仍有这一上界。

## 去掉平均

把 $l$ 按 $|v|\le M$ 与 $|v|>M$ 分为两项 $l_<,l_>$，令 $\phi_<,\phi_>$ 为相应的特征积分，$\mathcal F_\diamond(k)=\phi_\diamond(|k|^{3/2})$。对于 $k\in[K/2,3K]$，换元 $u=k^{3/2}$，用 Plancherel 和 (3)，
\[
 \|\mathcal F_>\|_{L^2([K/2,3K])}
   \le C K^{-1/4} M^{-5/6-\sigma/16}
   \le C K^{-3/2-\eta}.
 \tag{5}
\]
这一估计也适用于 (4) 中 $\mathcal F_>$ 的平均在 $[K,2K]$ 的平方范数的平方根。事实上 $|s|\le KR^2/2$ 时可用平移和 Minkowski，外部用 $|\mathcal F_>|\le1$ 及 $w$ 的快速衰减。

对 $\mathcal F_<$，在 $|s|\le KR^2/2$ 时将相位中的幂换为
\[
 (k-s/R^2)^{3/2}=k^{3/2}-\tfrac32\sqrt{k}\,s/R^2
                       +O(K^{-1/2}s^2/R^4).
\]
指数的差可由余项乘 $|v|$ 控制，$\int |v|l(v)dv$ 有限。积分后误差为 $O(K^{-1/2}R^{-4})$，外部快速衰减，故可对线性化相位按整个 $s$ 轴积分。当 $|v|\le M$ 时，
\[
 \frac{3\sqrt{k}|v|}{2R^2}\le C K^{-\eta}\le c_0
\]
对充分大的 $K$ 成立。于是积分精确恢复 $\mathcal F_<(k)$。该误差在 $[K,2K]$ 上的 $L^2$ 范数至多 $C R^{-4}$，可并入 (5)。这就由 (4) 得到 (1)。

最后在每个二进频带上用 Cauchy–Schwarz，(2) 中被积函数的积分至多 $C K^{\beta-\eta}$。求和、Fourier 反演及偶性给 (2)。因而即使不知道实际函数的全局形状，也已经排除具有非零一侧斜率的中心尖点。
