# 在稠密浅柱处只补有限板

**条件证明。** 采用[中转 (2)、(5)](../relay.md)、[线段屏蔽 (1)](../screen.md)、[局部正壁 (2)](flat.md)、[平壁的全记录界](../oscillation.md)、[高度 (1)–(3)](../height.md)。用于[局部极值检验](test.md)。目的是消去[稠密浅柱稿 (2)](../stationary/net.md)中大周期对局部尺度之比的费用。此处只处理全图最浅层附近。下方允许深空洞。把局部补成有限厚度的板，保留板下方未改动的自旋。

## 只用预测的上偏差

先在固定格工作。记 $\mathcal D$ 为正钉集合，它包含某张水平面及以下的全部站，最高处有界。取 $v_s=(0,0,s)$，$T_t=\sigma_{v_t}$，$L_t=\Gamma_+(\sigma_{v_1},T_t)$，并记
$$
 \chi_{\mathcal D}(F)=\lim_{t\to\infty}
          \frac{\operatorname{Cov}_{\mathcal D}(F,T_t)}{L_t},
 \qquad H_{\mathcal D}(P)
    =\chi_{\mathcal D}\left(\frac{\mathbf1_{\{\sigma_P=+\}}}
                   {\Pr_{\mathcal D}(\sigma_P=+)}\right).
$$
单站极限和有限补钉的极限由[高度稿 (1)–(3)](../height.md)给出。全正指标线性张成所有有限表，故第一式存在。送远时先固定全部几何与位置。固定远点的有界格位移不改变极限，见[升高稿末节](../shift.md)。

设 $D$ 为深度 $h\ge0$ 对应的图形正钉集，即所有 $z\le-h(y)$，$y\in\mathbb Z^2$。令
$$
                   W_D(r)=\chi_D(\sigma_{v_r})/g_r.
$$
凡 $\mathcal D\supseteq D$，任意边长至多 $C_1 r$、最高点不高于 $C_1 r$ 的格盒 $Q$，若其水平位置离原点 $O(r)$，则
$$
 \boxed{\quad H_{\mathcal D}(Q)\le C W_D(r),\qquad
     |\chi_{\mathcal D}(F)|\le C W_D(r)\operatorname{osc} F,
                          \quad F\text{ 只读 }Q .\quad}              \tag{1}
$$
盒子可在任意深处，常数与高度总范围及周期无关。第一式先由 GHS 减到 $D$。把 $Q$ 向上平移到离零层 $C_2 r$ 的完整清洁区，同时平移 $D,T_t$，$C_2$ 充分大。平移后的 $D$ 包含原 $D$，故再以 GHS 减回原 $D$。对清洁区的 $Q$ 用中转稿 (5)，在 $C_2 r$ 高度的清洁中转点测协方差，并在上半空间内 Harnack 移回 $v_r$。除以 $L_t$ 送远即得首式。若盒中有已钉站，先比较加入全盒的增量，GHS 对重合部分亦成立。期间的竖直平移量可依赖几何，在 $t\to\infty$ 前固定。

对第二式，令 $V=E_{\mathcal D}[T_t\mid Q]$。FKG 给 $V$ 的最大值在全正记录处取得。于是
$$
       |\operatorname{Cov}_{\mathcal D}(F,T_t)|
                 \le \operatorname{osc}F\, E_{\mathcal D}(\max V -V).
$$
右侧第二因子恰为补全盒的磁化增量。由此无需下偏差的上盖。若仅知 $\mathcal D$ 包含 $D$ 向下平移 $l\le r$ 后的集合，(1) 仍适用，先整体移回，所用高度只变固定倍。

## 一次补钉对局部系数的影响

设 $F$ 为补钉的归一化指标，在含补钉的外壁上预测为 $1+V$，$\|V\|_\infty\le\epsilon$。外壁位于 (1) 所指的小盒中，$T_t$ 在外。则该步容量费用至多 $C\epsilon W_D(r)$。若 $0<\tau\le1$ 固定，$v_{\lfloor\tau r\rfloor}$ 始终有半宽 $c\tau r$ 的清洁盒，且此盒在所用外壁的外部，全部所测位置离原点 $O(r)$，则该步对单站远端配对的影响还满足
$$
   \left|\chi_{\mathcal D\cup P}(\sigma_{v_{\lfloor\tau r\rfloor}})
          -\chi_{\mathcal D}(\sigma_{v_{\lfloor\tau r\rfloor}})\right|
                   \le C\epsilon g_{\tau r} W_D(r) .                \tag{2}
$$
确实把该站换为它在清洁盒壁上的预测 $Z$，范数至多 $C g_{\tau r}$。配对之差是
$\chi_{\mathcal D}(ZV)-E_{\mathcal D\cup P}(Z)\chi_{\mathcal D}(V)$。在两项上用 (1)。这些估计对中途的任意额外补钉保持。

## 有限板

用 $D_r$ 表水平方片 $\{|y|_\infty\le r\}$。给定 $1\le d\ll r$，在 $D_r$ 内每点距某个 $h\le d$ 的位置至多 $d$。令
$$
       u=d/r,\qquad s=\lceil\sqrt{dr}\rceil,\quad
       B_j=D_{\lfloor jr/8\rfloor}\ (j=1,2,3),\qquad
       L=\lfloor r/4\rfloor .
$$
从 $D$ 开始，先在 $B_3$ 加入深度 $s$ 到 $L$ 的整个板，再在 $B_2$ 补齐深度零到 $s$。记结果为 $\widehat D$，保留更深空腔。定义
$$
                       A_D=\chi_{\widehat D}(\sigma_{v_1}) .
$$
则当 $u$ 充分小，
$$
 \boxed{\quad
  A_D\ge1,\qquad W_D(r)\asymp A_D r^3,\qquad
  H_D(\widehat D\setminus D)\le C\sqrt u\, A_D r^3 .
       \quad}                                                       \tag{3}
$$

第一步按边长至多 $s/64$ 切成 $O((r/s)^3)$ 个格胞。每胞周围半径介于 $s/16$ 和 $s/4$ 的整盒环带内，每处距一根长 $d$ 的竖直正线段至多 $C d$。确实近处有 $h\le d$ 的列，它在当前深度处向下延伸。可将完整基面下的硬钉全部保留。按[线段屏蔽](../screen.md)，每胞给外壁后的归一化指标与一之差至多 $C_p(d/s)^p$，$p$ 任意大。故此步的这些范数之和为 $O_p(u^{(p-3)/2})$。

第二步在 $B_2$ 用 $O((r/s)^2)$ 个边长至多 $s$ 的格胞。每胞局部都有深度 $s$ 的平面正壁，向上只多了正钉。其半宽 $c r$ 的局部半盒内，给出侧顶壁后与完整平壁的相应预测相同。由[全记录 (2)](../oscillation.md)及[柱并 (4) 前的正钉扩展](../hull.md)，每胞的归一化指标预测与一相差至多 $C(s/r)^3$。故两步总费用由 (1) 上盖为 $C\sqrt u\,W_D(r)$。若需 (2)，第二步把缓冲改为小固定倍 $\tau r$，总预测费用至多 $C_{\tau}\sqrt u$，第一步的缓冲不变。

现在固定充分小 $\tau>0$。在 $v_{\lfloor\tau r\rfloor}$ 用 (2)、[局部平壁 (2)](flat.md)及[全正壁 (1)](../positive.md)得
$$
 \begin{split}
 \frac{\chi_D(\sigma_{v_{\lfloor\tau r\rfloor}})}{g_{\tau r}}
    &=A_D\,\frac{\chi_+(\sigma_{v_{\lfloor\tau r\rfloor}})}{g_{\tau r}}
                [1+O(\tau^\gamma)]+O_\tau(\sqrt u\,W_D(r)),\\
 \chi_+(\sigma_{v_{\lfloor\tau r\rfloor}})/g_{\tau r}
    &\asymp(\tau r)^3 .
 \end{split}                                                        \tag{4}
$$
局部平壁的相对比较只需以原点为心半径 $c r$ 的内侧是裸正壁，板下的空隙与其它外部结构均允许。左边与 $W_D(r)$ 在固定 $\tau$ 下可比，由上半空间清洁 Harnack。故可吸收误差，得 (3) 的比较和费用。$\widehat D$ 的全体钉站都在 $z\le0$，GHS 补齐完整平面就给 $A_D\ge1$。

## 同时改变外部

若两份图形 $D,D'$ 都满足上述条件，位置和参数相同，且两图逐列深度差至多 $l=o(r)$，容许最高点再向上 $l$ 格，只要 $D_r$ 内两图保持原先最浅点约束，则
$$
                         A_{D'}/A_D=1+o(1)                         \tag{5}
$$
当 $u+l/r\to0$。事实上 (3) 中的比较、费用和 (4) 对 $D'$ 原样成立，唯一调整是清洁区起点改为高度 $l$，此处不用 $A_{D'}\ge1$。用 GHS 将 $D'$ 的 $\chi_{D'}(\sigma_{v_{\lfloor\tau r\rfloor}})$ 夹在 $D$ 的两个相应配对间，两个站高为 $\lfloor\tau r\rfloor\pm l$。由[内区相对投影](../../20261211-ising-kac-fold/extremal/order.md)及[升高稿末节](../shift.md)的小盒预测，固定 $\tau$ 时这两个配对的比为 $1+O(((1+l)/(\tau r))^\gamma)$。由 (4) 及 (3)，先令 $u+l/r\to0$，再令 $\tau\to0$，证明 (5)。

特别，对周期 $P\ge4r$ 的图，可以任次序改变其它周期副本的局部高度至多 $l$ 格，尚未改变的本副本仍有同一个 $A_D[1+o(1)]$。外部高度有界时均先固定全表送远。若有深度无穷的列，先取共同有界截断，费用常数与截深无关。
