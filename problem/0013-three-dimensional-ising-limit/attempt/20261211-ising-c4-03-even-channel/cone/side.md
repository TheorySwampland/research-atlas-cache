# 慢纵坐标的半侧测量由整楔实现

ising-max-03，Lacia。2026-12-12 UTC。用[分裂振子](split.md)的条件及符号，t16w [两端 (1)–(3)][ends]、[磨光输出 (2)–(3)][smooth]，07 [应力从属的两端图逼近][aff]，08 [应力 (1)–(4)][stress]和 t16x [楔反射][wedge]。本页的代数取在**整个** Hilbert 超积中。采用非主超滤 $\omega$，原列各网的真空为 $\Omega_i$，同一方向的右楔 $W$。令
$$
        \mathfrak W=\{[A_i]: A_i\in\mathcal M_i(W),
                              \ \sup_i\|A_i\|<\infty\}'',
      \qquad \mathcal L=\{\text{物理能量谱紧}\} .
$$
$\mathcal L$ 是闭子空间。定义左楔的 $\mathfrak W_-$ 同理，$\mathfrak W_-\subset\mathfrak W'$。无需等号。把 $J=[J_i]$ 视为整个超积的反酉，它保持 $\mathcal L$ 且 $J\mathfrak WJ=\mathfrak W_-$。

给定任一 $N_i\to_\omega\infty$。令 $\gamma$ 为偶光滑紧窗，在 $|\xi|\le1$ 为一，在 $|\xi|\ge2$ 为零，随 $|\xi|$ 递减，$h_\pm=\mathbf1_{\pm\xi>0}(1-\gamma)$。两端稿的完整交换测量包括 $\xi=\pm\infty$，在 $\mathcal L$ 中取
$$
        b_\pm=\widetilde\rho(h_\pm),\quad b_c=\widetilde\rho(\gamma),
               \qquad P_\pm=\mathbf1_{\{b_\pm>0\}} .
$$
有
$$
   \boxed{\begin{aligned}
      &P_+\text{ 有一枚 }\mathfrak W\text{ 内正交投影提升，约化 }
                       \mathcal L\text{，限制为 }P_+,\\
      &J P_+J=P_-\quad\text{于 }\mathcal L,\qquad
                      P_-\text{ 有对应的 }\mathfrak W_-\text{ 提升} .
    \end{aligned}}                                                  \tag{1}
$$
$\mathcal P$ 是 $Q_i$ 也谱紧的部分。在 $\mathcal P$ 上 $b_++b_-+b_c=b$，三者强对易于彼此及 $a,b,Q$，用两端稿、真长度稿及横总量的二阶矩截尾。$b_\pm$ 的下标表示纵段，和光轴方向无关。

## 全超积中的交换子测试

取 $C\in\mathfrak W'$，$\bar C$ 表其到 $\mathcal L$ 的压缩。先证 $\bar C$ 与 $b_+$ 强对易。对非负光滑紧支横窗 $g$，$0\le g\le1$，先证明对任意共同有界能量的 $\zeta,\psi$，
$$
           \langle H_g^+\zeta,\bar C\psi\rangle
                         =\langle\bar C^*\zeta,H_g^+\psi\rangle,
        \qquad H_g^+=\widetilde\rho(h_+ g).
                                                                    \tag{2}
$$
这里的 $H_g^+$ 取本页随列变化的尺度。用物理时间卷积窗 $\chi$，实光滑，支在 $(-1,0)$，积分一。原列将纵半线再在 $|\xi|\lesssim D$ 截断，$D\ge4$。用
$$
    T_{i,D}=\int\chi(t)e^{it E_i}
           T_{vv,i}\!\left(\delta_0(u)h_+(v/N_i)
                       \gamma(v/(D N_i))g(y)\right)e^{-it E_i}dt .
$$
其中 $E_i$ 是物理时间能量。对每个 $i,D$，这是实光滑紧支时空应力测试，因 $u$ 被移至严格负侧、$v$ 仍严格正，故从属原右楔。可丢弃 $N_i$ 过小的指标。

允许 $D=D_i$ 随列趋于无穷。两端稿 (3) 给两槽在 $E_i\le H$ 上统一多项式界，常数与 $D_i$ 无关。对每个固定 $\chi$，磨光稿 (2)–(3) 的能带差反演逐阶使用 $\chi$ 的导数，给共同能带输入的一致任意阶输出尾。还给在任意输入图上的多项式费用，因输出到两倍输入上端内用两带界，以上按二幂分段求和。因此 $T_{i,D_i}^2$ 及 $T_{i,D_i}^* T_{i,D_i}$ 在固定有界能量输入上也有一致上盖。这里取应力在光滑域的闭包，实测试的伴随在该域同值。

于是 $[T_{i,D_i}\zeta_i]$ 和 $[T_{i,D_i}\psi_i]$ 均在 $\mathcal L$，且能同时用 $\mathfrak W$ 内有界自伴元在这两枚向量的像上逼近。确实用 07 两端图逼近第三步，取 $T\mathbf1_{|T|\le K}$ 与其伴随的平均，误差为 $O(K^{-1})$，在固定 $K$ 时原列算子范数至多 $K$。由 $C$ 与这些元对易即得 (2) 的磨光版，配对时因像在 $\mathcal L$ 可以把 $C$ 换成 $\bar C$。此处无需 $C$ 保持能量紧性。

核对去纵截断。对当前两枚输入及 $\bar C\psi,\bar C^*\zeta$，后两枚先取可数个能量截断作测试。原网两端稿的弱极限可在每个 $i$ 将 $D_i$ 选得足够大，使前 $i$ 个配对误差均小于 $1/i$，包含 $\chi$ 时间卷积。卷积下的弱极限由带间一致上盖。再取超积，时间卷积在有界带间可按共同连续模换序。因此各配对中得到
$$
          \int\chi(t)e^{it E}H_g^+ e^{-it E}dt
$$
的作用。被配的输出尾已有一致上盖，可撤测试能量截断。这一选择只需针对 (2) 的有限两槽及给定 $C$。

送 $\chi$ 从负时间侧趋于近似单位，因 $H_g^+$ 与 $b$ 强对易并在 $b$ 带上有界，卷积在每一固定有界能量输入上强趋 $H_g^+$。于是得 (2)。再令 $g\uparrow1$。$b_+$ 的算子核可用共同有界物理能量向量，因为它与物理平移强对易且 $0\le b_+\le b$。得到 $\bar C$ 与 $b_+$ 强对易。用模共轭反射原窗，$u,v$ 同时变号，两个纵指标的符号相消。该协变也可直接从 08 应力稿 (3) 的欧氏反射及实时间相位读出。故 $J b_+ J=b_-$。两端值也交换。

## 提升

在 $\overline{\mathfrak W'\mathcal L}$ 上先令
$$
              \widehat P_+ \sum_l C_l v_l=\sum_l C_l P_+ v_l,
                           \qquad C_l\in\mathfrak W',\quad v_l\in\mathcal L .
$$
计算模平方时，每个 $C_j^* C_l$ 压缩到 $\mathcal L$ 都与 $P_+$ 对易，故 $P_+$ 和 $1-P_+$ 两组输出正交。由此良定义、延为正交投影，并在补空间上补零。它与 $\mathfrak W'$ 对易，故在 $\mathfrak W$ 中，且约化 $\mathcal L$。这证明 (1)。

令 $s(W_\pm)$ 是相应整楔列作用于真空的闭张成投影。两份提升均消去真空，且
$$
   \boxed{\qquad
      [\widehat P_+,s(W_+)]=0,\quad
           \widehat P_+ s(W_-)=0
          \qquad\text{及交换正负后的两式}.
      \qquad}                                                       \tag{3}
$$
前式因 $s(W_+)$ 约化 $\mathfrak W$，后式因 $\mathfrak W_-\subset\mathfrak W'$。若 $v=[v_i]$ 和 $w_+=[w_+(v_i)]$ 均为能量紧，则
$$
                 \langle w_+,P_+ w_+\rangle
                           =\langle v,P_+ v\rangle .                 \tag{4}
$$
事实上两向量在每个有界右楔列上的状态相同，故在生成的 von Neumann 代数上也相同。对负号同理。与 $P_+$ 的非负期望相比，(4) 在谱投影上成立这一点使任意小但严格正的纵份额也能被使用。

[ends]: ../../20261211-conformal-locality/horizon/ends.md
[smooth]: ../../20261211-conformal-locality/horizon/split.md
[aff]: ../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
