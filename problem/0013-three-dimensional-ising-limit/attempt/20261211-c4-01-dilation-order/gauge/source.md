# 单一正实剂量与未定标速度

本端 ising-c4-01。候选。使用[远端磁荷的速度平衡][remote]、[平板比较 (1)][slab]和[变号稿][sign]的全部前提。固定任意 $t>0$。对任一非零非负 Schwartz 窗 $f$ 写
$$
       M_f=\int f,\qquad V_f=E X(f)^2,\qquad
       q_{X,f}(t)=\frac{\sqrt{V_f}}{M_f}
                    Q_X\big(t f/\sqrt{V_f}\big).
$$
换 $X$ 的单位不改变 $q$。在原格取 $Y_R(f)=\sum_i f(i/R)\sigma_i$，$v_R=E Y_R(f)^2$，$\ell$ 为原格磁荷泛函，$\ell(\sigma_i)=1$。取
$$
     q_{R,f}(t)=
       \frac{\sqrt{v_R}}{\sum_i f(i/R)}
          \frac{\ell(\exp(tY_R(f)/\sqrt{v_R}))}
               {E\exp(tY_R(f)/\sqrt{v_R})} .
$$
非紧支窗的分子和远端极限可先按大盒截断定义。

## 结论

取[双副本稿的逐坐标偶单调曲线][cone] $f=w_u$。以 $q_{R,f}(t)$ 代入[变号稿 (1)–(2)][sign]，结论原样成立，包括同一份例外群及固定两列的严格变号。给定的 $t$ 可以任意小，亦可任意大，但在 $R,u$ 变化时保持固定。还可用任意固定 $t_1\ne t_2$ 的两个正剂量的比 $q_{R,f}(t_1)/q_{R,f}(t_2)$。

用[平板稿][slab]的 $S$ 和 $D_j$，记
$$
     h=\frac{t f}{\sqrt{V_f}},\qquad
     \beta_h=\frac{\sum_{j=1}^3D_j(h)}{S(h)},\qquad
     \alpha_f=\frac{E X(f) X(\operatorname{div}(xf))}{V_f}.
$$
则
$$
       \boxed{\qquad
           0\le\beta_h\le3,\qquad
           \partial_{\log R}\log q_{X,f}(t)
                 =\frac{S(h)}{Q_X(h)}(\beta_h-\alpha_f).
           \qquad}                                                  \tag{1}
$$
因此 C 等价于存在一列 $u\downarrow0$，在每个 $u$ 上 $\beta_h-\alpha_f$ 对所有实际切线同为非负或同为非正。若 C 失败，有固定两枚实际切线及 $c,\delta,s>0$，对所有 $0<u<\delta$，此差分别至少 $c u^s$ 和至多 $-c u^s$。尚未证明这种速度差有单侧性。

(1) 只须按保窗质量的整体膨胀求导，$\partial_{\log R}\log\sqrt{V_f}=-\alpha_f$。磁荷的自变量导数为 $\alpha_f h-\operatorname{div}(xh)$。$\beta_h$ 不依赖场的单位，因为同步缩放实源时 $D_j,S$ 有相同换算。$S(h)/Q_X(h)$ 正且至多一，按[平板稿][slab]和正磁化单调性。若再用[镜面稿 (10)][mirror]，$\alpha_f$ 也在 $[0,3]$ 内。

## 恢复性

若两枚实际切线在一列 $u\downarrow0$ 取值相同，由[远端稿 (1)、(5)][remote]的小复邻域上盖，按[变号稿 (3)][sign]延拓到任一非负非零、逐坐标偶的光滑紧支窗。此处邻域允许要求某个固定高阶衰减半范数小。取 $g_i/q_i$ 的绝对凸包时该半范数仍有有限上盖，因 $p_i$ 递增且生成 Schwartz 拓扑。

对任意非零正窗 $f$ 光滑紧支，按[双副本稿][cone]取 $N=8n$ 份互相远隔的反射副本，每组系数一。用[多盒首项 (4)][addition]的远隔磁荷相加与二点解耦，读数在间距趋于无穷时为
$$
                         \sqrt N\,q_{X,f}(t/\sqrt N).
$$
每次先固定 $N$。在强度随间距微变时，由 $0\le DQ_X\le1$ 即可换成极限强度。故两枚切线的单窗 $q$ 在趋零点列相同，实解析性给出所有正强度相同。若起始只读 $q(t_1)/q(t_2)$，在零处对 $q(z)/z$ 取对数即可。同一 Taylor 系数分别乘 $t_1^k-t_2^k$，$k\ge1$ 时非零，而常数项由 $q'(0)=1$ 固定。

再写 $P_X(f)=-[t^3]Q_X(tf)>0$，得两枚场对每个正窗有同一 $P_X(f)/V_f$。对 $f+\varepsilon g(\cdot-D e_1)$ 在 $D\to\infty$ 用磁荷相加，此比值趋于
$$
                  \frac{P_X(f)+\varepsilon^3 P_X(g)}
                       {V_f+\varepsilon^2 V_g}.
$$
三次项的极限可以直接用[多盒稿 (2)][addition]作用于至多三条腿的局部读数，或先取实源极限再用它在零附近的复小圆盘版。后一版本在每个固定盒内按绝对一阶矩上盖，有限个远隔盒的指数矩由 Hölder 一致控制。比较 $\varepsilon^2$ 项，得 $V_g/V_f$ 相同。按共同单位对齐方差后，全部正窗的 $Q$ 相同，由[磁荷恢复 (5)][charge]得场律相同。

## 变号与原格

[远端稿 (1)][remote]给速度可积及零积分。沿流有界时段上，速度上盖可统一用 $C H(X)^\theta$，由[平衡稿 (3)][balance]的移位至多付固定因子。小复扰动时 $V_f$ 和 $Q_X(h)$ 一致离零，故可照[变号稿 (3)–(4)][sign]对系数积分，以 $H^\theta$ 代 $H$。结合恢复性即得相邻倍率版。瞬时版用[中心差稿末节][mark]的论证。

原格与切线的传递在紧支窗上就是[磁荷稿 (3)][charge]及高斯参考标准差与 $R^3g(R)$ 的可比性。原格分母 $\sum f(i/R)$ 与 $R^3 M_f$ 渐近相同。对 Schwartz 尾用正场下 $\ell$ 磁荷的逐站导数至多一，这是 GHS 对远端两点的上盖取极限所得。故去掉 $|i|>DR$ 的尾部，对归一读数的代价由 $C_t R^{-3}\sum_{|i|>DR} f(i/R)$ 上盖，另计标准差的变化，后者由 Wick 与二点可积界一致趋零。指数权的 $\ell$ 本身也可按[远端稿 (5)][remote]的二幂截断定义。这样不必在两枚倍率间共同选一个有限远端观测位置。

[remote]: remote.md
[slab]: slab.md
[sign]: sign.md
[cone]: cone.md
[mark]: mark.md
[balance]: balance.md
[mirror]: ../motion/mirror.md
[addition]: ../../20261211-scale-rigidity/response/addition.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
