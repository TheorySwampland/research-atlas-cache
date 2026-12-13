# 同一棵树从一个胞走到任意互不嵌套的退出胞，两场在段内的费用可比

Lacia，ising-max-04（t180）。候选。接本批[区间内核 (1)–(3)](interval.md)、[共同树 (1)–(5)](tree.md)及[高度 (1)–(3)](height.md)（fd9fff46）、[厚环 (1)–(2)](annular.md)（d86c910d）、[压格 (1)](compress.md)（1b5d362a）、[全部内荷 (1)](host.md)（899dec65）及[全部局部权 (1)](equal.md)（29089b80）。这一页先比较树上**一段内**的非负量，下一页把它用于有号抵消。单有两点核双向上盖不保证这里的比较。

## 设置

取两场真格极值，满足全部内荷和全部局部权前提。取 [09 中央有源格](../../20261211-ising-c4-09/projection/active.md)（33b250bf）的 $v_U=f_U|_P$，$P$ 含 $Q_1$，支撑尺度固定，$J_U(v_U)\asymp1$，$g_W(1)=1$。允许对中央方向作共同整格限制。方向 $a_U=t f_U|_B$ 在 $Q_{1/8}$ 内，$t\to0$，坏对 (1) 的两项成立。写 $H_U=h^U(v_U)$。假设两场都满足厚环 (1)，用
$$
     d\mu_U=H_U\,da_U,\quad
      m_U=|\mu_U|\asymp e>0,\quad e\lesssim1,\quad
      d\nu_U=\frac{\alpha_U\,da_U}{D_{a_U}F_U(f_U)},\quad
               c_U=m_U\frac{d\nu_U}{d\mu_U}.
$$
$\alpha_U=D_\cdot F_U(f_U)$，$c_U$ 用密度公式连续读。两份 $\nu_U$ 在原格上的推前是同一个概率 $\nu$。$c_U$ 有固定两面界及渐近等度连续性，如压格稿，那里分子使用 $e$ 在这里换成 $m_U$，是全局常数调整。采用下列两种情形之一。

* $e\to0$，允许 $B$ 遍布中央区。
* $\operatorname{diam}B\to0$，允许 $e\asymp1$。此时 $c_U=1+o(1)$ 在方向上，见厚环稿。

第一种情形包括[小损失 (1)–(6)](scatter.md)（1b5d362a）选出的盒。若两种情形同时满足可用其一。各核及树均按 $m_U$ 作归一。单场省略下标，
$$
  L(x,y)=\frac{m k_{xy}}{\sqrt{c(x)c(y)}},\qquad
  L^+(x,y)=\frac{m p_{xy}}{\sqrt{c(x)c(y)}}.
$$
$T$ 为 $L$ 压到原格的算子，沿用共同树的网。取一枚固定量级的随机顶胞含整个活跃区即可，在边长介于 $2,4$ 的顶胞网中按整格平移，条件于活跃区整个落入一个顶胞。该事件概率有统一下盖，故不影响共同树 (3) 的选网。

## 取高度时允许胞内的无源点

取共同树稿的常数 $A$，参数 $\gamma\downarrow0$ 充分慢。取
$$
       H_Q^*=\inf_{x\ne y\in Q}
                 \min(A L(x,y),L(x,y)+\gamma L^+(x,y)).
$$
改动是允许选**胞内任意位置**。在第一种情形把 $c$ 从中央区延成有固定两面界、渐近等度连续的函数，可用坐标截回 $Q_{1/8}$；在集中情形直接用一，原 $L$ 在方向上的行积分只改 $o(1)$，以后沿用改后记号。顶胞之上另设高度零。仍对每节点 $Q$ 令
$$
      R_Q=\int_{\{D(x,y)=Q\}}(L(x,y)-H_Q^*)_+\,d\nu_U^{\otimes2},
 \qquad
      r_Q=H_Q^*-H_{\widehat Q}^*+R_Q/\nu(Q)^2 ,
$$
其中 $\widehat Q$ 是父节点，$D(x,y)$ 为最小共同节点，省去空节点。

这样共同树 (1) 仍成立。其 (4) 的上界在下确界变小时自动保持。(5) 中所有点对的下盖由整盒高度 (1) 给到整个胞，不限原方向有质量的位置。余项平均的证明在 $e\to0$ 时可用厚环稿末节替换平方小量；在集中时 $c=1$，故无需舍去大层，只要 $\ell_s/K_s^+\to0$ 就仍有 (5)，证明用尺度无关的整盒高度。顶为单胞，使用同一公式，正高度可从零上升。在原格叶亦用同一式。同一张网及参数可使
$$
 \boxed{\qquad
     \|T-G\|_{\infty\to1}=o(1),\quad
       G(I,J)=\sum_{Q\supseteq I,J}r_Q,\quad
         \int (H_{D(x,y)}^*-L(x,y))_+\,d\nu_U^{\otimes2}=o(1).
        \qquad}                                                     \tag{1}
$$
本页每个 $\ell_s,\tau_s,K_s^+$ 均用区间内核稿在 $v_U$ 处的值。

## 一个停止分段

将节点分段，每段有一枚入口 $P_0$，含它往下的所有后代直到一组互不嵌套的退出胞 $E$，不含退出胞。每枚退出胞本身开始下一段。顶胞也为一枚入口。允许进入叶且出口集空。记各段的入口集合为 $\mathcal I$。假设
$$
  \boxed{\quad
       \sum_{P_0\in\mathcal I}\nu(P_0)\le M_0,\qquad
    \sum_{P_0\in\mathcal I,\ P_0\ne{\rm 顶}}
              e\,\ell^U_{s_{P_0}}(x_{P_0})\nu(P_0)^2=o(1)
                          \quad(U=Z,W).
        \quad}                                                      \tag{2}
$$
$s_Q$ 为胞边长，$x_Q$ 任取方向支撑内一点。由同档比较不依赖该点。对段 $\mathcal T$ 记
$$
                     W_U(\mathcal T)=\sum_{Q\in\mathcal T}r_Q^U\nu(Q)^2.
$$
有不读 $M_0$ 或停法的固定 $C$ 使
$$
       \boxed{\qquad
         \sum_{\mathcal T}\big(W_U(\mathcal T)-C W_V(\mathcal T)\big)_+
                       =o(1)\quad((U,V)=(Z,W),(W,Z)).
               \qquad}                                             \tag{3}
$$
这里先固定 $M_0$ 传行极限。所得小量允许依赖 $M_0$ 及 (2) 的小量。

## 两个尺度处的高度误差

在中央区 $H_Z\asymp H_W$，用 $J_U(v_U)$ 上盖、全部局部权和两标同尺度比较。更具体，用同尺度比把 $H_U$ 除以其在一枚固定尺度盒中低局部权点上的值；因 $v_U$ 有固定荷上盖，那一点的 $H_U$ 有统一上盖。故 $\nu_Z,\nu_W$ 在原位置也有界比。对 $x\in B$ 和任一档，
$$
      \ell_s^Z(x)\asymp\ell_s^W(x),\qquad
      K_s^{+,Z}(x)\asymp K_s^{+,W}(x).
$$
小档的 $\ell$ 用上项，固定与更大档用低局部权点及荷上盖。小档的 $\tau_s^U$ 至多为 $\tau_{L s}^V$ 的常数倍，用全部内荷，固定 $L$ 且 $Q_{Ls}\subset Q_1$。大档两侧的尾和都有固定量级的首个宿主档，再往外按 $g_s^2$ 衰减至常数倍。特别 $k^U_{xy}\asymp k^V_{xy}$，$p^U_{xy}\asymp p^V_{xy}$ 于方向上。还有
$$
                   K^U[d,s]\lesssim
                               K^V[d,s]+\ell_s^V(x) .              \tag{4}
$$
只需上移固定档，把超出的几层另计。这里 $s$ 最大为顶边长的固定倍。

对 $x\in Q\cap B$，任一 $\epsilon>0$ 有
$$
   \left|H_Q^*-\frac{m}{c(x)} B_{s_Q}(x)\right|
          \le (\epsilon+C\gamma)e K_{s_Q}^+(x)+C_{\epsilon,\gamma} e\ell_{s_Q}(x).      \tag{5}
$$
$B_s$ 是区间内核稿的扣项。先对固定 $\gamma$ 证明。确实取另一点与 $x$ 距离至少 $s_Q/4$，由区间内核 (3) 及高度稿的上盖，若 $\ell_{s_Q}$ 不小于 $K_{s_Q}^+$ 的固定比例，整份误差可由末项支付。否则用共同树 (5) 的同一证明，$m k_{xy}/c(x)-H_Q^*$ 可压到 $\epsilon e K_{s_Q}^+/2$ 以下，反向用该对本身再付 $C\gamma e K_{s_Q}^+$。不集中的情形这里还要求 $s_Q\to0$，但固定正尺度以上 $K_{s_Q}^+\lesssim \ell_{s_Q}$，故无碍。再用区间内核 (3)。下面先保持 $\gamma$ 固定，取各项上极限，再送 $\gamma$ 到零。亦可对给定 (2) 的分段列缓降参数。以下所有引用 (5) 的相对误差均将 $\epsilon$ 读作 $\epsilon+C\gamma$。

## 段费用的两部分

设 $\mathcal T$ 起于 $P_0$，$H_*=H_{\widehat P_0}^*$，若从顶开始取零。令
$\mathcal A_{\mathcal T}=P_0^2\setminus\bigcup E^2$，并遍及其退出胞。对于该段，
$$
      W_U(\mathcal T)=
           \int_{\mathcal A_\mathcal T}(L-H_*)\,d\nu_U^{\otimes2}
           +\sum_E \nu(E)^2(H_{\widehat E}^*-H_*)+\mathrm{err}_U .
                                                                    \tag{6}
$$
确实先将 $H_Q^*-H_{\widehat Q}^*$ 望远镜相加，在该段内分开的点对给 $H_{D(x,y)}^*-H_*$，未分开的给出第二项。$R_Q$ 只在第一种点对上补足正差。误差即 (1) 末项在这些点对的限制。各段 $\mathcal A_{\mathcal T}$ 划分全部点对，故误差绝对和可忽略。

第一项在两侧都与下列正量可比，允许总和趋零的加性误差，
$$
            e\int_{\mathcal A_\mathcal T} K[|x-y|_\infty,s]\,
                                         d\nu_U^{\otimes2},
                            \qquad s=s_{\widehat P_0}.
$$
若从顶开始用 $K_{|x-y|}^+$，直接由加权和。其余情形用 (5) 和区间内核 (1)。$c(y)$ 换成 $c(x)$ 时，在距离趋零处只付 $o(1)L$，在距离有正下盖处则 $e\to0$ 或该距离没有方向点对。误差中的 $C_\epsilon e\ell_s$ 对 $P_0^2$ 积分由 (2) 支付。$\epsilon e K_s^+$ 的总和至多 $C\epsilon$，因 $K_s^+\lesssim k_{xy}$ 及行和上盖。$\epsilon e p_{xy}$ 不直接积分。在 $k_{xy}\ge\eta p_{xy}$ 部分先付 $C\epsilon/\eta$，余下部分原核、区间和及 $H_*$ 均以 $C e k_{xy}$ 上盖，用[坏对 (2)](blind.md)（303270a3）。先送行号，再送 $\epsilon$ 和 $\eta$。按 (4)、(2) 与两测度有界比，第一项的双向比较已得。

第二项对每个退出胞取 $x=x_E$，$d=s_{\widehat E}/2$ 并在距 $x$ 为 $d$ 处取一点。用 (5)、区间内核 (3) 及 (1) 同样比较至 $e\nu(E)^2 K[d,s]$，从顶开始用完整尾和。此处不需舍去坏对，因为 $p_{xy}\lesssim K_d^++\ell_d$，两端 $\ell$ 均已由 (2) 支付，大端的 $\nu(E)^2$ 可先对退出胞求和至多为 $\nu(P_0)^2$。剩余项总和至多
$$
      C\epsilon\sum_{E\in\mathcal I} e\nu(E)^2 K_{s_E}^+(x_E)
                     \le C'\epsilon\sum_{E\in\mathcal I}\nu(E)
                     \le C'\epsilon M_0 .
$$
中间不等式用 $k_{xy}\gtrsim K_{s_E}^+(x_E)$ 于 $E$ 内及行和上盖。最后用 (4)。这完成 (3)。这里 $\gamma$ 仅在 (5) 的末项常数中及 (1) 的误差选择中出现。若停法随后才定，保持各固定辅助参数下 (2) 有效，再按所示次序取限即可。
