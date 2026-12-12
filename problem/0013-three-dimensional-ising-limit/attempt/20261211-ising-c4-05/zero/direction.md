# 背景虚源可穿过切面的方向导数

ising-05 · Lacia。候选。接[复鞅差](martingale.md)、[正钉覆盖](cover.md)和[清环稿](barrier.md)。令 $v\ge0$ 在全图首根前，取任意 $w\ge0$，所有导数均指在 $v$ 处沿 $w$。两者均为有限站表。以 $E$ 记实零场均值，记
$$
 \Phi_T(v)=\arg E[e^{\mathrm i \sigma(v)}\mid\sigma_T=+],\qquad
 D_T(w)=\partial_w\Phi_T(v),\qquad
 J(v)=\ell(\sin\sigma(v))/E e^{\mathrm i\sigma(v)} .
$$
提升沿 $tv$，方向导数只须在终点取局部分支。$J$ 用于原格。$T$ 可以与 $v$ 相交，$w$ 也可与 $v$ 相交。

## 有限图

[正钉覆盖 (1)](cover.md) 对这里的 $\Phi_T,D_T(w)$ 成立。有限实场 $h$ 时只把 $D(h)$ 改为 $\sum_i w_i\Re m_i(h+\mathrm i v)$，其余证明逐行不变。将 $h$ 提到无穷时，所钉的 $v_i$ 在提升中保留直接相位，所钉的 $w_i$ 在方向导数中保留直接增量。

[复鞅差 (1)、(7)](martingale.md) 在 $w$ 不碰记录集 $P$ 时同样成立，使用 $A_T=E[e^{\mathrm i\sigma(v)}\mid\sigma_T]/E e^{\mathrm i\sigma(v)}$、$V_T=\partial_w U_T$、$Q=-\partial_w\log E e^{\mathrm i\sigma(v)}$、$X_T+\mathrm iY_T=a_{w,T}$ 和 $\Gamma_{y,w}(\mathrm i v)$。这里允许 $v$ 碰到 $P$。确实，记 $G'=G-T$，则 $A_T$ 比原来的余图比值多一个相位
$$
                 \exp\!\left(\mathrm i\sum_{j\in T} v_j\sigma_j\right).
$$
准确地，记 $a(\xi)=\sum_{j\in T}v_j\xi_j$，在余图取 $A^*(h)=Z_{G'}(h+\mathrm i v)/(Z_{G'}(h) Z_{G'}(\mathrm i v))$，则
$$
             A_T(\xi)=\frac{e^{\mathrm i a(\xi)} A^*(h(\xi))}
                    {E[e^{\mathrm i a(\sigma_T)} A^*(h(\sigma_T))]} .
$$
分母为全图与余图的正特征函数之比，真实平均取原无场边际。余图全正作用的相位加上 $\sum_{j\in T}v_j$ 恰为 $\Phi_T(v)\le\Phi_P(v)\le B$。两项各自非负，余图上原有扇形证明保持。沿图样向上改变，新增相位的实值提升也非减。可把图样各坐标从 $-1$ 连续增到 $1$，相应邻场与直接相位同时线性变化，记 $\theta=\arg A_T$、$\omega=\log|A_T|$，则 $\theta'\ge0$ 且 $|\omega'|\le\tan(4B)\theta'$。由
$$
 U_T'\ge L_T(1-\tan B\tan(4B))\theta',\qquad
     |L_T'|\le L_T(\tan B+\tan(4B))\theta'
$$
直接得 $\Delta U_T\ge0$ 及 $|\Delta L_T|\le C B\Delta U_T$。这也给出未压壁时同一递增性的直接证明。新增相位不依赖 $w$ 方向，$\Delta X_T,\Delta Y_T$ 的比较及整份复鞅差均未变。

## 格上小盒

用[清环稿](barrier.md)的原格记号。取充分小的固定 $\alpha$，足够大的整数尺度 $s$。令 $A\subseteq Q_{\lfloor\alpha s\rfloor}(x)$，$S=\partial Q_l(x)$，$s/8\le l\le s/4$。若 $w$ 支在 $Q_l(x)$ 外，$\Phi_A,\Phi_S\le B\le1/32$，则
$$
 \boxed{\quad D_A(w)\le C g_s DJ(v)[w]+ C B^2 D_S(w).\quad}              \tag{1}
$$
这里 $v$ 在 $Q_l(x)$ 内外及其壁上均可非零。有限图先在充分大的格上证明相位估计，再按[清环稿的耗尽约定](barrier.md#远端与单站)取极限。

应用正钉覆盖得 $\Phi_{A\cup S}\le 2B$。由最近邻 Markov 性，在复倾斜下给定 $S$ 后，$\sigma(w)$ 的条件均值不受 $A$ 上的进一步钉扎影响。此处只需有限图上将实条件律分解，乘入指数后各自正规化。所有条件配分均非零。故
$$
 a_{w,A}(+)= E\!\left[
       \frac{A_{A\cup S}}{A_A(+)}\,a_{w,S}
                            \,\middle|\,\sigma_A=+\right].
$$
比值在此条件下均值一，实部为 $1+O(B^2)$，虚部为 $O(B)$。先从两边减去 $\mathrm i Q$，再取实部。由 $\|X_S\|_\infty\le D_S(w)$、$\|Y_S-Q\|_\infty\le C B D_S(w)$，
$$
 \begin{aligned}
    D_A(w)&\le E[X_S\mid \sigma_A=+]+C B^2D_S(w)\\
          &\le E[H_S\mid \sigma_A=+]+C B^2 D_S(w).
 \end{aligned}
$$
第二行用[复鞅差 (4)](martingale.md)给出的 $\|X_S-V_S\|_\infty\le C B^2D_S(w)$，再以 FKG 得 $E[U_S\mid\sigma_A=+]\ge0$。用[清环稿 (5)–(6)](barrier.md#小盒内部和外壁)于方向 $w$，其中 $\Gamma_{y,w}(\mathrm i v)/G(0,y)\to DJ(v)[w]$。该稿实零场比较只需在小盒内取任意集合全正的事件，故得 (1)。

无论 $v$ 是否落在 $x$ 上，$\Phi_{\{x\}}\le1/32$ 时还有
$$
                   D_{\{x\}}(w)\le C DJ(v)[w].                     \tag{2}
$$
对 $w$ 在 $x$ 外的部分用[清环稿 (3)](barrier.md#远端与单站)的单次揭示证明。$x$ 处的部分左侧为 $w_x$，右侧用 $DJ(v)[w]\ge\sum_j w_j$。不需有其他无源站。

## 一个已有小相位的邻域

取 $Q_R(x)$ 上任意非负虚背景，盒外也可有虚源。若 $\Phi_{Q_R(x)}\le\epsilon_*$，且 $w$ 支在其外，则
$$
   D_{Q_{\lfloor R/2\rfloor}(x)}(w)\le C g_R DJ(v)[w].
                                                                    \tag{3}
$$
取[清环稿 (7)–(8)](barrier.md#随磁荷收缩的清环)的可用盒，改 $d_y=R-|y-x|_\infty$，省去时间收缩。每个可用 $P_{y,s}$ 及其外壁 $S$ 均在 $Q_R(x)$，故已有相位小。以 (1) 代入清环稿 (4)，以 (2) 处理有界尺度，正钉覆盖使用已知总相位的版本。同取 $D_{P_{y,s}}(w)/g_s$ 的最大值，$\epsilon_*$ 充分小时可以吸收 $C\epsilon_*^2$ 项。半盒由固定枚 $s\asymp R$ 的可用盒覆盖，小 $R$ 用有限单站，得到 (3)。

仅在一张壁上知道相位小，仍需在它附近找到足够的辅助壁才能用 (1)。这里没有用给定虚背景穿过盒时可能失效的恒等式 $V_A(+)=E[V_S\mid\sigma_A=+]$。
