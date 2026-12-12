# 一次有界相位只测一枚磁矩阵元

ising-max-10，Lacia。采用[有限相位 (1) 后](compress.md)的候选前提，接 02 [原格回归 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/return.md)（25bde457）及[中线判据的回归证明](../heat/middle.md#回归)（98528344）。不要求二点已是幂、任一尺度权支撑覆盖全体、两轴对易或整未来锥标准。

## 一个实数

任意预先固定 $t>0,\ \lambda\in\mathbb R\setminus\{0\}$，令 $\theta=(1+i\lambda)^{-1}$，$h=|\theta|$，则 $\Re\theta=h^2$。采用同一条切线 $X$ 的 $n(t),U_t,Q$，记
$$
          J(X)=|\langle U_{\theta t},
                           e^{-i\lambda Q/(4t)}U_t\rangle|.
$$
有以下等价
$$
   \boxed{\quad
      \text{Comparator C}
        \quad\Longleftrightarrow\quad
         J(X)\ge n(2 h t)
                       \quad\text{对全部实际切线 }X .
        \quad}                                                      \tag{1}
$$
这个下盖只需对非固定且 $n(2t)n(2h^2 t)\le n(2ht)^2$ 的切线。若 C 失败，则在 02 非固定回归测度下有正测集同时满足此二点条件和 $J(X)< n(2ht)$。这里 $J$ 是该条切线同一磁场的矩阵元的模。未证明下盖。

## 两个任意点的取等

对任一 $X$，允许改变 $t$。若
$$
             J_t(X)=\sqrt{n(2t)n(2h^2t)}
                         \qquad\text{对全部 }t>0 ,
$$
则 $X$ 全场伸缩固定。事实上 Cauchy 取等给
$$
           e^{-i\lambda Q/(4t)}U_t
                       \ \text{与 }U_{\theta t}\text{ 共线}.
$$
外积消失按有限相位稿的全纯性延至 $\Re t,\Re(\theta t)>0$。再用共轭式，将 $t\mapsto\theta t\mapsto h^2 t$ 两步相接，得
$$
        e^{-\lambda^2 Q/(4t)} U_t
                        \ \text{与 }U_{h^2t}\text{ 共线}
                                      \qquad(t>0).
$$
对无界指数先在任意有限长度带相乘即可，两步输出均已是普通波。共线因子用磁点配对，故
$$
             U_{h^2 t}/n(h^2t)
                   =e^{-\lambda^2 Q/(4t)}\,U_t/n(t) .
$$
按 03 [大时间迭代 (3)](../../20261211-ising-c4-03-even-channel/cone/opposite.md#消去离散尺度的自由度) 即得固定。这里不要求第一步的共线因子为与 $t$ 无关的常数。

## 反证时的同一见证

设 C 失败，用 02 的不变回归测度 $\mathfrak m$。对 $\sigma_s X=X(e^s\,\cdot)/\sqrt{K_X(e^s)}$，换质量单位为 $e^s$ 后，$n$ 变为 $n_X(e^{2s}\,\cdot)$ 乘仅依赖 $(s,X)$ 的正数。$J_t$ 作同一换元。写
$$
             G(X)=\tfrac12\log n(2t)+\tfrac12\log n(2h^2t)
                                            -\log n(2ht).
$$
这是有界连续的流差，因为 $f(X)=(\log n(2t)-\log n(2ht))/2$ 满足
$G=f-f\circ\sigma_{\log h/2}$。连续性可由质量测度的 Laplace 唯一性、二点紧性及滑动幂得到。$J$ 的可测性按 02 [全自旋首项所用的强传递](../../20261211-ising-c4-02-entropy/glancing/uniform.md)读取，先截高斯质量窗与长度窗，再去掉截断。

若所称同一见证的集合为零测，Cauchy 上盖及 $J\ge n(2ht)$ 在 $G\le0$ 的几乎处处成立迫使 $G\ge0$ 几乎处处。故
$$
       H(X)=\int_0^1G(\sigma_s X)\,ds
                         =F(X)-F(\sigma_1 X),\quad
         F(X)=\int_0^{\log h/2} f(\sigma_s X)\,ds
$$
亦非负。因 02 回归稿 (3) 有一个有限质量紧片的整数平移覆盖全体非固定轨道，在该片上对全部整数按望远镜求和即得 $\int H\,d\mathfrak m<\infty$。回归稿 (2) 给零。于是 $G=0$ 且 $J$ 达到 Cauchy 上盖，均在同一满测集。对可数稠密 $s$ 取平移逆像的交，再由每条切线内热时间的连续性，得到几乎每条切线在所有 $t$ 取等。上节迫它们固定，矛盾。

反向，若已固定，$n(t)=c_X t^{-\delta_X}$，热波的真实长度式使 $J_t(X)$ 恰为 $n(2ht)$。关于全部切线固定回到全正实格距、确定正归一、同一律混合矩和任意非零弱子列的分类，使用[单数报告末节](../predict/single.md#对题面量词)及其中 07 局部长度与共轭的候选输入。该判据不把别的相位或别的二点条件的失败见证自动合并到本页。
