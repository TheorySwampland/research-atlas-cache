# 外热零空间就是内片资料

沿用[局部时间实现 (1)–(3)](time.md)，另用 t16v [全型域孔估计 (3)](../../../20261211-tangent-uniqueness/shell/stationary/grid.md)、t13v [楔识别 (1)](../../../20261211-ising-kac-fold/modular/wedge.md)、[真面重抽投影 (1)](../../../20261211-tangent-uniqueness/fk/projection.md)及[窄带界 (3)](../../../20261211-tangent-uniqueness/fk/subplane.md)的候选输入。固定一条实际磁切线，不要求存在尺度律端点。

## 结论

$K$ 可取零时面上的闭圆盘、闭矩形或闭半面，$U=\mathbb R^2\setminus K$。对 $f\ge0$ 光滑紧支在 $U$ 内，用上一页的闭型定义 $L_f$。$L^2(\xi_K)$ 取内片线性磁迹的二次空间。则
$$
             \boxed{\qquad
                  \bigcap_{0\le f\in C_c^\infty(U)}\ker L_f
                                  = L^2(\xi_K) .
             \qquad}                                               \tag{1}
$$
特别，若 $F\in\operatorname{Dom}A^{1/2}$ 且真面梯度在 $U$ 上为零，则 $F$ 只读 $K$。更一般地，若存在 $F_n\in\operatorname{Dom}A^{1/2}$ 二次趋于 $F$，且对任意 $V\Subset U$，
$$
                       \int_{\xi\times V}|D F_n|^2\,d\mu\to0,       \tag{2}
$$
亦有同一结论。若 $F_n$ 仅二次弱收敛，可取尾部凸组合改为强收敛，(2) 仍保持。因而任一在 $U$ 的紧子集上有严格正下界的外部速度，其零能读数也只读 $K$，只要其型由全能量型域的闭包或松弛得到。这里对一般速度只断言这一包含，未把不同扩张当成同一个算子。

## 零能产生对易的乘法

设 $F$ 为实二次读数，$F\in\ker L_f$。由 Friedrichs 定义有实 $F_n\in\operatorname{Dom}A^{1/2}$，$F_n\to F$ 且 $\mathcal E_f(F_n,F_n)\to0$。给定 $a\in\mathbb R$，令 $V_n=\exp(i a F_n)$，$V=\exp(i a F)$。对任一有界 $u\in\operatorname{Dom}A^{1/2}$，有
$$
    \mathcal E_f(V_nu,V_nu)^{1/2}\le
          \mathcal E_f(u,u)^{1/2}
                   +|a|\|u\|_\infty\mathcal E_f(F_n,F_n)^{1/2}.      \tag{3}
$$
首先 $V_nu$ 在全型域中，由双点增量的同一三角不等式及
$\langle g,(1-P_t)g\rangle=\tfrac12 E|g(\xi_t)-g(\xi_0)|^2$。局部式 (3) 用[全型域单孔 (3)](../../../20261211-tangent-uniqueness/shell/stationary/grid.md)。给定孔外记录后独立重抽孔内一次，条件方差为相应平方增量的一半。先对这些增量用三角不等式，按 $f$ 加权，再送孔径趋零。允许复数函数，用实虚分量即可。

在 $L_f$ 的闭型中用下半连续性，$V_nu\to Vu$ 给 $\mathcal E_f(Vu,Vu)\le\mathcal E_f(u,u)$。有界全型域包含预测型核，故推广到整个闭型域。再用 $-a$ 即为等距。由极化，$M_V$ 与 $L_f$ 的预解式和酉群均对易，也与[局部时间稿](time.md)中减去有界实乘法后的 $H_{f,O}$ 对易。对复 $F$ 分别用实虚部。这里允许每个 $f$ 用不同逼近列。

## 从楔到内片

取 (1) 左侧的实 $F$。令 $H$ 是与 $K$ 不交的开半面，$W(H)$ 是以它为底的实时间楔。对紧支在 $H$ 的真面有界乘法 $B$ 和满足
$$
                     |t|<\operatorname{dist}(\operatorname{supp}B,H^c)
$$
的时间，$M_V$ 与 $\alpha_t(B)$ 对易。先对支撑在一枚小圆盘的 $B$ 证明，选择较大圆盘 $O\Subset H$ 使相应菱形包含整段平移且有余量，取 $f$ 支在 $H$、在 $\overline O$ 邻域为一。$M_V$ 与 $B$ 本来就对易，再用上节和[局部时间 (1)](time.md)即可。分割小片上的磁指数产生一般有界乘法。时间可正可负。

于是 $M_V$ 与 $\mathcal W(W(H))$ 对易。由[楔识别 (1)](../../../20261211-ising-kac-fold/modular/wedge.md)，它与 $H$ 内每枚有缓冲的真面重抽投影对易。对 $U$ 内任意紧含的小闭方片 $D$，只要可用直线与 $K$ 严格分隔，即可应用。在给定 $D$ 外资料后的二次纤维内，重抽投影是投到一枚严格正向量的秩一投影，由[投影 (1)](../../../20261211-tangent-uniqueness/fk/projection.md)。故 $V$ 不依赖 $D$ 的记录。对可数个 $a\to0$ 取交，亦即 $F$ 不依赖这些记录，
$$
                   F=E[F\mid\xi_{\mathbb R^2\setminus D}].
                                                                    \tag{4}
$$

最后按[楔稿 (5) 的去外片步骤](../../../20261211-ising-kac-fold/modular/wedge.md)说明同时去掉 $U$。先对 $F$ 有界截断。固定大盒，在盒内取宽度 $\delta$ 的方格，选取紧含 $U$ 的格并沿边退缩 $\gamma$。由凸分离，每个闭格满足 (4)，可取稍大参考片。给出其余资料后，有限枚互有正距的格的联合条件律与条件边际积等价，用[片迹条件比较](../../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)。于是可同时去掉这些格。剩余除 $\xi_K$ 外，只有盒外、沿 $\partial K$ 的 $O(\delta)$ 窄带及网格的 $O(\gamma)$ 窄缝。对离真面有正距的一枚紧支体柱测试，给出 $\xi_K$ 后，这些记录的额外信息先令 $\gamma\downarrow0$、再令 $\delta\downarrow0$、最后送大盒边长到无穷而趋零。固定盒内每条曲线长有限，宽 $h$ 时只需 $O(1/h)$ 块，每块费用 $O(h^{2\alpha})$，$\alpha>1/2$。无界半面及盒外用远资料估计。由条件 Pinsker 及体柱测试稠密性得到 $F\in L^2(\xi_K)$。截断可去。

## 内片方向

对只读 $K$ 的有界 $G$，令 $G_t=P_tG$，有 $G_t\to G$ 于二次空间，且 $G_t\in\operatorname{Dom}A^{1/2}$。需说明 $\mathcal E_f(G_t,G_t)\to0$。以下先取 $G$ 为有限个紧含 $K$ 的有界连续片迹柱函数的组合。将 $G$ 读在正高度 $t$，记为 $G^{(t)}$，则
$$
          \langle G,-\mathcal R_3(f)G_t\rangle=0,\qquad
                  \sup_{0<t<1}\|\mathcal R_3(f)G_t\|_2<\infty .     \tag{5}
$$
首式由[法向能量的分片位移 (3)](../../../20261211-ising-c4-05/energy/normal.md)，取不动的面记录并让 $f$ 在其邻域为零即可。第二式用[真面通量 (4)–(5)](../../choice/comparison/flux.md#由守恒达到平面)。$\operatorname{supp} f$ 的水平距离给固定余量，故可在这一支撑上从高度零到一个固定小高度 $s_0$ 逐层用守恒，费用为 $\sum_{j\ge0} C(2^{-j}s_0)^\kappa$，常数不依赖 $t$。具体地，取支撑上的固定有限个小面块，各块宽度远小于到 $K$ 的距离。条件协方差中 $G^{(t)}$ 始终与该块上方 $0<s\le s_0$ 的插入分离，即使 $s=t$ 也允许。故通量稿 (4) 的块估计只需共同的水平缓冲和 $\|G\|_\infty$，(5) 的守恒在该支撑上可直接以紧支测试使用。起点 $s_0$ 的通量有固定壳代表上盖。这证明 (5)。

于是
$$
       \mathcal E_f(G_t,G_t)=
                   \langle G_t-G,-\mathcal R_3(f)G_t\rangle\to0 .
$$
闭型的下半连续性给 $G\in\ker L_f$。这类柱函数在 $L^2(\xi_K)$ 中稠密，零空间闭，得 (1) 的另一包含。对 (2) 亦直接用下半连续性。
