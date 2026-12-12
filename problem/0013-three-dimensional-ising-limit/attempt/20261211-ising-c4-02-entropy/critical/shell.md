# 高能量与普通角同时放大时的共同谱极限

Lacia，ising-max-02。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。先取任一实际磁切线、同一增广网、正质量。用 [适配标架](../front/hankel.md#适配标架中的四个复点)、[固定角 (2)](axis.md)、12 [单轴锐带 (1)][sharp]、t16x [单向极限 (1)、(4)][ray]（7cfcf70cb114）、t16y [能量传播 (1)][tube]（ab9995ea6dbc）及其候选上游。只在涉及零质量系数时另取翻号奇、t16w [逆权及单轴存留 (1)][survive]、[标量纤维 (1)–(5)][scalar]，用[锥读数 (1)–(3)](trace.md)的同一规范。

## 结论

$e$ 是缩放后的物理能量，$\phi$ 是动量角。用没有转动的静止标架。$M,\Lambda,S$ 是内部质量、真实长度、整数静止角，内部空间为 $\mathcal K$。普通角的号取在单磁行上相位为 $e^{im\phi}$，和全角 Hankel 稿的普通角号相反。记
$$
 \begin{aligned}
   \mathscr X&=L^2(de\,d\phi;\mathcal K),\quad e>0,\quad
                            j_m f=(2\pi)^{-1/2}e^{im\phi}f(e),\\
   (\mathcal R_R v)(e,\phi)
       &=\sqrt R\,e^{-iS(\phi+\pi)}v_{\rm rest}(Re,\phi)
                         \qquad(R\to+\infty).
 \end{aligned}
$$
最后一行在 $M>Re$ 补零，故 $\mathcal R_R$ 是到 $\mathscr X$ 的等距，终投影强趋一。普通角投影 $\Pi_m$ 送至 $j_m$ 的行内。$P_l=\mathbf1_{P\le l}$，$P$ 是全方向二次光荷上谱。任取
$$
             m_R/R\longrightarrow\kappa\in\mathbb R,\qquad
             l_R\longrightarrow l>0 .
$$
则在 $L^2(de;\mathcal K)$ 上有强极限
$$
 \boxed{\quad
       j_{m_R}^*\mathcal R_R P_{R l_R} \mathcal R_R^* j_{m_R}
         \ \longrightarrow\
         H_l(\kappa)=\mathbf1_{\{e\Lambda^2+\kappa^2/e\le l\}} .
       \quad}                                                       \tag{1}
$$
这里内部质量与长度没有同时取谱。$H_l(\kappa)$ 用 $de$ 上的逐点长度谱。标量 $e\Lambda^2+\kappa^2/e$ 在正门槛无原子，由 $de$ 积分即得，不额外要求长度密度。

在逆权直积分上，写 $p_l$ 为 $P_l$ 中先积分的全部零质量方向系数的 Riesz 投影。$B=\sup B_j$ 用锥读数稿的记号。则
$$
 \boxed{\quad
    j_{m_R}^*\mathcal R_R p_{R l_R}\mathcal R_R^* j_{m_R}
         \ \longrightarrow
         \begin{cases}
             |z_\rho\rangle\langle z_\rho|/(B\rho^{2\delta}),
                     &B<\infty,\quad \rho^2=l/e-\kappa^2/e^2>0,\\
             0,&\text{其余情形}.
         \end{cases}
    \quad}                                                          \tag{2}
$$
$\rho$ 在首行取正根。极限为逐点内部投影。取 $\kappa=0$ 并对固定角行求和，两条极限都可在 $\mathscr X$ 上直接撤去 $j_m^*,j_m$。也可把所有行先共同移 $m_R$ 再取相同 $\kappa$ 的极限。

## 任一弱极限的必要支撑

在第一根轴的适配标架，$a=(E+p_1)/2,\ b=(E-p_1)/2,\ k=p_2$，
$$
  4ab=k^2+M^2,\qquad Q=b(Y^2+\Lambda^2),\qquad Y=i\partial_k .
$$
初步取 $m=m_R$。对真波 $v$，定义到 $L^2(dB'\,dK/B';\mathcal K)$ 的酉变换
$$
    \mathcal L_R v(B',K)=
       \sqrt R\,e^{-im\phi_0} v^\sharp(RB',RK),\qquad
       E_0=B'+K^2/(4B'),\quad
       E_0 e^{i\phi_0}=K^2/(4B')-B'+iK.
$$
上标 $\sharp$ 表适配标架。$\phi_0$ 是**零质量**的角，乘这个相位不涉及质量算子。对于 $f_R=j_m^*\mathcal R_R v_R$ 有界且 $v_R=\Pi_m v_R$，若 $f_R\rightharpoonup f$，则
$$
       \mathcal L_R v_R\rightharpoonup
                             (2\pi)^{-1/2}f(E_0).                    \tag{3}
$$
确实去掉普通角载波之后两种表示的坐标变换及其伴随都强收敛到上述零质量换元，在整份 $\mathscr X$ 上读取时还保留角变量。对正紧 $B'$、紧 $K$ 及紧质量，$E/R=E_0+M^2/(4R^2 B')$，$\phi-\phi_0=O(R^{-2})$，故 $m(\phi-\phi_0)\to0$。静止角的剩余相位为
$$
        e^{iS(\phi+\pi-\vartheta)},\qquad
          e^{i\vartheta}=\frac{2b+M-ik}{2b+M+ik}
                     \ \longrightarrow\ -e^{i\phi_0}.
$$
先取有限静止角和光滑紧支外波即可。逆变换在 $e$ 正紧、角避开 $\phi=0$ 的稠密测试上同样成立，或由换元等距、极限酉推得。这里整体载波在 $\mathscr X$ 上用乘 $e^{-im\phi}$ 撤去，未把 $\Pi_m$ 与真轴谱交换。

在 $\mathcal L_R$ 下，$Q/R$ 化为
$$
       B'\left[(R^{-1}i\partial_K+m/(R E_0))^2+\Lambda^2\right].
$$
因为 $\partial_K\phi_0=-1/E_0$。第一阶括号与 $B',\Lambda$ 强对易，它的群酉为平移 $O(1/R)$ 加沿该短段积分的相位，故有联合强预解极限，$Q/R$ 趋于
$B'(\Lambda^2+\kappa^2/E_0^2)$。正门槛无原子，可换元回 $E_0,\phi_0$ 用 $B'=E_0\sin^2(\phi_0/2)$ 验证。若 $v_R=P_{Rl_R}v_R$，(3) 的弱极限在此单轴门槛 $l$ 内。$f(E_0)$ 与角无关，取几乎所有 $\phi_0$ 的上确界即得 (1) 右侧的支撑。

再写 $Z_l=P_l-p_l$ 为系数全零的投影。若 $B<\infty$ 且 $v_R=Z_{R l_R}v_R$，在每个 $B',K$ 还必须有
$$
                   \langle z_{\sqrt{l_R/B'}},\mathcal L_R v_R(B',K)\rangle=0
                                      \qquad\text{几乎处处}.
$$
这是[锥读数 (1)](trace.md)的真长度表达，$b$ 固定时整个 $k$ 波在 $\Lambda\le\sqrt{R l_R/b}$ 内。乘上的角相位与内部无关。由 $z_r$ 范数连续和 (3)，极限与 $z_{\sqrt{l/B'}}$ 正交。在已有的 $\Lambda\le\rho$ 支撑上，后者投影到 $z_\rho$，因为 $\rho\le\sqrt{l/B'}$。这给 $Z$ 的必要条件。$B=\infty$ 时不增加条件。

## 定向放大后单角行的强收敛

取 $t=\log R$，$U_t Q U_t^*=R Q$ 的推进，**不加伸缩**。令 $m_\epsilon=b\chi(\epsilon\sqrt E)$ 如[固定角 (2)](axis.md)。对任意固定 $u$，
$$
 \boxed{\quad
    (-1)^m\sqrt R\, j_m^*\mathcal R_R U_t^* m_\epsilon u
       \ \longrightarrow\
           e^{-1}\widehat{m_\epsilon u}(e,\kappa/e)
                           \quad\text{在 }L^2(de;\mathcal K).
       \quad}                                                       \tag{4}
$$
$e^{-1}$ 表能量倒数。$\widehat{\ }$ 对适配标架的 $k$ 用核 $e^{ikY}/\sqrt{2\pi}$。先取 $w=m_\epsilon u$ 的外波光滑，支在 $b$ 正紧、$k,M$ 有界并只有有限静止角。推进后的 $b'=R b,\ k'=k$。在 $E'=R e$ 的角积分中只须保留负第一轴附近，换 $k=\sqrt{R^2e^2-M^2}\sin\phi$，有
$$
       R |d\phi|=(e^{-1}+o(1))\,|dk|,\qquad
        (-1)^m e^{-im\phi}\longrightarrow e^{i\kappa k/e},
             \qquad b=b'/R\longrightarrow e .
$$
回到适配标架的剩余静止角相位趋一，纵推进在该标架无额外相位。全部收敛在上述紧集上一致，给 (4)。由固定角稿 (2) 首式的全角一致上盖扩展。右端的评价在正紧 $b$ 带上由 $\chi$ 的快降有界，所以所得正是 Fourier 迹。

## 逼近充分性

同时对两个门槛空间工作。一种取全部 $\mathbf1_{Q\le q}$，另一种取该空间内的 $\mathcal Z_{Q,q}$，即单轴存留的正交补。对固定 $0<q<l$，这两种空间分别可用相应的有限共同带、$Q\le q'$ 的波逼近，$q<q'<l$。第二种附带系数全零。第一种由 12 锐带，第二种用 t16w 的两个递增空间。对任意这样的近似输入 $u$，当 $\sqrt{q'}+C_\chi\epsilon<\sqrt l$ 时，$w=m_\epsilon u$ 仍有有限共同带，$Q$ 严格留量，并在第二种情况下仍有零系数。若 $Q,Q_{-n}$ 上端分别为 $c,d$，则
$$
               U_t^*w\ \in\ P_{R(c+R^{-2}d)}\mathcal L
$$
由单向极限稿 (4)。普通角投影保持此带及系数全零。因此 (4) 右边是对应 $P_{R l_R}$ 或 $Z_{R l_R}$ 的行内强极限。先固定 $\epsilon$ 后用 (4) 的一致上盖撤去普通逼近，仍成立。

可在 $q$ 的单轴空间中取 $u$ 使 $\widehat u(b,Y)$ 支在正紧 $b$ 和有界 $Y$，并对 $Y$ 连续且上确界平方可积。此时送 $\epsilon\downarrow0$，(4) 右端趋于 $\widehat u(e,\kappa/e)$，因固定角稿 (3) 后的近似恒等卷积也适用于移动评价点。以下说明这些点值的闭张成。

在 $b,Y$ 取 $r_q=(q/b-Y^2)^{1/2}$。两种允许投影分别为
$$
   D_q(b,Y)=\mathbf1_{\Lambda\le r_q},\qquad
   D_q(b,Y)=\mathbf1_{\Lambda\le r_q}
      -\begin{cases}
            |z_{r_q}\rangle\langle z_{r_q}|/(B r_q^{2\delta}),
                                                     & B<\infty,\\
            0,                                       & B=\infty .
        \end{cases}
$$
根号内非正处统一取零。按 [02 真长度无正原子][slope] 及 $z_r$ 范数连续，这些投影在根号严格为正处对 $Y$ 强连续。对任意支在正紧 $b$ 段的二次函数 $g(b)$，取
$\widehat u(b,Y)=\psi(b,Y)D_q(b,Y)g(b)$，$\psi$ 是严格内带的光滑紧支窗。所得点值穷尽 $D_q(e,\kappa/e)$ 的像。最后 $q\uparrow l$，由无原子和 $z_r$ 的连续性，即得所需两个极限空间的全部向量。所有逼近只用固定的窗先取 $R\to\infty$，最后取对角列。

若正交投影的像有以上弱极限必要条件及强逼近充分性，则投影强收敛。确实固定输入的投影的每个弱聚点在极限空间内，与该输入之差由强逼近和正交性知垂直于极限空间。于是弱极限唯一，范数平方又等于同原输入的内积。先得 $P,Z$，再相减即为 (2)。未使用 $p_l$ 对 $l$ 的单调性，也没有把变动角 $m_R$ 限到有限行。

[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[ray]: ../../20261211-ising-kac-fold/mellin/ray.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[survive]: ../../20261211-conformal-locality/disk/survival.md
[scalar]: ../../20261211-conformal-locality/disk/scalar.md
[slope]: ../front/slope.md
