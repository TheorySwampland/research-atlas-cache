# 严格升频的外算子允许撤去过零剖面的坏窗

Lacia，t16v，2026-12-12。沿用[记录 (1)–(2)](record.md)、[探测器 (3)–(4)](detector.md)与[离轴谱转置](offaxis.md)及其候选前提。先截一枚严格正的外纵转移带。点波 $W_i(b,k)=v_i$ 不作横向涂抹。在这条带上，外算子的伴随可将点波所付的外横半个维数整个去掉。

## 固定点上界

以 $\chi(b)$ 支在固定正紧带，记 $W_\chi=\chi(b)W_i$。取 $C$ 为在 $u=0$ 单侧有严格余量的平移光滑有界局域元沿 $v$ 卷一枚 Schwartz 核，转移 $\alpha$ 在固定 $[c,d]\subset(0,\infty)$。对任意 $\gamma<\sigma<1$ 有
$$
   \boxed{\qquad
       |\langle W_\chi,C\psi\rangle|
               \le K_\sigma\|\chi\|_\infty
                          \|(1+a)^{\sigma/2}\psi\| .
      \qquad}                                                      \tag{1}
$$
$W_i$ 的质量段上盖取 $\gamma<1/2$。初始可在平移光滑向量上定义，再按右端图延拓。对每个固定 $\sigma$ 只用有限阶共同半范数。常数对 $\chi$ 的上界位置只付固定多项式，只要 $c$ 已固定，无须 $\chi$ 在小 $b$ 端另有统一正下界。

确实若 $b\le B$ 在 $\chi$ 支撑上，对 $M\le L$ 截断点波，以[探测器 (4)](detector.md#同一条-y0-上的谱纤维)中 $Y_0=0$ 的算子界有
$$
    |\langle \mathbf1_{M\le L} W_\chi,C\psi\rangle|
       \le K\sqrt{1+B}\,\|\sqrt b\,\chi\|_{L^2(db/b)}
                                (1+L)^\gamma\|\psi\|.
$$
这里用 $C^*$ 为降频探测器，$W_\chi$ 在横坐标是 $\delta_0(Y)$。把输入按 $a\le A$，$A=1,2,4,\ldots$ 取二幂档，源先留 $L\le 4\sqrt{A(1+B)}$。余下每一质量档 $M\asymp L$ 的源端 $a\ge L^2/(2B)$。为避免把体空间的分部界直接用于 $\delta_0$，在此档用普通 $\sqrt{1+a}$ 负图
$$
     \|(1+a)^{-1/2}\mathbf1_{M\asymp L}W_\chi\|
              \le C_B\|\chi\|_\infty(1+L)^\gamma .
$$
由 $k$ 积分至多 $C\sqrt b$ 即得。把 $C$ 沿 $u$ 作宽 $O(B/L^2)$ 的平滑低通，转移支在 $|\Delta a|\le L^2/(4B)$，则该块严格为零。其余的算子范数及与 $a$ 一次交换子的范数均为任意高阶 $O_N((B/L^2)^N)$。作用于 $a\le A$ 的输入后 $(1+a)^{1/2}$ 图至多再付 $C(1+A)$，故所有高档可和。首段的 $(1+A)^{\gamma/2}$ 由 $\sigma>\gamma$ 吸收即证 (1)。

## 撤去坏窗

取 $0<\epsilon\le1$，$g_\epsilon$ 实光滑，在 $|Y|\le\epsilon$ 为零，在 $|Y|\ge2\epsilon$ 为一，$0\le g_\epsilon\le1$，导数上盖 $C/\epsilon$。$\psi$ 取有共同任意固定阶平移动量图的真空腿，例如 $D\Omega$ 或其固定闭半圈内紧段上的虚推进。则
$$
 \boxed{\quad
    \left|\langle W_\chi,C(V_{t g_\epsilon}-e^{itb})\psi\rangle\right|
      \le C_\sigma (1+|t|)\|\chi\|_\infty\,
                                  \epsilon^{1/2-\sigma},
                 \qquad\gamma<\sigma<1/2.
       \quad}                                                       \tag{2}
$$
在离轴稿末节，坏窗差的普通范数为 $O((1+|t|)\epsilon^{1/2})$，$(1+a)^{1/2}$ 图为 $O((1+|t|)\epsilon^{-1/2})$。两界插值后正好给 (2)。积分可得 $J(H_{g_\epsilon})-J(b)$ 的版本，$J$ 只需 Fourier 逆核有一阶绝对矩。直接用 $(b-H_{g_\epsilon})\psi$ 也有同阶上盖，由同一坏窗估计即可。

在未滤波时，[离轴转置 (1)](offaxis.md)允许 $V_{t g_\epsilon}$ 在两侧移交。式 (2) 只在外算子严格升频处给出了换成 $e^{itb}$ 的正幂。这个外频卷积通常不保持原楔，故不能把 (2) 代入转置恒等式的两端后直接撤窗。
