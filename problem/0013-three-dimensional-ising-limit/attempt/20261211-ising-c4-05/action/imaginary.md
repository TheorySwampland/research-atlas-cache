# 半侧配对的虚部判据

**ising-05，Lacia，候选证明。** 用 t16x 的[楔模群与对偶](../../20261211-ising-kac-fold/modular/wedge.md)、本端[推进强极限 (1)](../boost/strong.md)、[共同间距 (2)–(5)](bridge.md)所列的真面及点壳输入。记右楔 $M$ 的标准实空间为 $K=\overline{M_{\rm sa}\Omega}^{\mathbb R}$，对楔为 $K'$。右楔的 Tomita 算子 $S=\mathcal J\Delta^{1/2}$，$\operatorname{Dom}S=K+iK$。光向平移 $U(t)=e^{itb}$ 对 $t\ge0$ 将 $K$ 送入 $K$，$b$ 的核仅为真空。

## 有界算子与带一份光能量的型

设 $Q\ge0$ 有界，真空上为零，与 $U$ 强交换。$\mathcal K_0,\mathcal K'_0$ 分别取两楔中平移光滑有界自伴元的真空像，各自在相应实空间稠密。则
$$
 \boxed{\quad
     \operatorname{Im}\langle \xi,b Q\eta\rangle=0
      \quad(\xi\in\mathcal K'_0,\ \eta\in\mathcal K_0)
                          \quad\Longrightarrow\quad Q=0 .
       \quad}                                                       \tag{1}
$$
假设只考察 $\eta$ 以及它在 $t\ge0$ 的平移，其余输入由稠密性得到。由条件和实空间对偶，$bQ U(t)\eta\in K$。任意实 $l\in C_c^\infty((0,\infty))$ 因此满足
$$
             bQ\widehat l(b)\eta\in K,\qquad
        \widehat l(q)=\int l(t)e^{itq}dt .
$$
取实光滑概率密度 $\rho$ 支在 $(1,2)$，$h_n(t)=n\rho(nt)-n^{-1}\rho(t/n)$。它是某个上述 $l_n$ 的导数，$\widehat h_n(q)=-i q\widehat l_n(q)$，对 $q>0$ 趋一，且模至多二。于是
$Q\widehat h_n(b)\eta\in iK$，强极限得 $QK\subset iK$。

对 $K+iK$ 上的向量有 $SQ=-QS$，且 $Q$ 保持该域。由 $Q=Q^*$ 取伴随得到 $Q$ 保持 $\operatorname{Dom}S^*$ 且 $S^*Q=-QS^*$。直接相乘得 $Q$ 保持 $\operatorname{Dom}\Delta$ 并与 $\Delta=S^*S$ 在域上对易，从而强交换。故 $\mathcal J Q\mathcal J=-Q$，正性迫使 $Q=0$。平移光滑稠密性可先在略入楔的平移后卷积近似单位，实概率核保持自伴性。

若把 (1) 的虚部换成实部，取 $Q=1-P_\Omega$ 即知相应命题不成立。因为 $\langle\xi,U(t)\eta\rangle$ 对 $t\ge0$ 为实，故零点的右导数 $i\langle\xi,b\eta\rangle$ 为实。只有在一开始考察不带 $b$ 的有界正算子时，实部为零才直接给 $QK\subset iK$。

## 远纵带用固定两槽检验

取实光滑 $\chi$ 在零附近恒一，紧支、偶、按正半轴单调，$0\le\chi\le1$。固定 $c>0$，$R_\delta\to\infty$，$R_\delta=o(\log(1/\delta))$，置
$$
      p_\delta(x)=\chi\left(\frac{x}{c\delta\log(1/\delta)}\right)
                 -\chi\left(\frac{x}{\delta R_\delta}\right),
      \qquad f_\delta(x,y)=p_\delta(x)g(y)
$$
其中 $g$ 非负光滑紧支。以 $Q$ 表 $B_\delta I^* f_\delta I B_\delta^*$ 任一弱聚点，$I=D A^{-1/2}$ 真空补零。此 $Q$ 满足 (1) 的结构前提。确实真面纵向平移 $\sqrt2\delta t$ 搬回趋于 $U(t)$，对位置权上确界的改动为 $O_t(1/R_\delta)$，由[条带交换](../sector/operator.md#光动量)得强交换。又沿相应子列，
$$
   \sqrt2\delta\,
     \langle B_\delta^*\xi,L_{f_\delta}B_\delta^*\eta\rangle
                            \longrightarrow \langle \xi,bQ\eta\rangle
                  \qquad(\xi\in\mathcal K'_0,\ \eta\in\mathcal K_0).
                                                                    \tag{2}
$$
这是因为 $\sqrt{b+\delta^2a}\to\sqrt b$ 在两份固定光滑向量上强成立，$Q_\delta$ 一致有界。

(2) 左边的 $L_{f_\delta}$ 可替换为整面真空乘法 $\mathcal U_{f_\delta}$。说明实时间项的消失。两份向量写作 $\xi=C\Omega,\eta=J\Omega$，$C,J$ 为对应的平移光滑有界自伴算子。实时间图在 $v>0$ 与 $C$ 对易，在 $v<0$ 与 $J$ 对易，故可分别移序取得与 $CJ\Omega$ 配对的两条半轴真空波。对形状 $\chi(v/T)$，半轴积分
$$
          \int_0^\infty\chi(v/T)e^{iv(b-\delta^2a)}dv
$$
有上盖 $C/(T^{-1}+|b-\delta^2a|)$。两份 $T$ 均趋于无穷且至多为 $C_c\log(1/\delta)$，对 $b>0$，两份皆趋 $i/b$，相减即零。负轴同理。乘上应力真空偏振上盖 $C(b+\delta^2a)^2$ 后，$b\ge 2\delta^2a$ 区至多 $Cb$，余区至多 $C T\delta^4a^2$，故在[半轴真空波 (7)](../boost/limit.md#两个真空波的极限)的高阶对偶图上可用支配收敛。此处只让每段与一枚算子对易，没有把原两槽上的实时间项逐点当成实数。

因此只需证明 (2) 中真空乘法的**虚部**趋零即可用 (1)。若对一切 $c,g,R_\delta$ 成立，可先固定 $c,g$，对缓慢增长的 $R_\delta$ 取对角列以包括所有离开固定倍窗的质量，再增大 $c$，即得[中间条带](../sector/operator.md)为零。准确地说，若中间条带的某个标量读数为正，先取 $c$ 及 $g$ 使其中一个 $u<c'$、横窗内的子读数为正，$c'$ 取在 $\chi(u/c)=1$ 区。每个固定的下窗宽度所得差的超极限均不小于这个读数，逐个宽度选择 $\delta$ 足够小即可。

## 只要求零时的共同间距

沿用[共同间距](bridge.md)的 $C,J,f_R,d$。现在仅假定 $C,J$ 彼此对易，也各与中心半径 $d$ 的零时盘代数对易，$d\ge8R$。没有对两槽施以相反实时间平移的条件。则
$$
 \boxed{\quad
   |\operatorname{Im}\langle C\Omega,L_{f_R}J\Omega\rangle|
      \le \frac{C_f}{R}(R/d)^p \|C\Omega\|\|J\Omega\|
      \qquad (p>1).
       \quad}                                                       \tag{3}
$$
对 $\mathcal U_{f_R}$ 也成立。首先局部实时间应力与两端均对易，配对实。可用较小菱形内实涂抹及内核网包含，撤去涂抹。对高度 $h\ll d$ 的点壳预测或其 $\ell=2$ 次水平导数，换成只给半宽 $d/8$ 同心面片的预测，配对亦实。剩余部分的乘法上确界至多 $C h^{-3-\ell}(h/d)^p$。$h\gtrsim d$ 用全壳上盖。于是直接得到[共同间距 (5)](bridge.md#有界乘法)的虚部版，用该稿最后两段的高度积分即得 (3)。这一步不需要偶混合。

普通[剖面移动](dyadic.md#双楔向量的变化)给出的两侧自伴元和各自相邻尺度的差满足该处的零时条件。对原始位移算子若只知有界，可对势的虚部直接在每个正高度作上述估计，数值积分收敛，此时不自动把数值识别成梯度型。

**未解**　若把左右槽分别分解为不同尺度的移动增量，(3) 中的 $d$ 只能取两端的较小者。两端尺度相差大时，尚缺足以抵消较大端真空像范数的额外衰减。未移动及最内层也不能用两端均对易的论证。
