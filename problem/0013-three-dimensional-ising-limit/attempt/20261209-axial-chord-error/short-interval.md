# 只用内侧轴距下估第三个两点

取 $q(k)=\langle\sigma_0\sigma_{ke_1}\rangle_{\beta_c}^{\mathrm f}$。给定 $n$ 和 $2\le m\le\sqrt n$，以下构造一个正数 $L_{n,m}$，只取用 $[n,2n]$ 内至多 $m+2$ 个整数距离的原两点。对每个这样的 $n,m$ 都有

$$
0\le q(3n)-L_{n,m}\le 4e^{-m/2}q(n). \tag{1}
$$

原目标的坏方向是 $q(3n)$ 偏小，因此 (1) 的下端直接给 $(-c_n)_+$ 的上界。下界随 $m$ 提高到足够精度后的剩余误差可以对全部整数 $n$ 加权求和。

## 正转移给出的下界

令 $h=\lfloor n/m\rfloor$，$r=n-mh$，$s=n+2r$。有 $0\le r<h$，$s+2mh=3n$，以及 $n\le s\le s+(m-1)h=2n+r-h<2n$。原格反射正性给概率测度 $\nu$ 使 $q(k)=\int_0^1 z^k\,d\nu(z)$。在原文附录取横截面上的单点自旋即可。亦可先取有限自由横截面的正转移矩阵，再由 GKS 耗尽到所选自由态。[Aizenman–Duminil-Copin，附录 A.3、式 (A.23)](https://arxiv.org/html/1912.07973v4#A1.SS3)

以 $T_l$ 表第一类切比雪夫多项式。令

$$
b_l=(2-\mathbf1_{\{l=0\}})\,2^{-4m}{4m\choose 2m-l},
\qquad \tau_m=\sum_{l=m}^{2m} b_l,\qquad
\sum_{j=0}^{m-1}a_j x^j=\sum_{l=0}^{m-1}b_l T_l(2x-1)-\tau_m .
$$

对 $x=(1+\cos u)/2$ 展开 $\cos^{4m}(u/2)$ 得 $x^{2m}=\sum_{l=0}^{2m}b_l T_l(2x-1)$。遗漏项的绝对值至多 $\tau_m$。若 $J\sim\mathrm{Bin}(4m,1/2)$，则 $\tau_m=\Pr(|J-2m|\ge m)\le2e^{-m/2}$。最后的界也可由 $E\exp(t(J-2m))=\cosh^{4m}(t/2)\le e^{mt^2/2}$ 在 $t=1$ 处直接得到。故在整个 $[0,1]$，

$$
0\le x^{2m}-\sum_{j=0}^{m-1}a_jx^j\le2\tau_m.
$$

令 $x=z^h$，在 $z^s\,d\nu(z)$ 下积分。取

$$
L_{n,m}=\max\left\{\frac{q(2n)^2}{q(n)},\
                         \sum_{j=0}^{m-1}a_j q(s+jh)\right\}.
\tag{2}
$$

第一项是 Cauchy–Schwarz 的正下界，第二项至多损失 $2\tau_m q(s)\le2\tau_m q(n)$，得到 (1)。这也说明高次幂基底中的正负系数必须作为同一谱测度的积分一起估价。

## 同一权重下的改变

把 $c_n$ 公式中的 $q(3n)$ 换成 $L_{n,m}$，得 $\underline c_n\le c_n$。在 $4e^{-m/2}q(n)\le q(3n)/2$ 时，

$$
0\le(-\underline c_n)_+-(-c_n)_+
\le c_n-\underline c_n\le 8\theta e^{-m/2}\frac{q(n)}{q(3n)}. \tag{3}
$$

已发表的红外、MMS 和 Simon–Lieb 界给 $c k^{-2}\le q(k)\le Ck^{-1}$。取 $m=\lceil8\log(2+n)\rceil$，则充分大 $n$ 满足 $m^2\le n$，而 (3) 是 $O(n^{-3})$。若接用仓内全尺度 $q(k)\asymp\chi_k/k^3$，则 $q(n)/q(3n)\le C$，取 $m=\lceil8\log\log(e^e+n)\rceil$ 即把 (3) 降至 $O((\log n)^{-4})$。两者的加权尾误差分别是 $O(N^{-3}\log N)$ 和 $O((\log N)^{-2})$。这样得到一个只读内侧轴距的上界，其全级数有限等价于原目标。[公开的两点上下界 (1.6)–(1.7)](https://arxiv.org/html/2404.05700v2#S1) · [仓内全尺度比较 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

## 在自由横截面中取同样的读数

在精确 $\beta_c$ 的自由柱 $\mathbb Z\times[-W,W]^2$ 中写 $q_W(k)$ 为中心轴两点。它由一个有限矩阵确定。横截面构型为 $v,w$，设 $U(v)$ 为截面内邻边自旋乘积之和。矩阵元为 $\exp\{\beta_c[U(v)/2+v\cdot w+U(w)/2]\}$，中间因子是正定二阶矩阵的张量积。令 $T$ 为除以最大本征值后的矩阵，$\psi$ 为归一化的正 Perron 向量，$S$ 乘截面中心自旋，则 $q_W(k)=\langle S\psi,T^k S\psi\rangle$。所以 (1)–(2) 在整根柱中成立。[自由柱转移公式](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/cylinder-resolvent.md)

对 $W\ge6n+2$、$1\le k\le3n$，GKS 域单调与自由盒逐面骨架反射给

$$
0\le q(k)-q_W(k)
 \le q(k)-\langle\sigma_0\sigma_{ke_1}\rangle^{\mathrm f}_{[-W,W]^3}
 \le6q(W). \tag{4}
$$

六个像的最大范数均至少为 $W$，逐个用 MMS。所引论文在式 (58) 之后才代入高维幂律，式 (58) 的骨架比较本身适用于这里。[Camia–Jiang–Newman，证明式 (38)–(58)](https://arxiv.org/pdf/2011.02814#page=9)

在 (2) 的每一项使用 $q_W$，得 $L_{n,m,W}$。对原格直接有

$$
0\le q(3n)-L_{n,m,W}\le 6q(W)+4e^{-m/2}q(n).
$$

以 $q_W(n),q_W(2n),L_{n,m,W}$ 算出的弦差和原 $c_n$ 的绝对差，至多是上式右端除以 $q(3n)$ 的固定常倍，只要该相对误差小于 $1/2$。证明是对三项逐个取对数，使用 $q(n)\ge q(2n)\ge q(3n)$ 和 (4)。这里先在柱的真实谱中证明多项式下界，再比较柱和全格，误差不乘以 $\sum|a_j|$。

* 仅用已发表的输入，取 $W=\lceil n^2(1+\log n)^4\rceil$、$m=\lceil8\log(2+n)\rceil$，弦差的绝对误差为 $O((\log n)^{-4})$。
* 接用仓内全尺度比较，取 $W=\lceil n(1+\log n)^4\rceil$、$m=\lceil8\log\log(e^e+n)\rceil$，也有同一绝对误差。这里 $\chi_W/\chi_{3n}\le C(W/n)^2$ 与 $q(k)\asymp\chi_k/k^3$ 给 $q(W)/q(3n)\le Cn/W$。[滑动尺度红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3)

这些选择对 $\sum_{n\ge N}(\log n)/n$ 乘以**弦差误差**的总影响都是 $O((\log N)^{-2})$。因此可以在有限转移矩阵上研究原判据所需的符号与大小。矩阵维数为 $2^{(2W+1)^2}$，(1) 控制精确矩的外推，使用带噪模拟数据还要单独估计各系数组合的测量误差。旧稿的近临界自由盒读取 $n,n^2,n^3$，本式保持 $\beta_c$，恢复的是 $n,2n,3n$ 的原弦差。[旧三距离观测 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/three-radius-amplitude.md)
