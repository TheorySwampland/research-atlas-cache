# 落在紧集任意薄邻域的格变量

**ising-05，条件证明。** 采用 t16v [错配后验 (4)–(9)](../../20261211-tangent-uniqueness/box/mismatch.md)、[体报告逼近 (2)–(4)](../../20261211-tangent-uniqueness/box/markov.md)、[相对表 (3)](../../20261211-tangent-uniqueness/box/posterior.md)及其全部上游。下文把同心立方壳换成一般紧集的距离带。这里可取实际未加场的原格。

## 结论

$K\subset\mathbb R^3$ 为紧集，$K_h=\{x:\operatorname{dist}(x,K)<h\}$。记 $\mathcal F(O)$ 为开集 $O$ 上磁场柱函数生成的完备资料。设 $X_R$ 沿列趋向实际切线 $X$，有界格读数 $Z_R$ 一致有界，只读 $x/R\in K_{h_R}$ 的站，$h_R\to0$。取任一联合极限 $Z,X$。有
$$
       \boxed{\qquad E[Z\mid X]\in L^2(\mathcal G_K),
                \qquad\mathcal G_K=\bigcap_{h>0}\mathcal F(K_h).
               \qquad}                                             \tag{1}
$$
并且对固定开距离带 $V=\{a<\operatorname{dist}(x,K)<b\}$，$0<a<b$，内侧和外侧开域的体场资料给定 $\mathcal F(V)$ 后独立。该断言对距离层为零体积的端点即可，(1) 中取这样的可数端点穷尽。

## 一段距离带的报告

固定 $\eta>0$ 小于 $a/2$，取两端 $A=\{\operatorname{dist}\le a-\eta\}$、$B=\{\operatorname{dist}\ge b+\eta\}$ 的格站。给 $V$ 中每个完整格胞以
$$
              Y_i=\sqrt{t/\chi_R}\,\sigma_i+Z_i',\qquad
                          \chi_R=R^3g_R^2 ,
$$
噪声独立。若 $V$ 的边界体积零，按[体报告 (2)–(3)](../../20261211-tangent-uniqueness/box/markov.md)，每个固定 $t$ 可用支在 $V$ 内的有限组光滑白噪声读数逼近整表，给定端点任意图样下总变差误差一致趋零。该证明的平方核可积和重叠指数矩上盖可直接从包含 $V$ 的一枚固定大盒限制，固定正距的自旋相对密度仍用有限次分片。这里的第二端可以先在任意大有限宿主中取，再自由耗尽。

给出整份 $Y$ 后，记两端记录对条件边际乘积的最大对数密度绝对值为 $D_Y$。则某 $\gamma>0$ 满足
$$
                       \limsup_{R\to\infty} E D_Y\le C t^{-\gamma}
                              \quad(t\ge1).                         \tag{2}
$$
以下只用错配后验稿的一段证明，无须任意幂加强。选格尺度 $r$ 使 $t\chi_r/\chi_R\asymp1$，$N=R/r$。有界 $t$ 时只用常数。大 $t$ 固定、$R$ 足够大时 $r\to\infty$，$N$ 至少是 $t$ 的固定正幂，按滑动幂与固定倍径比较即可。在 $V$ 的内部预留固定正距的中央带。

在中央带按 $\operatorname{dist}(\cdot,K)$ 取 $M\asymp N$ 个水平值，相邻差至少 $100r/R$。每一水平值以宽度 $2/R$ 的薄带取格站作分隔，因为到 $K$ 的距离函数为一 Lipschitz。每层覆盖以半宽 $r$ 的格盒 $J$，各 $10J$ 仍在中央带。所有层的 $3J$ 有界重叠，**总共** $O(N^3)$ 个盒。可取边长 $r$ 的网格分片再覆盖，因每个被选网格块至多用于一层且全部落在有界区域。单层不需要 $O(N^2)$ 的上盖。

为说明 (2)，按[错配后验稿 (6)](../../20261211-tangent-uniqueness/box/mismatch.md)将端点收缩为 $S,T$，给端点补偿场，不依赖中央噪声，使 $D_Y\le C\operatorname{Cov}_h(S,T)$ 且端点四项概率有统一下界。条件实场为 $h_i=\sqrt{t/\chi_R}\,Y_i$。用 $a_i(h)=\operatorname{Cov}_h(S,\sigma_i)$，$v_r=r^3g_r$。在每一分隔层，按该稿 (7) 翻触及 $S$ 的分歧实簇。把本层图样逐片改变时，所有片与另一端 $T$ 有固定正距，故
$$
     \operatorname{Cov}_h(S,T)\le C\frac{g_R}{g_r}
          \sum_{J\ \mathrm{本层}}
             \left(\frac{1}{\epsilon v_r}\sum_{i\in3J}a_i(h)
                                      +p_J(Y|_{10J})\right).
$$
$p_J$ 是该稿 (4) 的薄簇概率，只有完整小盒内的局部事件。此处截面可不连通，确定性分隔及固定图样后的共同实场比较足够。按该稿 (4)，$E p_J\le C e^{-c\epsilon^{-b_0}}$。其 (2) 所需的局部报告密度二阶界由固定强度的原格双层重叠指数矩得到。再固定真实信号与外侧噪声，按该稿 (8) 对中央独立噪声作 Bessel，
$$
             \sum_{i\ \mathrm{中央带}}\frac t{\chi_R}
                                     (E_{Z'}a_i)^2\le1.
$$
故 $\sum_i E a_i\le C N^{3/2}v_r$。对 $M$ 个截面求平均，代入 $g_R/g_r\le C N^{-1/2-\delta}$，得
$$
         E D_Y\le C N^{-1/2-\delta}
                    \big(\epsilon^{-1}\sqrt N+
                                  N^2e^{-c\epsilon^{-b_0}}\big).
$$
取 $\epsilon=N^{-\delta/2}$ 即为 (2)。上述估计不将距离带的边界当作某个轴向平面。

## 投影

将 $Z_R$ 与内端任意有界连续体柱函数 $F_R$ 同时放在 $A$，另一端取体柱函数 $G_R$，支在 $B$。由 (2) 与有限报告逼近，先在固定 $t$ 取有限粗报告联合极限，再用递增粗资料和 Brownian 历史的两次鞅收敛，得到极限中
$$
             E[ZFG\mid\mathcal F(V)]
                  =E[ZF\mid\mathcal F(V)]\,E[G\mid\mathcal F(V)] .
$$
这一步就是[体报告 (4) 后](../../20261211-tangent-uniqueness/box/markov.md)的总变差传递，额外的有界变量 $Z_R$ 可与 $F_R$ 一起按联合极限的连续集分箱。$\eta\downarrow0$ 穷尽两端，允许再给 $V$ 内柱测试作乘子。取 $Z_R=1$ 得内外端的条件独立。

给定任意 $h>0$，取 $b<h$。由于距离层体积零，两端及带内开域体窗生成整个场，支撑跨层的窗可按二点局部行和在二次中切开逼近。于是上式表明把 $Z$ 条件到整场时只需内端和 $V$ 的资料，故结果在 $\mathcal F(K_h)$ 中。取 $h\downarrow0$ 得 (1)。
