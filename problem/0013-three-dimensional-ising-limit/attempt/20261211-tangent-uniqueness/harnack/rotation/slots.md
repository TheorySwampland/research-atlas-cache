# 多条候选割缝恢复同一个外代数

Lacia，t16v。取题定模型的一枚实际磁切线。采用[多面体领圈](belt.md)、[片迹条件比较 (2)–(3)][trace]、t16x [平面纤维 (3)–(9)][split]、[中间因子 (2)][factor]、[欧氏替身 (2)][unit]、07 [纤维稠密 (3)][transfer]和 02 [面割缝 (1)][seam]及其候选输入。两处用到磁滑动幂 $1/2<\alpha\le\beta<3/4$，分别用 $\alpha-1/2>0$ 和平面二点在一条窄带上的积分。这里处理这样的情况，每个小角片内已知两条共同割缝之外的极端实性，但未取角平均的波未必是普通向量。

## 陈述

固定 $t>0$，$D=\{|\mathbf x|>8t\}$ 为零时面外区，用 $\mathcal M$ 表底盘代数。对方向 $\theta$ 写 $x_\theta$ 为沿该方向的空间坐标。设实光滑圆周权 $\chi$ 给出线性读数 $z(\chi)\in\mathcal H$。固定 $0\le\sigma<1/2$，对任何支在长 $\epsilon$ 角弧且
$\|\chi\|_\infty+\epsilon\|\chi'\|_\infty\le1$ 的权有
$$
                     \|z(\chi)\|\le C_t\epsilon^{1-\sigma}.
                                                                    \tag{1}
$$
对任意 $\tau\in(5t/2,7t/2)$，若有限枚底闭盘紧含在 $D$ 内，且在 $\chi$ 支撑的**所有**方向都避开两直线 $x_\theta=\pm\tau$，已知
$$
        \mathcal L_{z(\chi)}(A)
              :=\langle z(\chi),A\Omega\rangle
                    -\langle A^*\Omega,z(\chi)\rangle=0             \tag{2}
$$
于这些盘生成的代数。只要求同一表及同一权用同一个 $\tau$。则
$$
             \boxed{\quad
                \mathcal L_{z(\chi)}(A)=0
              \quad(A\in\mathcal M(D),\ \chi\text{ 任意实光滑}).
                  \quad}                                            \tag{3}
$$
由 t16x [两缝同伦稿末节][homotopy]的外代数识别，得到 $z(\chi)\in V_{16t}$。整个推理在一枚切线上进行。

## 割缝处仍可用全部乘法

固定一段小角弧及 $\tau$。整体权支在其中。对一批其闭盘离全部对应直线有正距的盘，(2) 可将外区 $D$ 中任意零时乘法也加入生成元。先证有限乘积中乘法均为有界 Lipschitz 的光滑片迹柱函数。把角权再分割成 $O(1/h)$ 项，每项长 $O(h)$，相应的 $\|\chi\|_\infty+h\|\chi'\|_\infty$ 共同有界。在每项上将各乘法窗沿中间角的两直线去掉 $C_* h$ 宽的一圈，$C_*$ 只看有限表的空间直径及 $t$，取足够大。剩余乘法在避开直线的开区中，由面乘法生成，故 (2) 可用。删窗的差乘子也许依赖缝外记录，逐点绝对值却至多为常数乘缝内有限个线性磁窗的绝对值和。严格估计时，可在差乘子处按此正上界分解为一枚范数有界的乘子乘该上界；正上界以截断极限读。正上界与原表非乘法的盘代数对易，因为 $h$ 充分小后整个细带与那些盘分离。因此在两种次序的真空向量上，总误差至多常数乘删去的线性窗的二次范数。

每枚所删窗支在有界长、宽 $O(h)$ 的带内，幅度有界。由 $K_X(r)\le C r^{-2\beta}$ 于 $r\le1$，二次范数至多 $C h^{3/2-\beta}$，先积相对位置的纵坐标即可。用 (1) 并对小弧求和，总误差至多 $C h^{3/2-\beta-\sigma}\to0$。固定原角弧和非乘法盘后，由强星稠密和正规性即可加入全部乘法。这个步骤不需要重新起算重抽投影的割缝误差。

## 外环的全部纤维矩阵

选有界开片 $U\Subset V\Subset D$，可用有限矩形组合，写 $u,e,c$ 为 $U,V\setminus U,V^c$ 的记录。取
$$
        \nu_e=\mathcal L(u\mid e),\qquad \rho_e=\mathcal L(c\mid e),
        \qquad
        \theta_c(u)=
          \sqrt{\frac{d\mathcal L(u,c\mid e)}{d(\nu_e\otimes\rho_e)}} .
$$
角度下标与此处记录下标 $c$ 分开。把波函数乘 $\theta_c$，则 Hilbert 空间改按 $d\pi(e)\nu_e(du)\rho_e(dc)$ 积分，真空为 $\theta_c(u)$。该函数有固定双向界。按[中间因子 (2)][factor]，$\mathcal M(D)$ 中任一给定的有限内盘乘积取 $U$ 足够大后，均按 $e$ 在 $u$ 上作矩阵，对 $c$ 不动。因此只需证明 (2) 对所有这类矩阵成立。

给定 $e$，$\theta_c(\cdot)$ 在 $L^2(\nu_e)$ 内本质张成全系，见[纤维稠密 (3)][transfer]。原证明仅需 $\mathcal M(V)$ 中含 $u,e$ 乘法及整片重抽，且真空对更大盘分离；可将 $V$ 包在一枚普通大盘中。取核
$$
          A_e=|f_e\rangle\langle g_e|,\qquad
          f_e(u)=\int H(e,c)\theta_c(u)\rho_e(dc),
                                                                    \tag{4}
$$
其中 $H$ 有界可测，$g$ 同型。于是 $f,g$ 有共同上确界。这些矩阵的线性包在所需矩阵代数中超弱稠密。确实用可数柱表取 $H$，逐纤维稠密，允许乘任意有界 $e$ 系数，故消去这些矩阵的正规泛函逐纤维为零。以下固定 (4)，所用常数可依赖 $U,V,f,g$ 的表示。

## 一条缝的条件密度矩

固定充分大的整数 $n$，在 $(5t/2,7t/2)$ 内选 $n$ 个互异的 $\tau_j$。对宽 $\epsilon$ 的角片，令 $S_j\subset U$ 是其中央角的 $x_\theta=\pm\tau_j$ 两条带在 $U$ 中的部分，带宽取 $C_* \epsilon$，保证所有相应直线在 $U$ 中都位于带的严格内部。只计非空部分，空组保留为常记录。$\epsilon$ 充分小时各组互有固定正距。可把带略加厚成有限矩形的并以免非轴向切片，每组仍可用 $O(\epsilon^{-1})$ 个直径 $O(\epsilon)$ 的块分割。记 $s_j$ 为相应记录，$\nu_j$ 为给定 $e$ 的边际。

在外围缓冲内围住 $U$ 取一枚三维厚壳，记两半为 $y,y'$。它到 $U$ 有固定正距，水平截面处在 $V$ 内，且 $c$ 在其外侧。为每个 $S_j$ 另取一枚厚壳 $Y_j$ 包围它，内外余量固定，所有小壳互不交且内含于前述厚壳内侧。选取可对角片一致。具体按 $U$ 到 $V^c$ 的距离及 $\tau_j$ 的最小间距，取更小的固定格宽，用覆盖所需线段的有限立方并集加厚两次。外壳也用覆盖 $U$ 的立方并集加厚两次，允许孔洞。由[多面体领圈](belt.md)和[开壳分隔][open]，这些厚壳有通常内外分隔。也可用其后验报告的证明直接对任意一组内外有界柱检验取条件独立，报告只在厚壳中，固定柱函数靠近壳面时留出更薄的一层。

写
$$
       k_j(s_j;Y_j)=
            \frac{d\mathcal L(s_j\mid e,Y_j)}{d\nu_j}(s_j).
$$
有固定 $C_n$ 使几乎处处
$$
       \int |k_j-1|^2\,d\nu_j\le C_n\epsilon^{2\alpha-1},
                \qquad k_j\le C_n .                                \tag{5}
$$
第二式用 $S_j$ 到 $Y_j$ 的固定间隔，按固定大块作[片迹条件比较][trace]。第一式需对 $Y_j$ 几乎处处统一。将 $s_j$ 顺次按细块给出，给定 $e$ 和此前细块后，每份新条件密度比落在 $e^{\pm C_n\epsilon^\alpha}$ 内，条件平均为一，故条件平方平均至多 $1+C_n\epsilon^{2\alpha}$。固定 $Y_j$ 后在基准条件律中从最后一块往前积分，得
$\int k_j^2 d\nu_j\le (1+C_n\epsilon^{2\alpha})^{C_n/\epsilon}$，即 (5)。每步的共同条件只有平面记录，$Y_j$ 作为另一组目标，无须在已给其它三维壳后再用赔率。切口和 $e$ 的图样取有限矩形组合即可，厚壳可删去零时层，体场仍给出整份资料。

## 用交错和消去单独的缝

对 $I\subset\{1,\ldots,n\}$ 取
$$
       r_I=\frac{d\mathcal L(s_I\mid e)}{d\bigotimes_{j\in I}\nu_j},
       \qquad
       A_{I,e}\xi=f_e\,r_I(s_I)
                          E_{\nu_e}[\bar g_e\,\xi\mid s_I].
                                                                    \tag{6}
$$
$I=\varnothing$ 时即原矩阵。所有 $r_I$ 一致有界，由固定正距及[片迹条件比较][trace]。$A_I^*$ 只须交换 $f,g$。

若 $I\ne\varnothing$，取其中一个 $j$。除去所有 $i\in I$ 的 $S_i$ 后，在余下的 $U$ 内允许任意紧小盘代数，另有全部 $V$ 内乘法，由第一节于 $\tau_j$ 得到这些生成元上的 (2)。它们生成 $A_I$。具体在上述纤维中，$U\setminus\bigcup_{i\in I}S_i$ 中的小方片更新，给定余部后投到该方片上的一枚严格正向量，且对 $c$ 不动。与 $V$ 内乘法对易的算子是逐 $u,e$ 的 $c$ 矩阵，与小方片更新对易迫使该矩阵逐项只读 $s_I,e$，按[面割缝证明][seam]中退格、余下边带信息趋零的步骤即可。这里余部的边界为有限条线段，$\epsilon$ 已固定。故该算子与 (6) 对易，由双对易子得到所称生成。此步用到缝内的乘法，未要求缝内的重抽。

有
$$
    \boxed{\quad
      \left\|\sum_I(-1)^{|I|}A_I\Omega\right\|
       +\left\|\sum_I(-1)^{|I|}A_I^*\Omega\right\|
                    \le C_n\epsilon^{n(\alpha-1/2)} .
           \quad}                                                  \tag{7}
$$
说明检验 $g$ 的特殊选择。由 t16x [欧氏替身证明][unit]及[两半壳 (5)–(8)][split]，有有界正函数 $a_e(u;y)$，使每个 $\theta_c(u)$ 可写成这些函数的积分，积分密度相对于 $\mathcal L(y\mid e)$ 一致有界。且
$$
          a_e(u;y)a_e(u;y')\,d\nu_e(u)
             = c_e(y,y')\,d\mathcal L(u\mid e,y,y')
$$
其中 $c_e$ 有界。确实以 $k$ 为给定 $u,e,c$ 后半壳 $y$ 对给定 $e$ 后的密度，$\theta_c k$ 按上下半壳的条件后验分解为 $c_{e,c}(y)a_e(u;y)$。所需共同双向界只靠 $u$ 到外壳及外壳到 $c$ 的固定分隔和有限分块，故原单壳证明对本处几何不变。$y,y'$ 的条件联合律与给定 $e$ 的边际积双向有界，以上只在几乎处处的独立两份半壳上使用。因此 $\bar g_e(u)\theta_c(u)\,d\nu_e$ 是这些条件概率的有界复混合，所有子表 $I$ 共用同一混合。

给定 $e,y,y'$ 及全部 $Y_j$ 后，$s_j$ 互相独立，条件密度各为 $k_j$。这是各小厚壳的分隔，$e$ 在每一壳内外及壳中分开给出，平面中壳内部分只改变该壳的条件概率。故将同一份复混合再按小厚壳分解，记结果为 $d\tau_{e,c}$，其总变差至多共同常数。推到 $s_I$ 后，对 $\bigotimes_{j\in I}\nu_j$ 取密度，两边恰为
$$
     r_I E_{\nu_e}[\bar g_e\theta_c\mid s_I]
                =\int\prod_{j\in I} k_j(s_j;Y_j)\,d\tau_{e,c}.
$$
交错和给 $\prod_j(1-k_j)$。其在 $\bigotimes_j\nu_j$ 下的二次范数至多 (5) 的平方根之积，实际联合密度 $r_{\{1,\dots,n\}}$ 只付常数。再用 $f$ 的上确界及交换 $f,g$ 得 (7)。

固定 $n$ 使 $n(\alpha-1/2)>\sigma$。把整圆周权分成 $O(1/\epsilon)$ 份，在每份用 (6) 的所有非空表及 (2)。由 (1)、(7)，原矩阵的配对绝对值至多 $C_n\epsilon^{n(\alpha-1/2)-\sigma}$，送 $\epsilon\downarrow0$ 即为零。对 (4) 的稠密族和任意有界外部有限表得到 (3)。

**边界。** 本页只用普通角平均波的精确开区零值。没有把总变差随角尖度增长的近似交换误差当作精确零，也没有在变化切线上取条件密度或升级为强紧。

[trace]: ../../fk/subplane.md
[open]: ../../box/markov.md
[split]: ../../../20261211-ising-kac-fold/modular/split.md
[factor]: ../../../20261211-ising-kac-fold/modular/factor.md
[unit]: ../../../20261211-ising-kac-fold/modular/selection.md
[transfer]: ../../../20261211-ising-c4-07-radial-comparison/massless/transfer.md
[seam]: ../../../20261211-ising-c4-02-entropy/phase/seam.md
[homotopy]: ../../../20261211-ising-kac-fold/mirror/homotopy.md
