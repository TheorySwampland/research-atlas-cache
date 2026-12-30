# 固定平台的指数抵消与全律恢复

在[局部速度](local.md)的前提上另用 t13s 的[正场质量隙 (6)、(12)](../../20261211-tangent-uniqueness/entropy/mass.md)。以下候选推导的所有尺度取正实宽度 $R$，使用同一固定非负非零 Schwartz 探针的方差一单位 $u_R$，固定同一热单位窗 $\phi$。记 $\lambda_R=L(X_R(\phi)^2)$，$\alpha>1/2$ 为滑动幂中 $g_R/g_r\lesssim (r/R)^\alpha$ 的一侧，设
$$
                    p=3-\alpha,\qquad \delta=1/p>2/5 .
$$
$G_e=E\varepsilon$，$\varepsilon=\sigma_0\sigma_{e_1}$。平台指非负光滑紧支体窗 $v$，在零点的某邻域恒等于一。对 $t>0$ 定
$$
  D_R(v;t)=\frac{\lambda_R}{u_R}
       \frac{E_{tX_R(v)}\varepsilon-G_e}{E_{tX_R(v)}\sigma_0},
                  \qquad
       F_R(v,w;t)=\frac{D_R(v;t)-D_R(w;t)}t .                       \tag{1}
$$
两份平台只须在共同的小球内恒等于一。取 $v\ge w$ 时，由[实流 (1)](real.md)有 $F_R\ge0$。

## 结论

有 $c,C>0$ 与充分大的 $t_0$，仅依赖固定窗、单位及所用上游界，使
$$
              |F_R(v,w;t)|\le C e^{-c t^\delta}
                        \qquad(t_0\le t\le 2R^p).                 \tag{2}
$$
若沿一列得到磁切线 $X$，则 $F_R(v,w;t)$ 在每个 $t>0$ 有极限 $F_X(v,w;t)$，沿该列全部固定 $t$ 同时成立。特别极限遵守无限上端的 (2)。而且
$$
   \boxed{\quad
     \text{Comparator C}\quad\Longleftrightarrow\quad
     F_R(v,w;1)\text{ 对每对平台有全宽度极限。}\quad}                \tag{3}
$$
只用 $v\ge w$ 的有序对亦可。两张不同的实际切线一旦在某个平台校正量上不同，(2) 会迫使[频谱中许多次换号](alternation.md)。这里没有把实轴上的函数正号换成留数的正号。

## 平台中央的两个远端误差

取 $a>0$ 足够小使两片平台在 $B_{4a}$ 恒为一。对大 $R$，两份实场均在 $B_{3aR}$ 取齐次值 $H=t u_R/R^3$。先设 $H$ 在固定小区间 $(0,H_0]$。取 $s=(H m(H))^{-1/3}$。按[局部速度 (4)](local.md)前的估计，$H\asymp1/(s^3g_s)$。令 $t_0$ 足够大，则在所用范围内
$$
                R/s\ge c t^{1/(3-\alpha)},\qquad R/s\gg1/a .
$$
确实 $t\asymp(R/s)^3 g_R/g_s$，$s\ge R$ 时此数有统一上界。

两份场在 $\partial B_{\lceil s\rceil}$ 上的自旋记录总变差不超过 $C e^{-c R/s}$，与齐次 $H$ 场比较亦然。具体在该层与 $\partial B_{\lfloor2aR\rfloor}$ 之间用[质量隙稿](../../20261211-tangent-uniqueness/entropy/mass.md)末节的全图样对数赔率估计。该估计先把两端各接为一点，以 (6) 化为物理分歧簇穿越，再在中间完整格环带用 (12)，粗胞的多项式费用吸收进指数，最后按全正、全负四角的有序表回到任意图样。给定外层后两图内部条件律相同，故该赔率上盖直接控制任意外层混合之间的总变差。只在共同的正场带内使用质量隙。

给定这张内层，$E\sigma_0$ 一致为 $O(g_s)$，由零场正边界单臂和 DSS 积分 $H\sum_{B_s}G\lesssim g_s$。$E\varepsilon-G_e$ 一致为 $O(p_s)$，见[局部速度 (2)](local.md)。故两读数与各自齐次场值的差分别为
$$
                 O(g_s e^{-c R/s}),\qquad O(p_s e^{-c R/s}).
$$
齐次磁化可比于 $g_s$，于是两速度的差至多 $C(\lambda_R/u_R)(p_s/g_s)e^{-cR/s}$。由 $\lambda_R/u_R\asymp g_R/p_R$ 与热幂比较，指数前的因子仅是 $R/s$ 的固定多项式，证明此段的 (2)。

若 $H>H_0$，质量隙只需固定宽度的下盖场。可取固定的充分大 $s_0$ 使 $H_0s_0^3g_{s_0}$ 有正下界，内壁取 $\partial B_{s_0}$。同一论证给总变差 $C e^{-cR}$，中心的条件读数本来有界，磁化由非负场和中心场 $H$ 下盖为 $\tanh H_0$。$(\lambda_R/u_R)$ 至多为 $R$ 的固定幂，$t\le 2R^p$ 保证 $R\gtrsim t^\delta$。故仍得 (2)。后二步没有要求 $R,S$ 两宽度相互可比。

## 极限与小平台

$D_R(v;t)$ 的极限是
$$
                 D_X(v;t)=
   \frac{J_X(0;t v)}{ E[X(0)e^{t X(v)}]} ,                         \tag{4}
$$
$J_X$ 使用与[热方向 (2)](thermal.md)相同的单位。分母的点插入按[局部速度 (5) 之后](local.md)说明的展开取值。分母在实正轴非零，(4) 也适用于任意非零非负光滑紧支窗。它在 $t\downarrow0$ 时为 $O_v(t)$。这些事实证明 C 蕴涵 (3) 右端。

反过来设所有有序平台对都给相同极限，取两枚切线 $X,Y$。对任意固定非负非零紧支光滑 $f,g$，支撑各自避开零。取中心小平台 $a_\epsilon$，支在 $B_\epsilon$，$0\le a_\epsilon\le1$。在 (3) 右端分别用 $(a_\epsilon+f,a_\epsilon)$ 与 $(a_\epsilon+g,a_\epsilon)$，两式相减。由[热插入重叠源的费用 (4)–(6)](../../20261211-tangent-uniqueness/thermal/insertion.md)及磁点插入的 Wick 估计，送 $\epsilon\downarrow0$ 得
$$
        D_X(f;1)-D_X(g;1)=D_Y(f;1)-D_Y(g;1).
$$
只对含有 $f$ 或 $g$ 的两项取小平台极限，其分母不退化。再把 $g$ 换成 $t g$ 并送 $t\downarrow0$，可知 $D_X(f;1)=D_Y(f;1)$。

## 先送测量点到远端，再拉开两份源

写 $Q_X(f)=\mathcal L_X(e^{X(f)})/E e^{X(f)}$，$H_X(f)=\Lambda_X(e^{X(f)})/E e^{X(f)}$，分别是 t13s 的[磁荷](../../20261211-tangent-uniqueness/transport/charge.md)与[远端热荷](../../20261211-tangent-uniqueness/thermal/charge.md)。对于任意固定 $f,g$ 非负非零光滑紧支，沿共同平移有
$$
        \frac{D_X(\tau_y f;1)}{D_X(\tau_y g;1)}
                 \longrightarrow
                  \frac{H_X(f)/Q_X(f)}{H_X(g)/Q_X(g)}
                           \qquad (|y|\to\infty).                  \tag{5}
$$
确实按[双窗稿 (4)](twin.md)的单盒版本，在宽度 $R$ 上放置 $\tau_y f$ 与 $\tau_y g$ 两种源，分别使用 (4)。盒直径为 $O_{f,g}(R)$，端距约 $|y|R$。除以各自磁、热首项后，两个自然单位 $u_R$ 和 $1/p_R$ 下的绝对余项均为 $O_{f,g}(|y|^{-\eta})$。先取 $R\to\infty$，再取 $|y|\to\infty$。$Q,H$ 在非负非零源处严格正，线性项、二次项及正性分别见上述两稿。故两份共同的远距因子相消。格平移可取最近的整数向量，把连续窗平移 $O(1/R)$ 的差先在固定 $y$ 处用插入传递消去。

因此 $H_X/Q_X$ 与 $H_Y/Q_Y$ 在正窗上至多相差共同因子。用 t13w [多盒式 (4)](../../20261211-scale-rigidity/response/addition.md)，记 $A_X(y)=\Lambda_X(X(0)X(y))\to\infty$，则
$$
        \frac{H_X(f+\tau_y f)}{Q_X(f+\tau_y f)}
                   =\tfrac12 A_X(y) Q_X(f)(1+o(1)).
$$
对 $g$ 同样，取比值再送远得 $Q_X(f)/Q_X(g)=Q_Y(f)/Q_Y(g)$。把 $g$ 换为 $t g$ 后用 $Q_X(tg)/t\to\int g$，即得两磁荷完全相同。按磁荷恢复与[紧性、换单位](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)，得到全部正实格距和任意正单位下的 C。尚缺 (3) 右端。
