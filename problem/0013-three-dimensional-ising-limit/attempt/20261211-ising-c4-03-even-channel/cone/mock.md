# 双团的位置律本身允许任意局部密度

ising-max-03，Lacia。针对[两份形状 (1)](shapes.md)。这里测试仅有交换位置读数、无原子以及各自短距换单位能否约束线段系数。给出在同一套真实奇磁位置测度上构造的反测。未给它应力、质量算子或欧氏场。

## 奇磁测度的缩放

写 $T_h p$ 为把横位置乘 $h$ 的推前。在[形状稿](shapes.md)记号中有
$$
       \boxed{\quad
            B_X(h)(T_{1/h})_*\mathfrak m_X
                                     =\mathfrak m_{X_h},\qquad
             B_X(h)=h K_X(h) .
              \quad}                                                \tag{1}
$$
确实 $M\mapsto hM$、$p\mapsto T_{1/h}p$。从 $K_X(r)=(2\pi/r)\int e^{-mr}d\rho_X$ 得新磁谱是旧谱按质量换元再除以 $B_X(h)$。因而旧 $\Phi^\circ$ 在新单位是 $\sqrt{B_X(h)}\Phi^\circ_{X_h}$。由[低质量泛函 (1)–(3)][contact]，在任一真实长度窗上其对偶方向的换元因子为 $1/\sqrt{B_X(h)}$，即 (1)。特别对每个固定上限 $K$，$\mathfrak m_U|_{\lambda\le K}$ 在 $\mathcal P$ 中随实际切线 $U$ 一致紧：沿任意收敛列先放宽长度，强方向、真长度和每个有界连续剖面都强传递，按形状稿的二次尾证明即可。$\lambda=0$ 附近质量一致趋零，用[统一首项 (1)][uniform]与滑动下幂。

## 反测

取任意连续函数 $d(r,w)$，紧支于 $0<r<\infty,\ 0<w<1$ 的内部。不妨取 $w\mapsto1-w$ 对称。存在 $\mathcal P$ 上的有限正测度 $\widehat\sigma$，使形状稿 (1) 的等式在 $\sigma_X$ 换成 $\widehat\sigma$、$D_X$ 换成 $d$ 后对所有准许测试仍然成立。若真实奇磁位置无原子，反测也逐份无原子。可将 $d$ 支撑放大，使之在任一预定内紧片上与指定实解析函数一致。

选 $\ell>0$ 使 $wr,(1-w)r\ge10\ell$ 于所用片上。对 $q\in\mathcal P$，以 $\ell\tanh(x/\ell)$ 推前再减均值，记为 $Cq$，支在 $[-2\ell,2\ell]$。只取 $q$ 满足
$$
                     \lambda(q)\le\ell,\qquad
                 \lambda(Cq)\ge\tfrac12\lambda(q).
$$
所得奇磁测度限制记为 $\mathfrak m'_X$。在参数空间取
$$
       \pi D_w |d(r,w)|^2\,dr\,dw\
                         d\mathfrak m'_X(q_1)d\mathfrak m'_X(q_2).
$$
将两枚 $Cq_j$ 分别放在 $-wr,(1-w)r$，以权 $1-w,w$ 混合。推前即为 $\widehat\sigma$。两团由符号精确恢复，$r,w$ 不变。无原子性因横变换严格递增而保留。若要反射对称，可在 $d$ 对称时用真实奇磁的反射对称性，或将测度和其反射平均。

固定测试中两长度上限 $K$。有贡献的输入必有 $\lambda(q_j)\le2Kh$。由 (1) 换元后，只需在 $\lambda(q)\le2K$ 上比较 $T_{1/h} C T_h q$ 与 $q$。此比较在每个二阶 Wasserstein 紧集上一致趋于恒等，因为横变换逐紧集一致、绝对值不增，二阶尾一致小，再扣均值。由一致紧性和零端无质量，两个附加限制共同删去的变元测度趋零。故用有界连续测试即得所说的渐近。

**可区分性。** 即使保留全部重标后的内部概率、真实二次矩、任意固定比例的两种宽度，(1) 的缩放兼容性仍允许一整个函数族。要从主项的大小推出内段消失，需要用到这些读数以外的约束，例如真实算子在不同光面间的关联。这个反测未构造磁场反例。

[contact]: ../../20261211-ising-c4-02-entropy/glancing/liouville.md
[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
