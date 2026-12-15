# 直接在原格上排除绝对磁化的原子

在[题定模型](../../../problem.md)上，令 $Z_R=\|M_{1/R}(p)\|_2$，$p$ 是固定非零非负 Schwartz 窗。给定在一个开立方内具有严格正下界的非负 Schwartz 窗 $f$，写 $S=M_{1/R}(f)/Z_R$。如下反集中上界不需要条件密度、强混合或每个边界下的方差下界。格点输入只有正关联、Wick 上界、平移不变和[滑动易感率上界](../../20261211-critical-magnetic-path/paper/scale.tex)的 $\chi_{tr}/\chi_r\le Ct^2$，$t,r\ge1$。

**结论**　有常数 $c,C>0$ 仅依赖 $f,p$ 及上述输入，对全部充分大的实数 $R$、$a\in\mathbb R$ 和 $0<\epsilon\le1$，
$$
 \boxed{\qquad
 \Pr(a-\epsilon<S\le a)
       \le C e^{-c a^2}\big(\epsilon^{1/5}+ Z_R\big).
 \qquad}                                                         \tag{1}
$$
$Z_R\asymp (\chi_R/R^3)^{1/2}\lesssim R^{-1/2}$。任一子列场 $T$ 上 $T(f)$ 无原子，闭区间也有不带 $Z_R$ 项的同一估计。后者沿定义列先略扩为开区间，传递后缩回即可。在有限格距，(1) 同时给每个实强度 $|b|\le B$ 以 $e^{b S}$ 倾斜的同一读数相同幂次，常数可依赖 $B$，因配分函数至少为一。它不自动给任意外部自旋条件下的反集中。

## 单个正块对门槛的强迫

先在一张共同概率空间上，设
$$
 S=W+\sum_{i=1}^k V_i
$$
均为同一零场自旋的非负权读数，$V_i$ 有相同标准差 $\sigma>0$，$ES^2\le C_0$。允许 $W$ 的权与各 $V_i$ 重叠。假设对某个充分大的**固定** $D$ 及常数 $\pi_0>0$，
$$
    \Pr(V_i>(D+1)\sigma)\ge\pi_0,\qquad
    \Pr(V_i>b\sigma)\le e^{-b^2/2}\quad(b>0).                    \tag{2}
$$
其中 $D$ 只需依赖 $C_0$，$\pi_0$ 可以极小。还用 $S$ 的 Wick 上尾 $\Pr(|S|>b)\le2e^{-b^2/(2C_0)}$。则
$$
       \sup_{a\in\mathbb R} e^{c a^2}
                  \Pr(a-\sigma<S\le a)
             \le \frac{C(C_0,\pi_0)}{k\sigma}.                    \tag{3}
$$

记 $p(a)=\Pr(a-\sigma<S\le a)$，$p_*=\sup_a e^{c a^2}p(a)$，取 $c>0$ 充分小。正关联和余量非负权给 $k\sigma^2\le ES^2\le C_0$。故 $p_*<\infty$。若 $|a|>1/\sigma$，上尾直接给 $e^{c a^2}p(a)\le C e^{-c a^2}\le C\sigma\le C C_0/(k\sigma)$。以下只需 $|a|\sigma\le1$。

对每个 $i$ 记正协方差
$$
     D_i(u,z)=\operatorname{Cov}(1_{\{V_i>u\}},1_{\{S>z\}}).
$$
在事件 $V_i>u,\ S-V_i>a-u$ 上必有 $S>a$，且前两项各自对自旋单调。由 FKG，
$$
 \frac{D_i(u,a)}{\Pr(V_i>u)}
       \ge \Pr(S-V_i>a-u)-\Pr(S>a)
       \ge p(a)-\Pr(S>a-\sigma,\ S-V_i\le a-u).                  \tag{4}
$$
关键是保留右端最后一项中关于 $S$ 的条件，避免为单块大尾另付一次小概率。

取 $D\sigma\le u\le(D+1)\sigma$，对坏事件按 $V_i\in (b_j,b_j+\sigma]$ 分箱，$b_j=u-\sigma+j\sigma$，$j\ge0$。坏事件中 $V_i>u-\sigma$，且第 $j$ 箱必有 $S\le a+j\sigma$。该箱的概率至多为
$$
 \begin{aligned}
 &\Pr(V_i>b_j,S>a-\sigma)-\Pr(V_i>b_j,S>a+j\sigma)\\
 &\qquad\le D_i(b_j,a-\sigma)
         +\Pr(V_i>b_j)\sum_{\ell=0}^j p(a+\ell\sigma).
 \end{aligned}                                                    \tag{5}
$$
第二行在上端用了 FKG。所有箱的协方差都用**同一个**门槛 $a-\sigma$。因 $|a|\sigma\le1$，有 $p(a+\ell\sigma)\le p_*e^{-ca^2+2c\ell}$。固定足够大的 $D$，使
$$
       \sum_{j\ge0}(j+1)e^{2cj-(D-1+j)^2/2}\le\frac12 .
$$
于是 (5) 的概率乘积求和后至多为 $\tfrac12 p_* e^{-ca^2}$。

在 (4) 上用 $\Pr(V_i>u)\ge\pi_0$，对长 $\sigma$ 的 $u$ 区间积分。由于 $b_j$ 扫过的区间互不重叠且 $D_i\ge0$，(5) 中全部协方差积分总和至多为
$$
     \int_{\mathbb R}D_i(v,a-\sigma)\,dv
        =\operatorname{Cov}(V_i,1_{\{S>a-\sigma\}}).
$$
左端用同一积分公式。再对 $i$ 求和，余项 $W$ 与各门槛正关联，故
$$
 k\sigma\Big(p(a)-\tfrac12 p_*e^{-ca^2}\Big)
 \le \pi_0^{-1} E[S1_{\{S>a\}}]+E[S1_{\{S>a-\sigma\}}]
 \le C e^{-ca^2}.                                                \tag{6}
$$
最后一步可先用中心化将负门槛换到左尾，再用 Cauchy 与 Wick 上尾。取加权上确界得 (3)。证明没有把单块大尾与总和的依赖估为零，也不要求各块之间近似独立。

## 原格分块与指数

在 $f$ 的正平台上放置 $k\asymp_f(R/l)^3$ 个边长 $l$ 的不交格立方，$l$ 为从大固定整数 $l_0$ 到小固定比例 $c_f R$ 的二幂。以相同的常数正密度截下每个块，令
$$
 V_i=\frac{\alpha_f}{R^3 Z_R}\sum_{x\in C_i}\sigma_x,
 \qquad W=S-\sum_i V_i
$$
使剩余系数都非负。由[格盒方差比较](order.md#格胞窗与一枚参照场)与滑动上界，
$$
 \sigma_l=\|V_i\|_2\asymp_{p,f}
       (l/R)^{3/2}\sqrt{\chi_l/\chi_R}
       \gtrsim_{p,f} (l/R)^{5/2}.                                 \tag{7}
$$
Wick 给 (2) 的上尾。为证下尾，把单块再等分成 $b^3$ 枚子块，$b$ 是固定二幂。每个子块标准差至少为 $c b^{-5/2}\sigma_l$。Wick、Paley–Zygmund 与翻号对称使每个子块读数超过自己标准差一半的概率至少为 $3/32$。FKG 给同时发生的概率至少为 $(3/32)^{b^3}$。此时 $V_i\ge (c/2)b^{1/2}\sigma_l$。先按 (3) 所需的 $D$ 选足够大的固定 $b$，再取 $l_0\ge b$，即得 (2)。故在全部这些格宽有
$$
      \sup_a e^{c a^2}\Pr(a-\sigma_l<S\le a)
         \lesssim \frac{(l/R)^3}{\sigma_l}
         \lesssim \sigma_l^{1/5}.                                \tag{8}
$$
$\sigma_l$ 随 $l$ 非减，翻倍至多乘八，因大立方由八枚小立方拼成。最大层有固定正下界。对 $\epsilon$ 在这些层之间时，取最小的 $\sigma_l\ge\epsilon$ 即可。超过最大层则用 Wick 上尾。若 $\epsilon$ 比最小层还小，仍在 $l_0$ 用 (8) 的**中间项**，这时 $(l_0/R)^3/\sigma_{l_0}\asymp_{l_0} Z_R$。这就证明了 (1)。

若有更强的滑动输入 $\chi_{tr}/\chi_r\le C t^\gamma$，$0\le\gamma<3$，同一证明把 (1) 的 $1/5$ 提高到 $(3-\gamma)/(3+\gamma)$。原因是 (7) 的下界指数改为 $(3+\gamma)/2$，子块同时为正时的增益为 $b^{(3-\gamma)/2}$。这里没有把强化的幂当作已证。
