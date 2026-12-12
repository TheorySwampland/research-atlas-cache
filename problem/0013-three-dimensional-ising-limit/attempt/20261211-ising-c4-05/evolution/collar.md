# 缓慢移动矩形边界后的真面型域

**ising-c4-05 子研究，Lacia 的条件证明。** 使用[贴壁根平方 (5)–(6)](../second.md)、t13s [滑动严格幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)、[实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)、[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)和[片迹强逼近 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)，07 [格点质量 (5)](../../20261211-ising-c4-07-radial-comparison/review-heat/mass.md)及[变速 Mosco (1)](../../20261211-ising-c4-07-radial-comparison/review-heat/speed.md)。以上沿用各自的候选前提。

## 一份可用的平均投影

固定实际切线和有界开矩形 $T$。令 $T_h$ 为每一边向外平移 $h$ 后得到的矩形。$\Pi_T$ 表给出 $T$ 外的完整底面后取条件均值。对 $s,\delta>0$、有界连续紧支面柱 $F$，
$$
    u=P_s F,\qquad
    v=\frac1\delta\int_0^\delta \Pi_{T_h}u\,dh
                        \ \in\operatorname{Dom}\sqrt A .           \tag{1}
$$
在格距 $1/R$ 上同样用 $T,T_h$、读数 $F_R$ 和真实物理预测
$$
    u_R=T_{\rm phys}^{\lfloor sR\rfloor}F_R,\qquad
    v_R=\frac1\delta\int_0^\delta \Pi_{T_h,R}u_R\,dh.
$$
$T_{\rm phys}$ 为原格的一步传递。则 $v_R\to v$ 强收敛且
$$
              \sup_R R\sum_i E|D_i v_R|^2<\infty .                 \tag{2}
$$
常数允许依赖 $F,s,T,\delta$。**四边均须移动**，此处不求 $\delta$ 一致的型范数。后续[分离配对](commute.md)只在配对完毕后才撤去平均。

令 $a_i=\operatorname{Var}(\xi_i\mid\xi_{\ne i})$，$\ell_R=\gamma_*R/2$ 取 07 原格统一热浴的时间单位。令 $g_R=\exp(-s\ell_R L)F_R$，$L$ 为原面速率一单站热浴。对连续紧支实位置权 $c$，
$$
    \boxed{\quad
    \ell_R\sum_i c(i/R)\,E[a_i\overline{D_i v_R}\,D_i g_R]
                  \longrightarrow \int c\,\overline{Dv}\,Du\,d\mu .
       \quad}                                                       \tag{3}
$$
这里 $\mu(d\xi,dy)=\pi(d\xi) M_\xi(dy)$。$D_i$ 为单站正减负的半差，$D$ 为实际切线的闭梯度，$D^*D=A$。

## 一枚带外站

先在原格固定 $h$，$\omega$ 为 $T_h$ 外除站 $i$ 以外的全部面记录。若 $i/R\in T_h$，半差为零。否则给定 $\omega$ 后，$D_i\Pi_{T_h,R}u_R$ 就是高度 $\lfloor sR\rfloor$ 处 $F_R$ 的预测在给 $\xi_i$ 正负时的半差。记 $r$ 是 $i/R$ 到 $T_h$ 的最大范数距离。固定充分大的水平紧片，在该片内有
$$
       \|D_i\Pi_{T_h,R}u_R\|_2
           \le C_{F,s} R^{-3/2}
           \big[(r\vee R^{-1})\wedge1\big]^{\alpha-3/2} ,
                  \qquad \tfrac12<\alpha<\tfrac34 .                \tag{4}
$$
取 $\alpha$ 使 $g_{b}/g_{a}\le C(a/b)^\alpha$ 对 $1\le a\le b$ 成立，$g$ 是轴距二点的平方根。该指数也控制全格接线臂，见 t13s 相对混合稿。

具体地取以 $i$ 为中心、格半宽 $m=\lfloor c R(r\wedge s\wedge1)\rfloor$ 的完整立方壁 $S$，$c$ 充分小。当 $m$ 大于固定常数，壁内的底面除 $i$ 已全给出，壁外包括 $F_R$。给 $S,\omega$ 后 $F_R$ 与 $\xi_i$ 分离。于是
$$
  |D_i\Pi_{T_h,R}u_R|
  \le C \operatorname{osc}_{S}E[\xi_i\mid S,\omega]\,
                \operatorname{osc}_{S}E[F_R\mid S,\omega].
$$
确实 $D_i$ 等于条件协方差除以 $\operatorname{Var}(\xi_i\mid\omega)$，后者有有限能下盖。外侧振幅至多 $C\|F\|_\infty (m/(sR))^\alpha$，由共同实场赔率撤掉其它钉扎后用全格接线比较。这里允许壁外的底面有未给出的整个矩形，也不要求 $F_R$ 递增。

内侧振幅至多 $C a_i^*(\lfloor c' m\rfloor)$，$a_i^*$ 为[贴壁根振幅](../second.md)。为核对，在两个符号下给定 $S$ 后，上下半盒分开。底面近邻贡献固定。上半盒两种符号的配分比是根场取 $-\beta_c$ 时 $E[\exp(2\beta_c\sigma_{(i,1)})\mid S,\omega,\xi_i=-]$。故其对数振幅至多根的磁化振幅乘常数，下半盒同理。将上、下壁移至稍小半径可上盖振幅。根处改变一次有限场给磁化分式线性变换，导数有统一上盖，故根场可恢复到实际 $\xi_i$ 对应的值。于是实际真面律下，内侧振幅的二次范数至多 $C m^{-3/2}$，由贴壁根平方 (6)。合并两端得 (4)。若 $m$ 不超过固定常数，则直接对固定小壁用全格接线臂上盖 $C_{F,s}R^{-\alpha}$，同样成立。$R$ 有界时扩大常数。

对 $i/R$ 离开容纳全部几何的充分大紧片后，$S$ 可取半宽 $c|i|$，避开 $T_h$ 和 $F_R$。内侧给同样的 $C|i|^{-3/2}$ 二次上盖，外侧只取 $2\|F\|_\infty$，得到可求和的平方尾。

## 撤去格距

若 $i/R$ 在 $T$ 外，$r$ 在 $i/R$ 尚未进入 $T_h$ 时为 $\operatorname{dist}_\infty(i/R,T)-h$，此后半差为零。边界格的取整可按格点是否落入开矩形进行。因 $\alpha-3/2>-1$，(4) 在 $h$ 平均后的二次范数于固定紧片内至多 $C_{\delta,F,s} R^{-3/2}$。结合尾部得 (2)。对每个固定 $h$，$u_R$ 后给带外的预测等于直接给带外预测上侧 $F_R$，片迹强收敛直接适用。由有界性积分给 $v_R\to v$ 强收敛。无权 Mosco 下界即得 (1)。

对任一固定连续有正下盖且有上盖的速率 $w$，由 07 格点质量 (5) 和变速稿末节，$g_R$ 是 $\mathfrak a^w(g)=\int w|Dg|^2d\mu$ 在原格相应型 $\mathfrak a_R^w$ 的恢复列，极限为 $u$。而 $v_R$ 的同一型值一致有界。对 $g_R+\lambda v_R$ 应用变速 Mosco 下界，展开型，取正负实小 $\lambda$ 再令 $\lambda\to0$，即得混合型配对收敛，虚部用 $\mathrm i v_R$。用 $w=1$ 及 $w=1+\epsilon c$ 相减，证得 (3)。此步只用严格正速率。

最后 $\Pi_{T_h}\to\Pi_T$ 在 $h\downarrow0$ 强收敛。带外资料递增并给出闭矩形外全部记录，边线不增加面资料，由磁二点在二维面上局部可积可将任何跨边线的测试先去掉窄邻域。故 (1) 的平均投影在二次空间亦可撤去。此结论不含型域收敛。
