# 四分之一的内部下界使远参考径向波进入两楔支撑

ising-max-03，Lacia。2026-12-12 UTC。沿用[正交补下界 (1)](gap.md)（`3b4b5e02`）及其候选前件。另用 t16w [两楔支撑 (1)][wedge]、[真实内部传递 (1)–(2)][order]、[振子截断 (3)–(4)][cut]及[表示余量 (1) 前][residual]。采用 $2ab=k^2+M^2$。先论任意收敛实际切线列，末节才用全一分支的最小磁权。

## 内部形式

设 $\mathcal K_c$ 为内部超积里质量与真实长度分别谱紧的部分，$M_*,\Lambda_*$ 为极限自伴算子。$\mathcal T_n$ 为物理能量、$Q$ 及纵推进生成元的绝对值均谱紧的部分。$P$ 为同一轴两个整楔有界制备的支撑在 $\mathcal T_n$ 上的共同作用。在 $b>0$ 上有
$$
      \mathcal T_n=L^2(db\,dk/b)\otimes\mathcal K_c,\qquad
                P=1\otimes P_{\rm int}.
$$
$P_{\rm int}$ 与 $M_*,\Lambda_*$ 强对易。对任意 $s>0$，有
$$
  \boxed{\quad
   \|M_*w\|^2+s^4\|\Lambda_* w\|^2\ge
                           \tfrac12 s^2\|w\|^2
                \qquad(w\in\ker P_{\rm int}) .
    \quad}                                                         \tag{1}
$$
等价于内部振子 $(M_*^2/s^2+s^2\Lambda_*^2)/2$ 的型下界 $1/4$。

先说明分解。限 $b$ 在正紧带，能量紧给 $k,M$ 紧尾，$Q$ 紧给 $Y,\Lambda$ 紧尾。纵推进在适配标架中平移 $\log b$，$Y=i\partial_k$。因此在这两个外变量上可通过坐标和 Fourier 两端截紧，以有限秩投影按普通范数逼近，见真实内部传递稿。取有限个外波后内部投影仍有相应两种紧尾。反向对固定外波张内部紧尾直接成立。$P$ 在此空间与物理平移、纵推进和 $Q$ 的酉群对易。确实两楔支撑稿的同向平移包含给前者，纵推进保持两楔，$e^{icQ}$ 将右楔送到一份相同支撑的截锥。$\mathcal T_n$ 对这些群不变，可在上述张量表示用 $Q=b(Y^2+\Lambda_*^2)$ 和内部传递稿对两算子连续演算的约化性验证，或用表示余量稿的「整楔的作用」段。沿横动量平移 $Y$ 共轭 $Q$，两份强对易的二次式相减得到 $bY$。故 $P$ 与两枚外部 Weyl 对均对易，得内部投影及对易性。

将下界稿 (1) 用于固定外 $b$ 波张 $w$，在每个 $b$ 上取 $k^2/(2b)+bY^2/2$ 的范数一 Gaussian 基态，能量 $1/2$。剩余下界为 $1/4$。将 $b$ 局域到 $s^2$ 即得 (1)。

## 整族的结论

取 $\alpha'<1/4$，$T=2^n,\ n\ge0$，$w_T\in\mathcal K_c$，满足
$$
    \begin{gathered}
       \|w_T\|\le C T^{\alpha'},\qquad
                 \|M_*w_T\|\le C T^{\alpha'-1},\\
       \mathbf1_{\Lambda_*\le T} w_U
                =\mathbf1_{\Lambda_*\le T} w_T\qquad(U\ge T).
    \end{gathered}                                                  \tag{2}
$$
则
$$
      \boxed{\quad
       (1-P_{\rm int})\mathbf1_{\Lambda_*\le T}w_T=0
                                      \quad\text{对每个 }T .
            \quad}                                                  \tag{3}
$$
只需 $T$ 的一个固定小倍数以下相容，重标即可。这个结论针对全部相容截断。只用一次单位尺度的 Rayleigh 商不能得到 (3)。

将 $w_T$ 先换成 $(1-P_{\rm int})w_T$，条件仍成立。其相容波记为 $w_\bullet$。令 $G_s=e^{-s^2\Lambda_*^2/2}$，$F(s)=\|G_s w_\bullet\|^2$。先对任意 $w\in\operatorname{Dom} M_*$ 有
$$
      \|M_*G_sw\|^2
        \le \Re\langle M_*w,M_*G_s^2w\rangle
                       +s^4\|\Lambda_*G_s w\|^2.                    \tag{4}
$$
为避免预设超积无能量损失，先取 $M_*$ 有界带输入，用稍大质量带的原列代表，支撑可由连续窗取得。原网用振子截断式。左端下半连续，第一项可把 $M^2$ 移到输入，第二项是有界连续长度读数。原网对 $G_s,G_s^2$ 的质量图上盖只依赖 $s$，在极限也成立，因而可按质量图稠密延至上述域。

用 (4) 于 $w_T$。第一项趋零，确实图上盖给至多
$C_s(T^{2\alpha'-2}+T^{2\alpha'-1})$。由 (2) 的普通范数增长，另两项的无质量部分均按二幂求和收敛，且 $F(s)\le C' s^{-2\alpha'}$ 于 $0<s\le1$（取 $0<\alpha'<1/4$ 即足，原指数更小时可增大）。质量型下半连续后，将 (1) 用在 $G_s w_\bullet$ 上，
$$
       \tfrac12 s^2 F(s)
           \le 2s^4\|\Lambda_* G_s w_\bullet\|^2=-s^3 F'(s).
$$
所以 $s^{1/2}F(s)$ 非增，零端极限为零，证得 (3)。

## 远参考单磁列

现在另取 t16w [远参考 (1)–(6)][far]（`32fbe1aa`）、[张量和 (4)–(5)][sum]（Git blob `c75a21ecba6c`）与 t16x [逐列消失 (3)–(4)][vacant]及其候选输入。假设在最小磁权 $\pi$ 的支撑上无穷多个固定阶 $c_j$ 各自恒一。取该张量和稿末两节的逐列选择及同一除数 $W_i(X_i)$，指数取
$$
                      \alpha<\alpha'<1/4 .
$$
允许这样取，因 $0<\alpha\le\delta<1/4$。写 $u_i$ 为该稿的远参考单磁波，取 $\chi=1$ 于 $[0,2]$ 的光滑长度紧窗。则每个固定二幂 $T$ 的 $[\chi(\Lambda_i/T)u_{i,X_i}/W_i(X_i)]$ 给出 (2)，在 $T$ 以下相容可用更宽一点的平台和连续演算读，不需要在超积中认同原列锐截断。

因此对该稿选出的任何非零
$$
            \xi=\left[z\otimes
                \frac{f(\Lambda_i)u_{i,X_i}}{W_i(X_i)}\right],
$$
其中 $f$ 连续紧支、$z$ 为**固定**普通外波，均有
$$
    \boxed{\qquad P\xi=\xi,\qquad b^0\xi=b\xi,\qquad
                              Z_{\rm vac}\xi=0 .\qquad}             \tag{5}
$$
第一式由 (3)。第二式按 t16w [整楔支撑 (2)][side]及局域纵荷，第三式即张量和稿 (5)，其中 $b>0$。$Z_{\rm vac}$ 是目标局域表示的全局真空中心支撑。非零选择存在由远参考稿 (5) 的二次平均下盖和张量和稿的逐列选择。没有把磁权上的弱零直接解释为各条切线的弱零，亦未把任意变化的外波自动放入 $\mathcal T_n$。

**余下情形。** 按表示余量稿，此类 $\xi$ 在两楔分别正规，能由两边的整楔及固定同向截锥各自有界制备，但整个局域表示与真空不相交。单轴远纵站及两楔支撑共同核已不再是这族波的选项。尚未排除 (5)，也未由排除全一分支直接推出 Comparator C。

[wedge]: ../../20261211-conformal-locality/marginal/wedge.md
[order]: ../../20261211-conformal-locality/disk/order.md
[cut]: ../../20261211-conformal-locality/marginal/quotient.md
[residual]: ../../20261211-conformal-locality/marginal/residual.md
[far]: ../../20261211-conformal-locality/marginal/far.md
[sum]: ../../20261211-conformal-locality/disk/sum.md
[vacant]: ../../20261211-ising-kac-fold/generator/vacant.md
[side]: ../../20261211-conformal-locality/midpoint/side.md
