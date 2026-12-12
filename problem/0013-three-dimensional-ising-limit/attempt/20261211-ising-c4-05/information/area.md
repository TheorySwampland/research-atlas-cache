# 平行真面互信息的面积密度

**ising-05，条件证明。** 固定任意实际磁切线，用[平板的两端 (1)–(4)](strip.md)、[板厚导数 (1)–(4)](gap.md)及其输入。以下全用经典真面记录与自然对数，量纲由真实三维长度确定。令 $\xi$ 为底面记录，$\eta_t^L$ 为高度 $t>0$ 面上以原点为心、边长 $L$ 的方片记录，$K_X,D_X$ 为平板稿的跨板平方核与预测增益。定义
$$
     S_X(t)=\lim_{L\to\infty} L^{-2} I(\xi:\eta_t^L).
$$
则极限存在，满足
$$
 \boxed{\begin{aligned}
   S_X(t)&=\int_t^\infty D_X(u)\,du
          =2\int_t^\infty (u-t)\int_{\mathbb R^2}K_X(u,z)\,d^2z\,du,\\
   S_X'(t)&=-D_X(t),\qquad
   S_X''(t)=2\int K_X(t,z)\,d^2z\quad\text{几乎处处},\\
   S_X(t)&\asymp t^{-2},\qquad S_{X_{[s]}}(t)=s^2 S_X(st).
 \end{aligned}}                                                     \tag{1}
$$
$S_X'$ 在每个正紧区间 Lipschitz，且 $S_X$ 严格凸。若两面取同样大小的上下对齐方片，则极限相同。没有假设整张无穷平面间的未归一互信息有限。

## 固定方片

记 $D$ 为一枚固定上方片。先取读数 $\mathcal G$ 为 $\eta_t|_D$ 的有限分类，分类规则随上面共同平移。写 $p_c=E[\mathbf1_c\mid\xi]$，$q_c=E p_c$，只用 $q_c>0$ 的各类。在 $t\in[a,b]\subset(0,\infty)$ 有 $p_c\asymp_{D,a} q_c$，由真实相对表。利用正时间传递，$\partial_t p_c=-A p_c$。对相对熵 $\sum_c E[p_c\log(p_c/q_c)]$ 求导，再用[真面链式 (1)](../energy/chain.md)和能量测度，得
$$
 \begin{split}
     -\partial_t I(\xi:\mathcal G)
        &=E\int \sum_c |b_{\mathbf1_c}(x)|^2/p_c\, M_0(dx)\\
        &=\lim_{i\downarrow0}\int D_{i,\mathcal G}(t,x)\,d^2x,\\
   D_{i,\mathcal G}(t,x)
        &=d(i)E\big[(E[A_i^x\mid\xi,\mathcal G]-u_0 A_i^x)^2\big].
 \end{split}                                                        \tag{2}
$$
确实给定 $c$ 后预测差为 $\Gamma_\xi(A_i^x,\mathbf1_c)/p_c$。固定分类时先对紧集用能量测度稿 (1)，远端用平方稿 (8) 和 $p_c$ 的固定下盖。分类是确定的可测事件，不要求正高度处的原始记录属于型域。

一致于每个 $\mathcal G$、$t$ 和足够小的 $i/t$，
$$
       D_{i,\mathcal G}(t,x)
           \le C t^{-3}\big(1+\operatorname{dist}(x,D)/t\big)^{-2p},
              \qquad p>1 .                                        \tag{3}
$$
在 $t$ 的固定倍以内，由 $D_{i,\mathcal G}\le D_i(t)$。在更远处，于底端附近取半宽 $t$ 小固定倍的侧顶面，将 $A_i^x$ 换成其预测，减去最小值后的振幅 $U$ 满足 $EU^2\lesssim(i/t)^3$。侧顶面与整个 $D$ 的条件密度比和一的差至多 $C(t/\operatorname{dist}(x,D))^p$，因为给定底面后可用[严格壁臂 (1)](../../20261211-conformal-locality/surface/arm.md)和相对表。对事件 $c$ 取条件平均保留相同界。故预测差绝对值至多该误差乘 $U$，得 (3)。由原格传递时可先用有限个片迹连续集分类，再用单调类，亦可先传任意测试的积分上界。

对任何有界紧支确定性权 $w(x)$，有极限
$$
      \int w(x)D_{i,\mathcal G}(t,x)\,d^2x
                         \longrightarrow\int w(x)\,d\mathcal D_{\mathcal G,t}(x).
$$
由平板稿 (3)，用一个固定 $H$ 归一后的条件响应有局部一致的 Hölder 极限，故右端为 $\int w(x) E[\alpha_{\mathcal G}(x)^2 M_0^H(dx)]$。这一步同样适用于完整的 $\mathcal G=\eta_t|_D$，或整个顶面。有限分类递增到完整片时极限测度在紧片上收敛，如[板厚变化 (3)](gap.md)先在固定 $i$ 用条件鞅，再以确定划分和一致误差换极限。测度的序直接来自有限 $i$ 的条件方差序。整个顶面给 $D_X(t)d^2x$。

将 (2) 在 $[a,b]$ 积分，对一列有限分类穷尽 $D$。左边二端的互信息由有限分类上确界或有界密度鞅逼近，极限有限。右边用 (3) 及上段，得
$$
       I(\xi:\eta_a|_D)-I(\xi:\eta_b|_D)
              =\int_a^b\mathcal D_{\eta_t|_D,t}(P)\,dt .            \tag{4}
$$

## 逐面积取极限

固定 $t$。令 $D=D_L$ 为边长 $L$ 的方片。由序与 (3)，
$$
      \mathcal D_{\eta_t|_D,t}(P)
                    \le L^2D_X(t)+C(Lt^{-2}+t^{-1}).
$$
面积以外按距边界 $r$ 的面积元 $O(L+r)\,dr$ 积分，使用 $2p>2$。反向取固定边长 $l$，将大方片内部用单位方片铺满到距边至少 $l$。对每枚单位片只保留同心的上面边长 $l$ 的观测。逐片比较所得下盖完全相同，平移后为 $\mathcal D_{\eta_t|_{D_l},t}(D_1)$。趋于无穷的 $l$ 下它趋于 $D_X(t)$，用上段的紧片收敛。故 (4) 右端逐面积趋于 $\int_a^b D_X(t)dt$。

相对表逐片链式给
$$
                I(\xi:\eta_b|_{D_L})\le C(1+L/b)^2.               \tag{5}
$$
确实将 $D_L$ 切为直径不超过 $b/10$ 的方片，各项给定此前记录后只用任意共同实场比较，单片条件密度比有固定上下界。亦见[片迹稿](../../20261211-tangent-uniqueness/fk/subplane.md)中给定其它同面片记录后的相对表。先 $L\to\infty$ 再 $b\to\infty$ 使右端除面积后趋零。由 (4) 和板厚稿得 (1)。

若底面同样截在 $D_L$，两份信息量的差为顶片同外部底面的条件互信息，给定 $D_L$ 底片。对顶片用 Whitney 型分割，距边界至多 $O(t)$ 的条带取直径 $ct$ 的小片，距边界在 $[r,2r]$ 的二幂层取直径 $cr$ 的小片，$r\ge t$，各层数目 $O(1+L/r)$。每片与底面外部都至少相隔自身直径的固定倍。由同一原格相对表与链式法则，总差 $O(1+L/t)$。对每一项共同条件可含其它顶片及底面资料，按[两面强收敛](../../20261211-ising-c4-03-even-channel/trace/slab.md#从格到场)从原格传给场。若要求只用已给的方片版本，可将固定有限矩形组合分成留隙小方片后把网格边条补回，费用的原格证明用同一实场上盖，指数为 $2\alpha-1>0$。底外部可由有界片递增穷尽。于是同一面积极限成立。

## 可检验的量

特别地，在任何有自身尺度律的切线上，$t D_X(t)=2S_X(t)$ 且 $t S_X''(t)=3D_X(t)$。这两条都是归一化前的单位无关公式。对一般切线，
$$
           \frac{d}{d\log t}\,[t^2 S_X(t)]
                         =t^2(2S_X(t)-t D_X(t)).
$$
严格凸性仅说明 $D_X(t)$ 下降，没有消去右侧。
