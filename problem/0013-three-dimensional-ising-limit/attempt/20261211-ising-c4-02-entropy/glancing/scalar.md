# 只用静止角零的边缘检验

Lacia，ising-max-02。沿用[边缘判据 (1)–(3)](test.md)（50212c08）所列题定模型、同一逆权及候选输入。另用 t16w [有限层能量 (1)–(3)][integer]（Git blob f76b86f2c981）、[逆权 (1)–(3)][inverse]（0d6cfd524483）。本页把前稿中尚未证明的 $B<\infty$ **从检验前提中去掉**。代价是只能在静止角零的交空间内比较范数。使用一枚固定磁波，不改变目标场律。

## 测什么

$\mathcal K$ 为正质量翻号奇内部逆权空间。定义
$$
    L_r^0=\mathbf1_{\Lambda\le r}\mathcal K\cap\ker S,\qquad
    N_r^0=L_r^0\ominus\mathbb C z_{r,0},\qquad
    q_0(t)=\frac{z_{|t|,0}}{B_0 |t|^{2\delta}}\quad(t\ne0).
$$
$z_{r,0}$ 是 $L_r^0$ 上积分后的真实磁首项系数代表，
$\|z_{r,0}\|^2=B_0 r^{2\delta}$，$0<B_0<\infty$ 由 06 短长度稿及磁窗，均无高自旋损失。以下不以 $S$ 的锐投影替代真交。

在实际物理逆权空间取
$$
   \mathcal A_R=\operatorname{ran}P_R\cap\ker S\cap\ker J_{\rm lab}.
$$
在第一根光轴的适配标架，定义其闭子空间
$$
    \mathcal Z_R^0=\{v\in\mathcal A_R:\
      \langle z_{\sqrt{R/b},0}, v^\sharp(b,k)\rangle=0
                                    \text{ 几乎处处 }b>0,\ k\in\mathbb R\}.
                                                                    \tag{1}
$$
$b=(E-p_1)/2$。$v^\sharp(b,k)$ 确在 $L_{\sqrt{R/b}}^0$ 内，因为单轴 $Q=b(Y^2+\Lambda^2)\le R$，在 $k$ 作逆 Fourier 不动固定 $b$ 的长度上盖。闭性先在 $b$ 正紧段用 $z$ 的范数连续，再穷尽。这里用清楚给出的闭核，无须先对一般波说明所有 Taylor 系数与 (1) 等价。

记 $\pi_R$ 为到 $\mathcal A_R\ominus\mathcal Z_R^0$ 的正交投影。取[同一测试波](test.md#读数) $w_R=\mathcal G_R f$，$m_R=0$，$g=(r-i)^{-6}$，$\chi(0)=1$。则有
$$
 \boxed{\begin{aligned}
    \mathcal R_0&=\liminf_{R\to\infty}\frac{\|\pi_R w_R\|^2}{D_g}
                                          \ \ge\ \frac1{B_0}>0,\\
    \mathcal R_0=\frac1{B_0}
        &\quad\Longleftrightarrow\quad
         \tau\text{ 几乎处处的磁场全律以 }d\text{ 伸缩协变}.
 \end{aligned}}                                                      \tag{2}
$$
特别这是一个确定严格为正的下盖，缺口只剩是否取等。也可只用内部质量的下式代替等号，
$$
 \boxed{\qquad
      \operatorname{supp}\mathcal F_t
           \big(\mathbf1_{M\le L}q_0(t)\big)\subset[-L,L]
                                \qquad(L>0).
      \qquad}                                                       \tag{3}
$$
(3) 同样是必要充分条件。两种形式均未在一般实际切线上证明。

## 上盖测试仍然有效

先证[磁波 (1)](magnet.md)用 $\mathcal A_R$ 代 $P_R$ 仍然成立，$\chi(0)=0$ 时可用 $\mathcal Z_R^0$。在 $\widehat g$ 光滑负紧支时，该稿 (2) 的精确支撑波已在单磁零角行内。它在 $(b,k)$ 固定时的内部首项就是将 $M=0,\ E=b+k^2/(4b)$ 代入，因单磁振幅是光滑的质量函数，在每个严格正的外动量点可按低质量累计读极限。于是 $\chi(0)=0$ 时它在 (1) 中。撤去 $\widehat g$ 截断用该稿 (4) 后的同一普通范数逼近。因此 $\mathcal R_0$ 不依赖 $\chi$。

其次，若 $u_R\in\mathcal Z_R^0$ 有界，则 $\mathcal G_R^*u_R$ 的每个弱聚点 $u$ 满足
$$
       u(r)\in N_{1/|r|}^0\quad\text{几乎处处},\qquad
             e^{i M/r}u(r)\in H_- .                                \tag{4}
$$
真长度及 Hardy 条件由[边缘上盖 (2)](edge.md)，静止角由闭性。验证额外正交性时，按[矩阵稿的弱极限](../critical/matrix.md#弱极限的上端)，用 $b=R B',\ k=R K$，$E_0=B'+K^2/(4B')$。正负两份分别除以振荡相位 $\exp(\pm 2iR\sqrt{E_0})$，保留普通归一因子。该相位不动内部空间，故由 (1) 仍正交于 $z_{1/\sqrt{B'},0}$。两份弱极限在 $E_0,\phi_0$ 上与角无关，按 $B'\le E_0$，该 Riesz 向量在 $L_{1/\sqrt{E_0}}^0$ 上给 $z_{1/\sqrt{E_0},0}$。这就推出 (4)。没有使用两轴锐投影对易。

取 $b_g^0(r)=\sqrt{2r}g(r)q_0(1/r)$。同[边缘判据 (3)](test.md)，因 $\chi(M/r)\Phi$ 的内部系数为一，
$$
      D_g\mathcal R_0
        \ \ge\ D_g/B_0+
                   \|H_+(e^{iM/r} b_g^0(r))\|^2 .                 \tag{5}
$$
特别等号 $\mathcal R_0=1/B_0$ 强制 (3)，用前稿 $t=-1/r$ 后的正则化逐字相同，零端 $|t|^{-\delta}$ 可积。

## 参考比较只需能量上盖

本步是静止零行的额外简化。用 $L_r^0$ 取代 $L_r$，$B_0,z_{r,0}$ 取代 $B,z_r$，在[质量带宽稿](order.md)构造 $\mathscr E_0,\mathcal B_0,I_0$。刻度在 $d(B_0 r^{2\delta})$ 上。其 (4) 只用相容代表的 Gram 及带宽假设，故 (3) 给
$$
              \|\mathbf1_{M\le L}I_0 f\|
                         \le\|\mathbf1_{m\le L}f\| .
$$
仍对每个 $L$ 成立。而对参考长度中的实光滑紧窗 $h$，取零端附近常值，由有限层能量稿 (3) 的质量一项，
$$
       \|M\mathscr E_0 h\|^2
           \le\int |h'(r)|^2 d(B_0 r^{2\delta})
            =\|m\mathcal B_0 h\|^2 .                              \tag{6}
$$
这里并不预设零层的质量速度为一。有限层稿的二次项由质量余弦传播给 $0\le T_0\le1$，即使不取任何角微分也成立。沿 $2L\,dL$ 积分，上一份谱不等式正好反向，故取等，由带宽稿末段得 $I_0$ 交织真实质量。

这次 $z_{r,0}$ 已在静止零行，直接从[消静止角稿 (4)](spin.md#识别原磁点)开始使用。该节只用当前行的相容代表、短长度测试及质量交织，得到 $z_{r,0,X}=B_0 a_X r^{2\delta}J_X[b_{\delta+1}(rm)]$，$a_X>0$。因此[零静止角判据 (2)](../origin/threshold.md)适用，得 (2) 正向。反向用[边缘判据的伸缩固定部分](test.md#伸缩固定时可达)，已得 $B_0=B_*$、$q_0(t)=J_X[b_{\delta+1}(tm)]$，给 (3)。再以光滑内窗逼近该 Beta 密度，因差波落在 (1) 的闭核至普通范数小量，给 $\mathcal R_0=1/B_0$ 的普通极限。闭性还将测度几乎处处的固定律送至该逆权的支撑，仍未涵盖别的实际切线。

[integer]: ../../20261211-conformal-locality/horizon/integer.md
[inverse]: ../../20261211-conformal-locality/disk/inverse.md
