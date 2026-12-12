# 远端团内随机取两点的距离

采用[两宽度判据 (2)](unequal.md#结论)及其前提，特别要求某一固定阶的极点系数与一分离。取 $\delta=\beta-1/2$。对每个位置谱点，在远端团中以
$$
                    \rho_R(dx)=\theta(x)p(dx)/W
$$
独立取两点 $X_1,X_2$，记 $s=|X_1-X_2|$。$W$ 在所取盒内有统一正下界。以下概率 $\mathbb P_R$ 都先在固定谱点计算，再以[两宽度稿](unequal.md)的 $\nu$ 积分。

## 双样本下界

取任意 $(2+\gamma)\delta<\lambda<1/2$，则
$$
  \boxed{\quad
   \int_{E_h}\mathbb P_R\{h^{1+\lambda}\le s\le h^{1-\lambda}\}\,d\nu
               \ge \frac{c\,\mathcal A_h}{1+|\log h|^2}
               \ge \frac{c' h^{(4+2\gamma)\delta}}{1+|\log h|^2}.
       \quad}                                                        \tag{1}
$$
这样的 $\lambda$ 存在，因为 $0<\gamma<(1-4\delta)/5$ 且 $\delta<1/4$。因此若对任一这样的 $\lambda$，远端团的两份**互异**样本距离在零附近有一致有界的密度，并且 $1-\lambda>(4+2\gamma)\delta$，就与 (1) 冲突。若另有原子质量下限，文末可免该附加指数差。以上密度指以 $\nu$ 积分后的样本律，不要求每份 $\rho_R$ 自身有密度。

记 $q=1/h$，
$$
    D_h=\mathbb E_R\min(1,q^2s^2),
            \qquad \sigma^2=\mathbb E_R(X_1-v)^2=V_R/W .
$$
先有
$$
                G_q\le C(1+q^2\sigma^2)D_h .                        \tag{2}
$$
对固定 $X_1=x$，
$$
 \begin{split}
      q|x-v|
        &\le \mathbb E_R[q|x-X_2|\mathbf1_{q|x-X_2|\le1}]\\
        &\quad +\big(q|x-v|+q\sigma\big)
                       \mathbb P_R(q|x-X_2|>1)^{1/2}.
 \end{split}
$$
第二项来自 Cauchy。若概率不超过 $1/4$，把含 $q|x-v|$ 的项移到左端再平方。若概率超过 $1/4$，则 $1$ 已由四倍该概率上盖。合并得
$$
   \min(1,q^2|x-v|^2)
       \le C (1+q^2\sigma^2)\mathbb E_R\min(1,q^2|x-X_2|^2).
$$
对 $x$ 取期望即证 (2)。

在 $E_h$ 上有 $q^2\sigma^2\le C|\log h|^2$，故 $D_h$ 的积分至少为 (1) 第一份下界，常数可减小。$s<h^{1+\lambda}$ 的积分贡献至多 $h^{2\lambda}\nu(K)$。在 $s>h^{1-\lambda}$ 的质量至多 $2h^{-2+2\lambda}\int_{E_h}\sigma^2d\nu\le C h^{2\lambda}|\log h|^2$。$m(h)\le C h^{-\delta}$ 与 $m(l)\le C l^{-\delta}$ 给 $\mathcal A_h\ge c h^{(4+2\gamma)\delta}$。因此两份误差都是严格小量，得 (1)。

## 距离的截断倒数

即使 $(4+2\gamma)\delta$ 接近一，仍有如下必要条件。对任意 $0<a\le1$，令
$$
                    I_a=\int_K
            \mathbb E_R[\mathbf1_{\{s>0\}}s^{-a}]\,d\nu .
$$
若 $I_a<\infty$，则
$$
   \boxed{\qquad
       \int_{E_h} G_{1/h}\,d\nu
            \le C_a (1+|\log h|)^2
                         (h|\log h|)^{2a/(2+a)} .
       \qquad}                                                       \tag{3}
$$
确实在 $0<s\le t$ 用 $t^a I_a$，在 $s>t$ 用 $2t^{-2}\int_{E_h}\sigma^2d\nu$，取 $t=(h|\log h|)^{2/(2+a)}$ 即得。若 $2a/(2+a)>(4+2\gamma)\delta$，可用 (3) 排除非零线段缺陷。此条件在 $\delta$ 接近 $1/4$ 时不能覆盖全部严格磁幂。

若另有 $\nu$ 几乎处处远端概率的每个正原子质量至少 $\kappa>0$ 且没有连续部分，则在 $E_h$ 上所有样本距离至多 $C_\kappa h|\log h|$。所以这时 $I_a<\infty$ 直接给
$$
                    \int_{E_h}G_{1/h}\,d\nu
                     \le C_{a,\kappa}(1+|\log h|)^2
                                     (h|\log h|)^a I_a .
$$
因此在这一类中，任意 $a>(4+2\gamma)\delta$ 的有限倒数矩即可排除非零缺陷。特别对任意 $\delta<1/4$，可取充分小的 $\gamma$ 并用互异样本距离的有界密度。这里不从[联合绝对连续](../../20261211-ising-c4-07-radial-comparison/commutator/density.md)推出有界密度或倒数矩。

## 随距离一起读局部质量

允许连续部分和任意小原子。对 $s>0$ 写
$$
       u_i=\rho_R((X_i-s/4,X_i+s/4)),\qquad
          d=s\sqrt{\frac{u_1u_2}{u_1+u_2}} .
$$
在 $s=0$ 时定义 $d=0$。当 $s>0$ 时，几乎所有样本对有 $d>0$，因样本各自在支撑上。于是
$$
    \boxed{\qquad
        \int_K\mathbb P_R\{0<d\le C h|\log h|\}\,d\nu
                   \ge \frac{c\,\mathcal A_h}{1+|\log h|^2} .
       \qquad}                                                       \tag{4}
$$
确实两球互离，其条件均值相距至少 $s/2$。在这两球上对共同中心的二次误差按各条件均值下估，再对共同中心取最小值，得 $\sigma^2\ge d^2/4$。在 $E_h$ 上有 $\sigma\le C h|\log h|$，而 $\mathbb P_R(s>0)\ge D_h$，代入 (2) 及[两宽度稿 (2)](unequal.md#结论)即证。故对任意固定 $\delta<1/4$，若对某一对相应的 $L,U$ 和几何盒，有
$$
         \int_K\mathbb E_R[\mathbf1_{\{d>0\}}d^{-a}]\,d\nu<\infty
                     \qquad\text{于某个 }4\delta<a<1 ,
$$
就可取充分小的 $\gamma>0$ 排除非零缺陷。在这个版本中没有另设原子下限。若没有连续部分，一份充分条件是对有序互异原子 $x_i,x_j$ 的
$$
            \int_K \sum_{i\ne j}
             \frac{w_i^{1-a/2}w_j^{1-a/2}}{|x_i-x_j|^a}\,d\nu<\infty ,
                       \qquad w_i=\rho_R(\{x_i\}).
$$
因为 $u_i$ 至少为各自的原子质量，且 $u_1+u_2\le1$。这里仍是必要集中量的检验，未从真实磁网得到该积分的上盖。
