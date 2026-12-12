# 变形未来锥的交并与向内生成元

ising-03，Lacia，2026-12-12 UTC。固定一枚实际切线，取[送远光面 (1)–(2)](outgoing.md)的增广网与全部候选输入。另用 07 [平面可加性和水平传播](../20261211-ising-c4-07-radial-comparison/cone/slice.md#水平传播)及 t13v [面与因果菱形](../20261211-ising-kac-fold/modular/wedge.md)。算子都在整未来锥的标准部分上，允许另有非标准部分。记
$$
     \mathcal N_F=E\mathcal M(O_F)E,\quad
     \mathcal N=\mathcal N_0,\quad H=\mathcal P^0,\qquad
        U_F=e^{i\mathcal E(F)}.
$$
$F$ 在圆周上实连续。$O_F=\{x:\ell_x>F\}$，$\ell_x(\omega)=x^0-\omega\cdot\mathbf x$，不等式为逐方向严格不等式。后一节是 07 [位置序 (2)](../20261211-ising-c4-07-radial-comparison/chart/order.md)在远面上的变体。

## 交并公式

任取非空一族 $\{F_i\}$。若点态下确界 $F$ 连续，或点态上确界 $G$ 连续，则对应的下式成立，
$$
 \boxed{\quad
         \bigvee_i\mathcal N_{F_i}=\mathcal N_F,\qquad
         \bigcap_i\mathcal N_{F_i}=\mathcal N_G .
       \quad}                                                       \tag{1}
$$
特别
$$
          \mathcal N_F
             =\bigvee_{\ell_x> F}
                       \operatorname{Ad} e^{i\mathcal P\cdot x}\mathcal N .
                                                                    \tag{2}
$$

先证压缩前的并。对紧含于 $O_F$ 的任一枚菱形，取其下顶 $p$ 略向过去移，仍有余量 $\ell_p\ge F+4\epsilon$。当 $T$ 充分大，水平截面
$$
           J^+(p)\cap\{x^0=T\}
$$
被 $\bigcup_i O_{F_i}$ 覆盖。确实对每个 $\omega$ 可选一个 $i$ 使 $F_i<\ell_p-2\epsilon$ 在该方向某个邻域成立。取有限子覆盖及其 Lebesgue 数 $\delta>0$。写截面上点 $x=p+(l,r\omega)$，$l=T-p^0,\ 0\le r\le l$。若 $r\le l/2$，$\ell_x-\ell_p\ge l/2$ 对每个方向成立，取所选任一份即够。若 $r>l/2$，取在 $\omega$ 的 $\delta$ 邻域有效的一个 $i$。对其余方向 $\eta$，有
$\ell_x(\eta)-\ell_p(\eta)\ge r|\omega-\eta|^2/2\ge l\delta^2/4$。这超过有限子族的共同所需余量，得到覆盖。

按所引水平传播，把截面的每一点用一枚小圆盘覆盖，其菱形闭包在某个 $O_{F_i}$ 内。平面可加性给整盘的代数，可先略放大截面，因为它紧且覆盖为开。该盘的因果菱形严格包含原菱形，取 $T$ 大于原上顶的时间即可。因此得原代数的并公式。

**压缩补证。** 07（t17v，2026-12-12 08:03 UTC）指出初稿只用 $E$ 属于各代数不足，压缩乘积还含穿过 $1-E$ 的交叉项。采用该端的共同内锥修补。对有限词 $A_1\cdots A_n$，每个 $A_j\in\mathcal M(O_{F_{i_j}})$，令 $G=\max_{1\le j\le n}F_{i_j}$。则 $\mathcal M(O_G)$ 被全部所用代数包含，$E$ 属于它，且 $\mathcal M(O_G)\Omega$ 稠密、$E\Omega=\Omega$。故有限族 $B_l\in\mathcal M(O_G)$ 的正和 $T=\sum_l B_l E B_l^*$ 的支撑投影上确界是一。可以取 $T(T+\delta)^{-1}$ 强趋于一，按增加正和及减小 $\delta>0$ 排序。每份仍是 $\sum_l C_l E C_l^*$，其中 $C_l=(T+\delta)^{-1/2} B_l$ 在同一共同内锥代数。将该有界逼近插入每两枚相邻的 $A_j$ 之间，两端再压 $E$，展开所得每项是各 $\mathcal N_{F_{i_j}}$ 元的乘积。取强极限得 $E A_1\cdots A_n E$ 属于所需的并，最后用有限词线性张成的弱稠密性。这一论证不要求整个族有共同的上盖。式 (2) 在原代数上由每个 $O_F$ 中的紧内菱形均落在某个仍含于 $O_F$ 的平移未来锥中得到，压缩时沿用同一补证。

记 $\mathcal N$ 的模共轭为 $J_+$。对 $F\ge0$，$U_{tF}$ 取 $t\ge0$ 时由区域包含向内，即共轭把 $\mathcal N$ 送入自身。由 Borchers 关系，$J_+$ 固定其自伴生成元。一般 $F$ 拆为正负部分。因此
$$
                  J_+\mathcal N_F' J_+=\mathcal N_{-F}.
$$
此处对易代数只在 $E\mathcal H$ 中取。对 $-F_i$ 使用并公式即得交。未假设原空间任意开集有对偶性。

## 每个平移不变的向内正生成元都与角能量强对易

令 $R$ 为非负自伴算子，$R\Omega=0$，与所有平移强对易，且 $e^{itR}$ 在 $t\ge0$ 对 $\mathcal N$ 向内。由 (2)，它对每个 $\mathcal N_F$ 同样向内。因此所有这些模群都将 $R$ 乘 $e^t$。由[角能量稿 (1)](outgoing.md)，相对模酉为 $U_{(1-e^t)F}$，故
$$
                      [R,\mathcal E(F)]=0\qquad\text{强对易}.         \tag{3}
$$
这里不需要预先把 $R$ 认成能流的函数。反过来，任何与平移对易且保持真空并正规化 $\mathcal N$ 的酉也正规化全部 $\mathcal N_F$，故与其模数据及 $\mathcal E$ 对易。

## 一个最大性

若 $R$ 如上，另设 $R\le C H$。则对每一连续 $F$，
$$
    \boxed{\qquad
         R\le \mathcal E(F)
            \quad\Longleftrightarrow\quad
         R\le \mathcal P\cdot x\qquad
                   \text{对所有 }\ell_x>F .
          \qquad}                                                  \tag{4}
$$
左到右由正性。右到左，由假设 $\mathcal P\cdot x$ 非负。它向内的理由需注意 $x$ 未先要求未来。若标准部分有非真空动量，正能和 Lorentz 协变把任何一个非零动量逼近所有零向，故 $\mathcal P\cdot x\ge0$ 蕴含 $x$ 在闭未来锥。若仅真空则结论平凡。现在由 [08 两生成元 (1)](../20261211-ising-c4-08-even-spectrum/ward/semigroup.md)，$\mathcal P\cdot x-R$ 向内。因此 (2) 给
$$
             \mathcal N_F\subset e^{iR}\mathcal N e^{-iR}.
$$
比较两边的模生成元。由 (3) 及 $R\le C H$，在 $H$ 正紧谱带并作模参数紧支光滑卷积的向量上，$D_+$ 和两份位移都有算子域，左右模生成元分别为 $D_+-\mathcal E(F),D_+-R$。由模序得 $R\le\mathcal E(F)$，解除磨光及谱带。因正能量零空间上两者均零，证毕。

更一般地，若 $F=\inf_i F_i$ 连续且 $R\le\mathcal E(F_i)$ 对所有 $i$ 成立，则 $R\le\mathcal E(F)$。当 $F_i\ge0$ 时直接用并公式和两生成元引理；一般对所有位移加一份共同的正时间平移即可，因 $F$ 有下界。尤其对任意两枚不交非负角窗，不存在同时受两份能量支配的非零向内正生成元，即使两个窗口可在同一谱点上同时有能量。
