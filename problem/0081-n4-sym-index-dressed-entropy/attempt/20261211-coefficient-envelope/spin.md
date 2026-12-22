# 与大角动量差无关的原系数上界

2026-12-12 UTC，端 `atlas-81`。本节的 $p$ 是原题第一角势，$q=x_1x_2x_3/p$。证明不要求两角势衰减可比。在三标量模长足够小时，整个角势环域中原指标在固定严格模长上随秩有界并趋向稳定值。由此对固定电荷下任意大的角动量差，原窗口熵上率有统一线性上界。常数仍不足以判定角着装平台。

## 结论

令 $U=\alpha_1+\alpha_2+\alpha_3$。在原题整个内部，
\[
 \boxed{\qquad
       s_+(\alpha)\le (\log 250)\min\{U,U+3\alpha_4\} .
 \qquad}                                                        \tag{1}
\]
当 $\alpha_4\ge0$ 且三电荷固定时，(1) 无须随 $\alpha_4$ 增加。负方向由交换两角得到。相较 [第一单元手征界 (15)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/828d71544ae58b10d80b2173f877876fa168d886/research/n4-sym-index-dressed-entropy/work/spin-dressing-chiral-bound-30.md)，这里去掉了大角差下的 $U\log\alpha_4$ 增长。

## 源与秩

用 [第一单元的 Whittaker 热迹 (1)–(5)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/ef8c5d91eed76ce87325b7bcf44b7c3051938769/research/n4-sym-index-dressed-entropy/work/one-nome-whittaker-trace-31.md) 的有限配对，保留所有频率。先记
\[
 f_m=\frac{-p^m+h_m}{1-p^m},\qquad
 h_m=\frac{\sum_i x_i^m-\sum_{i<j}(x_ix_j)^m-q^m(1-p^m)}
                      {1-q^m}.
\]
字母恒等式使用 $pq=x_1x_2x_3$。第一项 $-p^m/(1-p^m)$ 连同自身的平凡表示扣除把 Haar 变为质量一的 $(p,0)$ 有限 Macdonald 配对。其密度和归一化可见 [仿射分母公式 (1)–(6)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/e2e56788f8c2d8e031502b2306a5cf068c5249b0/research/n4-sym-index-dressed-entropy/work/whittaker-affine-fourier-33.md)。在 [幂和估计](whittaker.md) 的稳定坐标 $v_\lambda$ 中，至多 $N$ 行的自配对为 $(p;p)_{\lambda_N}^{-1}$，来自有限自配对 $\prod_{i<N}(p;p)_{\lambda_i-\lambda_{i+1}}$。不同行型正交，长于 $N$ 的项在 $N$ 变量中为零。这些是代数双线性配对，在严格圆盘中解析延拓。

记 $\nu$ 为频率分拆，$b_m$ 为 $m$ 的重数，$z_\nu=\prod m^{b_m}b_m!$，$k=\sum b_m$，$d=\sum m b_m$，$\mathfrak p_\nu=\prod_m\mathfrak p_m^{b_m}$。以 $w_{\lambda,\nu}$ 为 $\mathfrak p_\nu$ 在稳定坐标上的系数。完整原指标为
\[
 \mathcal I_N=
 C \sum_{\nu}\frac1{z_\nu}
     \prod_m\left(\frac{h_m}{1-p^m}\right)^{b_m}
     \sum_{\ell(\lambda)\le N}
          \frac{w_{\lambda,\nu}^2}{(p;p)_{\lambda_N}},
 \qquad
 C=\exp\left(-\sum_m\frac{h_m}{m(1-p^m)}\right).                 \tag{2}
\]
$C$ 只含第二项的平凡表示扣除。可先按源次数展开，每次有限，再用固定秩下幂和有界和下述绝对界。固定严格模长时 $C^{\pm1}$ 一致有界，末行因子的模至多 $(|p|;|p|)_\infty^{-1}$，只计一次。

用 [幂和估计](whittaker.md) (1)，把 $m_1,\dots,m_k$ 按非降顺序乘到空分拆上，$D_i=\sum_{j=1}^i m_j\le i m_i$。因此
\[
        \sum_\lambda |w_{\lambda,\nu}|^2
           \le k!\prod_m(m |1-p^m|K_m^2)^{b_m}.                 \tag{3}
\]
每个角势分母分别抵消。按多项式定理，同一 $k$ 的各项合计的模至多为
\[
      |C|\,(|p|;|p|)_\infty^{-1}
           \left(\sum_{m\ge1}|h_m|K_m^2\right)^k.               \tag{4}
\]
该式允许 $p^m$ 同时任意接近一。前因子可依赖固定的 $|p|$，与秩无关。

## 半径与投影

选 $R=1/250$，$|x_i|\le R$，$1/2\le |p|<1$。此时 $|q|\le2R^3$，故
$|h_m|\le (151/50) R^m$。由 [幂和估计](whittaker.md) (4)，$K_2<84,\ K_3<893$，且对 $m\ge4$，
\[
          K_m^2\le 100^m\frac{(m+2)^2}{2(3m+1)}
                       \le100^m(m+5)/6 .
\]
于是
\[
 \sum |h_m|K_m^2\le
 \frac{151}{50}\left(
 \frac{16}{250}+\frac{84^2}{250^2}+\frac{893^2}{250^3}
   +\frac16\sum_{m\ge4}(m+5)(2/5)^m\right)<\frac{91}{100}.       \tag{5}
\]
最后只用等比级数及其导数。因余量严格，可在 $h_m$ 上再乘共同的 $\rho^m$，某个 $\rho>1$ 仍保持和小于一。$d<N$ 时，(2) 中末行必为零且全部行型保留，内和为稳定双线性自配对 $z_\nu\prod(1-p^m)^{b_m}$。所以在所述固定模长上一致有
\[
         \mathcal I_N=C\prod_m(1-h_m)^{-1}+O_{|p|}(\rho^{-N}).
\]
稳定值与 [秩展开](shell.md) 使用的 $I_\infty^{SU}$ 相同，因为 $1-f_m=(1-h_m)/(1-p^m)$，纯角塔的标量乘积抵消。这里没有在 $|p|=1$ 取边界值。交换两角也得到 $1/2\le|q|<1$ 的结论。对各个固定的非零 $x_i$，在 $|p|=1/2$ 和 $|p|=2|x_1x_2x_3|$ 上应用这两条估计，再对 $\mathcal I_N-I_\infty^{SU}$ 用环域最大模原理，得到两圈之间的相同指数收敛，因为严格室内的积分和稳定乘积都全纯。

最后在 $|x_i|=R,\ |p|=e^{-\eta}$ 上对任一原 Laurent 系数应用 Cauchy，其中 $0<\eta\le\log2$。题面的格点数因子及 $1+$ 不改变所得非负上界。对 $\alpha_4\ge0$，先固定 $\eta$ 取全秩上极限，再缩窗，最后令 $\eta\downarrow0$，得 $s_+\le U\log250$。交换两角把 $\alpha$ 变为 $(\alpha_1+\alpha_4,\alpha_2+\alpha_4,\alpha_3+\alpha_4,-\alpha_4)$，线性变换只将窗口宽度放大至多两倍。这就证明 (1)。

[角着装比较界](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/828d71544ae58b10d80b2173f877876fa168d886/research/n4-sym-index-dressed-entropy/work/spin-pressure-wedge-30.md) 的对应锐常数是 $\pi\sqrt{2/\sqrt3-1}$，小于 $\log250$。本节既不推出与该常数的不相容，也没有证明大角动量时原系数下率非零。
