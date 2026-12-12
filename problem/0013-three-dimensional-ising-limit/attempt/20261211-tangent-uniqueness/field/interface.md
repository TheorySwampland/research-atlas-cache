# 磁压的局部误差与阶梯窗的面积项

沿用[高尾选择稿](pressure.md)的假设。有限支撑实站场 $h$ 下的对数矩母函数记为 $\mathcal K(h)=\log E_0 e^{\sum h_i\sigma_i}$。$P$ 为每站齐次压力增量，$C_H(i,j)$ 表示任意实场 $H$ 下的截断协方差，$\Gamma_s(i,j)$ 表示齐次场 $s$ 下者。

## 场值分层的精确式

对非负 $h$，
$$
 \begin{aligned}
  D(h)&:=\sum_i P(h_i)-\mathcal K(h)\\
      &=\sum_i\int_0^{h_i}\left[m(s)-m_i(h\wedge s)\right]ds\\
      &=\sum_{i,j}\int_0^{h_i} (s-h_j)_+
            \int_0^1 C_{h\wedge s+u(s-h)_+}(i,j)\,du\,ds .          \tag{1}
 \end{aligned}
$$
这里 $h\wedge s$ 是逐站截到 $s$。第一步沿截断高度 $s$ 求导，第二步从截断场线性补到齐次场。可以先只把一个大盒内的场补到 $s$。无限和等式也可从 $u\ge\epsilon>0$ 积分得到，这时背景至少 $\epsilon s$，GHS 和齐次正场的磁化率可和性支配导数。$u\downarrow0$ 时 Gibbs 态收敛到给定场的唯一态，由临界零场唯一性和 [DSS](https://arxiv.org/abs/2107.09243) 即得。再用非负收敛即可。公式也适用于绝对可和的非负场，第一步逐项导数的积分由 $\sum_i h_i$ 支配。符号任意时 $\mathcal K(h)\le\mathcal K(|h|)$，由零场磁矩非负。

由 GHS，(1) 中的截断二点至少为 $\Gamma_s(i,j)$，再以 $\Gamma_{h_i}$ 从下替换，得到
$$
         D(h)\ge D(|h|)\ge \frac12\sum_{i,j}
               (|h_i|-|h_j|)_+^2\,\Gamma_{|h_i|}(i,j)
                                  \qquad(h\text{ 任意实}).         \tag{2}
$$
下界从真实齐次有场二点直接给出。正源的上界需要控制接近界面的非齐次协方差。

## 固定阶梯窗的面积上下界

取任意固定非零有界阶梯窗 $f$，其支撑划分为有限个互不重叠的轴平行长方盒，允许接面、允许各盒上取不同符号。取半开惯例，忽略零体积的盒。设 $0<\lambda\ll1$，选 $r$ 使 $\lambda A_r\asymp1$。当 $R/r$ 充分大，
$$
           D\big((\lambda f(i/R))_i\big)\asymp_f (R/r)^2 .         \tag{3}
$$
因此对每枚切线 $X$，$t$ 充分大时
$$
              \int \Pi_X(t f(x))\,dx-K_X(t;f)
                                \asymp_f \Pi_X(t)^{2/3}.            \tag{4}
$$

为证下界，选一枚非零盒在外部的暴露面上一块固定正面积矩形。可取沿第一坐标最靠外的非零盒。跨这块面的两侧，以 $\theta r$ 为距离尺度，内侧 $i$ 有至少 $c_\theta R^2 r$ 个，外侧与之相配的 $j$ 对每个 $i$ 至少有 $c_\theta r^3$ 个，满足 $|i-j|_\infty\le\theta r$。在这些点有
$$
       \Gamma_{\lambda |f(i/R)|}(i,j)
          \ge G(i,j)-m(\lambda\|f\|_\infty)^2\ge c q(r).
$$
第一步用 GKS。因 $m(\lambda\|f\|_\infty)\lesssim_f\sqrt{q(r)}$，取 $\theta$ 小可用 $q(\theta r)\gtrsim q(r)/\theta$ 得末步。代入 (2) 给 $c_f\lambda^2 R^2 r^4 q(r)\asymp_f (R/r)^2$。

为证上界，先看一枚边长 $\asymp_f R$ 的长方盒 $V$。在 $V$ 中删去距边界 $\le r$ 的带，剩余 $V^-$。任取仅在 $V^-$ 上的非负函数 $F$ 与仅在 $V$ 外的非负函数 $H$，都取有界时有
$$
   \left|\log\frac{E(F H)}{E F\,E H}\right|\le C_f (R/r)^2           \tag{5}
$$
（分母为正）。确实，按 Markov 性只须比较两张邻边界的自旋图样。一张边界可划成 $O_f((R/r)^2)$ 枚径 $\delta r$ 的面片。对每枚面片和另一整面组分别接线，零场相关上盖为 $C\sqrt\delta$，由[两区接线界](../fk/mixing.md)套用到以面片为心的完整盒。取固定 $\delta$ 足够小。再用[有背景场的端面赔率 (5)–(7)](../harnack/transfer.md)，逐片相加对数赔率，给 (5)。按有限个格点加大常数也可覆盖小 $r$。

对 $V$ 中任意源，若绝对值至多 $C_f\lambda$，撤掉其边带的代价至多 $C_f R^2r\,\lambda m(C_f\lambda)\lesssim_f(R/r)^2$，只要其余源也在同上界内。逐站场单调性及翻号给该磁化上界。因此两份源分别支在 $V$ 内外时，对数配分相加的误差至多同阶，先撤边带，再用 (5)，最后恢复。这里符号可以混合，外侧的体积没有进入误差。

对单个长方盒及其常源，把同一格盒按各边放大二倍，比较大盒同八个平移副本，逐个用上段。除以大盒体积，代价至多 $C_f/(Rr^2)$。迭代到热力学极限，几何相加，得到单盒总压同体积乘 $P$ 的误差至多 $C_f(R/r)^2$。最后对原来的有限块逐个分离，用同一界即得 (3)。取 $\lambda=t/A_R$，先固定大 $t$ 取格极限。因 $(R/r)^3\asymp R^3P(t/A_R)$，得到 (4)。

对单枚正盒，这还将 $P(h)-P_n(h)$ 的量级确定到两侧的 $1/(nr^2)$，其中 $P_n$ 见[切面稿](../core/surface.md)。对连续高斯窗，[梯度误差](gradient.md)给出量级更小的下一项。
