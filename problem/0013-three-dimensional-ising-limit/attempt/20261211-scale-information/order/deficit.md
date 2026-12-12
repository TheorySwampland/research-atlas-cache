# 无场竖键响应的远尾差额

ising-04，Lacia。用 [正磁源响应 (1)](response.md) 和 [同格长程有序 (1)](positive.md) 的约定与候选前提。$X_1,X_2$ 是同一实际磁切线、同一单位的两份副本。记
$$
   m(t,h)=\tfrac12 F_h(t,h),\qquad m_t=m(t,0+),\qquad
   b(t)=P'(t),\qquad h>0,\ t>0.
$$
本页的 $m$ 记单层磁化，等于 [可微稿](smooth.md) 的两层总量的一半。仍以 $V=\int X_1 X_2$、$Y=\int(X_1+X_2)$ 表局部竖键和磁源。$\pi_t=\pi_{t,0}$ 为零磁源的自由耗尽，$\pi_{t,+}$ 为 $\pi_{t,h}$ 在 $h\downarrow0$ 的极限。采用 [全域积分](response.md) 记号，设
$$
        B_t=\mathcal R_{V,V}(t,0),\qquad
        T_t=\lim_{D\uparrow\mathbb R^3}
                          \operatorname{Cov}_{t,+}(V_J,Y_D).
$$

## 结论

$\pi_t=(\pi_{t,+}+\pi_{t,-})/2$，其中负号态由正号态整体翻号得到。$m_t^2=G_t(\infty)>0$ 是 [远距同层平台 (1)](positive.md)，且在 $\pi_{t,+}$ 下，每层大立方平均磁化在二次平均下趋于 $m_t$。$m_t$ 随 $t$ 非减。

对 $t\in(0,\infty)$ 上的 Radon 测度有
$$
 \boxed{\begin{aligned}
      0&\le 2\,d m_t - T_t\,dt,\\
      0&\le db(t)-B_t\,dt
                  \le d(m_t^2)-m_t T_t\,dt .
 \end{aligned}}                                                     \tag{1}
$$
$T_t,B_t$ 非负且局部可积。若只关心普通导数，则在几乎每个 $t>0$，
$$
 \boxed{\qquad
    0\le V_{\log}(t)-S_t(0)
       \le t^2 m_t(2m'_t-T_t),\qquad
    V_{\log}(t)=\partial_{\log t}[tP'(t)] .
          \qquad}                                                   \tag{2}
$$
这里 $S_t$ 用 [结构因子 (1)–(4)](../structure.md) 的单位，$S_t(0)=t b(t)+t^2 B_t$。结论将竖键响应的远尾差额上盖到磁化响应的远尾差额，尚未预设任一差额为零。

## 远距平台

由 [正源稿的局部收敛](response.md#局部极限)，正向极限存在且所有翻号偶的磁矩与 $\pi_t$ 相同。局部矩决定性给出所述翻号分解。单层均值由边界盒平均为 $m_t$，GKS 给单调。正号态下的大盒单层平均二阶矩趋于 $G_t(\infty)$，故 $m_t^2\le G_t(\infty)$。另由 [异层平台](positive.md#异层和同层平台相同)，两层平均的差趋于零。下面核对反向。

对固定 $h>0$，
$$
       \lim_{R\to\infty}|D_R|^{-1}
          \log E_{\pi_t} e^{hY_{D_R}}=F(t,h)-P(t).                  \tag{3}
$$
如同 [计数稿 (6)](../particle.md) 的分块，先在较大作用域内，把 $D_R$ 外紧邻的固定厚度带中的竖键撤去，分子和分母各付 $O_{t,h}(R^2)$。再以 [分隔面分块](../gradient/layer.md#分块的面积代价) 将内区与余下外区拆开，费用仍为面积阶。外配分约去，送大作用域、再送 $R$，得 (3)。

由对称性及局部四矩上盖，大盒 $Y_{D_R}/|D_R|$ 在 $\pi_t$ 下有统一四阶矩，其二阶矩趋于 $4G_t(\infty)$。对任意 $0<c<2\sqrt{G_t(\infty)}$，大盒平均超过 $c$ 的概率有严格正的统一下界，由 Cauchy 及翻号得到。(3) 于是至少为 $hc$。送 $h\downarrow0$ 再取 $c$ 的上确界，得 $m_t=\sqrt{G_t(\infty)}$。这也给正号态下平均磁化的二次收敛。未使用纯相的极端性。

## 带磁源四标的细分

在有限铁磁零场图的基础上任加非负磁源 $h$，用一个自由鬼点 $g$ 表示。下标 $h$ 表加源，$0$ 表原图，$Q_h(i,g)=m_i$。写 $B=\sigma_a\sigma_b$，则
$$
 \boxed{\begin{aligned}
  0\le\operatorname{Cov}_h(B,\sigma_c\sigma_d)
       \ \le\ &\operatorname{Cov}_0(B,\sigma_c\sigma_d)\\
          &+m_d\operatorname{Cov}_h(B,\sigma_c)
             +m_c\operatorname{Cov}_h(B,\sigma_d).
 \end{aligned}}                                                     \tag{4}
$$
自旋有任意正系数时各项同次齐次。该式与 [原四标 (2)](../../20261211-tangent-uniqueness/core/bilayer.md) 使用同一组换源，但在两个分量均不接鬼时保留无场四标。

具体地，第一色四源、第二色无源，权除以双无源配分。$a,b$ 分开的两种配对即左侧。若两源根均不接鬼，先给出两根及完整电流。相对于未加场的记录，权比为
$$
                  \exp\{2[p_{H-K}(h)-p_H(h)]\}\le1 ,
$$
其中 $H$ 是原图，$K$ 为两根并集，$p$ 为有限图对数配分相对零磁源的增量。由 GKS 沿磁源积分给出上盖，故这部分至多为无场协方差。

若配对为 $ac\mid bd$，且 $bd$ 根触鬼，先给出 $ac$ 的完整根 $L$。在余图中 $bd$ 接鬼的未归一质量按该图双无源归一后等于 $Q_{H-L,h}(b,g)Q_{H-L,h}(d,g)$，由通鬼路径换源。后一项至多为 $m_d$。将剩下的 $Q_{H-L,h}(b,g)$ 乘回 $ac$ 根权，正是三磁标加鬼点时的 $ac\mid bg$ 权。另一种配对的同类项与它合计为 $m_d\operatorname{Cov}_h(B,\sigma_c)$。余下两项交换 $c,d$ 即可。重合标号沿所在分量使用空路径。

## 只在远处用四标上盖

由 [正磁源响应 (1)](response.md)，在开正象限
$$
         F_{tt}=\mathcal R_{V,V}(t,h),\qquad
         2\partial_t m=\mathcal R_{V,Y}(t,h).
$$
将 (4) 用于物理竖键，并取有限格到固定域再自由耗尽。在 $J$ 读第一枚竖键，在任意固定有界 $U$ 读第二枚，得
$$
   \operatorname{Cov}_{t,h}(V_J,V_U)
       \le\operatorname{Cov}_{t,0}(V_J,V_U)
                             +m(t,h)\operatorname{Cov}_{t,h}(V_J,Y_U).
                                                                    \tag{5}
$$
传递时带均值因子的项可用下列办法。有限图磁源下，逐点 $m_i$ 有统一上盖，竖键与一个磁标的截断由 GHS 上盖到两份磁截断之和乘常数，因此对固定 $J$ 积分后，在第二端点有常数上盖。有限图在固定盒取极限时，均值在位置的一次范数收敛，来自 [固定域重叠](../relative/continuity.md#有界域和自由耗尽) 的同一磁矩展开。亦可先截断指数的 Taylor 项，对余项以 Cauchy 和加大剂量估计。自由耗尽时非负均值核单调取极限，得到 $m(t,h)$，故替换均值因子的误差消失。其它项均为局部混合矩。

对大盒 $D_L\supset J$，分别以 $B_L(t,h),T_L(t,h)$ 表第二测试取 $V_{D_L},Y_{D_L}$ 的两份协方差。先用 (5) 于 $D_{L'}\setminus D_L$，让 $L'\to\infty$。截断均非负，故
$$
  0\le F_{tt}(t,h)-B_L(t,h)
       \le B_t-B_L(t,0)
            +\partial_t m(t,h)^2-m(t,h)T_L(t,h).                    \tag{6}
$$
$h\downarrow0$ 时，$F_t(t,h)\to b(t)$，$m(t,h)\to m_t$，两者局部有界。用紧支光滑非负的 $t$ 测试，正磁源下 $\partial_t m,\partial_t (m^2),F_{tt}$ 各自趋于相应分布导数。固定 $L$ 的局部项可用支配收敛，$B_L(t,h)$ 趋于 $B_L(t,0)$，$T_L(t,h)$ 趋于 $\pi_{t,+}$ 的截断。特别下界 $F_{tt}\ge B_L$ 和 $2\partial_t m\ge T_L$ 先给出 (1) 两条下盖和 $B_t,T_t$ 局部可积。再传递上式并令 $L\to\infty$，得 (1) 第二行的上盖。取绝对连续部分，由单调函数几乎处处可微和 [结构因子 (3)](../structure.md) 的大盒识别得到 (2)。

**边界。** 若正号态中磁化对竖键的改变完全由全空间的局部响应积分给出，则 (1) 消去竖键响应的相应差额。仅凭无场磁化有正平台、或磁化右极限在某一点存在，还不能使用这个前件。
