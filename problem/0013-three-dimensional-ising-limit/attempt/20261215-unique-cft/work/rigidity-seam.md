# 共同硬钉后的填缝

对应[字母稿 (5)](../../20261211-ising-c4-07-radial-comparison/channel/letter.md)之后的硬钉步骤。给定内框记录共同固定且所有该格胞报告因子已变成常数。内外仍可各自带任意非负似然。下面直接证明有界目标读数差，允许似然取零。

## 混合下的条件对比

在临界零场自由态 $\nu$ 上，记 $A$ 为共同硬钉站集，$p=1_{\sigma_A=a}$。两种假设分别给远端非负权重 $X,Y$，可包括共同的内侧权重。设这两个权重仅用有限记录 $T$。分别除以 $\mathbb E[pX]$ 与 $\mathbb E[pY]$，都要求为正，仍记为 $X,Y$。令
$$
 F=X-Y,\qquad G=X+Y,\qquad D_B=\frac{\mathbb E[F\mid B]}{\mathbb E[G\mid B]}
$$

对每个包含 $A$ 的有限记录 $B$ 定义最后一个比值，零分母时取零。它是 $p G\,d\nu/2$ 下的有界鞅，$|D_B|\le1$。在起始纤维 $\{\sigma_A=a\}$ 上 $D_A=0$。

设新读小片 $L$。在每份共同硬钉中，$T,L$ 的交叉比至多 $1+e$。则对每个 $t$，
$$
     |P(t\mid B,L)-P(t\mid B)|\le e P(t\mid B).
$$

将此式乘以 $F(t)$ 或 $G(t)$ 后求和，两个预测的增量都至多 $e\mathbb E[G\mid B]$。用 $|D_{B,L}|\le1$ 消去新增的分母，得
$$
                         |D_{B,L}-D_B|\le2e.
$$

若原分母为零，新分母也为零。枚举所有小片 $L_i$，允许重叠。由平方增量正交，
$$
    \int pG D_{A,\cup L_i}^2\,d\nu \le 2\sum_i(2e_i)^2.
$$

故对任一只使用 $A\cup\bigcup_iL_i$ 的单位有界读数 $H$，
$$
 \left|\mathbb E[pXH]-\mathbb E[pYH]\right|
     \le 2\sqrt{\sum_i (2e_i)^2}.                                 \tag{1}
$$

此界对任意重加权直接成立，常数不依赖所固定记录的概率或远端似然的上界。Lean 中 `Tilt`、`Contrast`、`Evidence`、`Pins` 已按这一顺序验证该式。

## 取完整格面

格胞边长 $D$，格距 $a=1/D$。取 $\Sigma=\{|i|_\infty=2D\}$。若全部 $|z|_\infty=2$ 的粗格站都已固定半径 $\lfloor rD\rfloor$ 的内框，$1/2-3s\le r$，则 $\Sigma\setminus A$ 可由 $m$ 个物理直径至多 $3s$ 的小片覆盖，其中 $ms\le11250+s$。这项由 `Seam.cover` 给出。取 $S=\{|i|_\infty\le3D/2\}$ 与任一位于 $|i|_\infty\ge5D/2$ 的有限集 $T'$，整面距 $S\cup T'$ 至少物理距离 $1/2$。

设共同内权重为 $U(S)$，目标读数为 $H(S)$，两种外权重为 $V(T'),V'(T')$。在 (1) 中使用的远端为 $S\cup T'$，两份归一化前的权重分别是 $UV,UV'$。条件到 $A\cup\Sigma$ 后，内外由最近邻性分离，故两个加权读数都可把 $H$ 换成同一函数
$$
  \frac{\mathbb E[UH\mid A,\Sigma]}{\mathbb E[U\mid A,\Sigma]} .
$$

共同硬钉在两侧的位置均任意。条件分母可为零，代替函数仍可取零。若 $a\le s$ 且 $s$ 足够小，严格滑动幂给小片上盖 $e_i\le C(6s)^\alpha$，其中 $\alpha>1/2$。代入 (1) 得 $O(s^{\alpha-1/2})$。相应 Lean 入口为 `PinnedCut`、`Patch` 与 `Seam` 的 `seam_estimate`。

本结论从共同内框记录开始。把字母条件转化成近似共同的内框记录，仍由[逐字母偏差](rigidity-letter.md)和整圈逐次读取承担。
