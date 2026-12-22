# 固定平方边际时共同磁路接触在多少个盒中

全篇固定三维最近邻、精确临界、零场无限自由态和 $p_*=3/2$。记 $G(x)=\langle\sigma_0\sigma_x\rangle$、$A(r)=r^{3/2}G(re_1)$，半径取整数。以下从每个半径 $s$ 的原轴振幅历史定义

$$
 H(s)=1+\sum_{j=1}^s \frac{A(j)^2}{j},\qquad
 \chi_R=\sum_{Q_R}G,\qquad J_R=\chi_R^2/R^3,\qquad
 B_s=\sum_{Q_s}G^2 .
$$

有 $H(s)\asymp B_s$，因 $\ell^1$ 半径 $j$ 的壳有 $\asymp j^2$ 站，$G(z)\ge q(\lVert z\rVert_1)$，而立方壳上 $G(z)\le q(\lVert z\rVert_\infty)$。同理 $J_R\ge c A(R)^2$。在 $A(R)$ 的前缀新高半径，逐壳用 $q(j)\le A(R)j^{-3/2}$ 又给 $J_R\le C A(R)^2$。因此在这些半径，以下界的分子和分母都保留了可从原轴读出的量。[MMS，§5.1](https://arxiv.org/html/1912.07973v4#S5.SS1)

## 共同站如何取样

取一枚固定非负光滑体窗 $f_R(x)=\varphi(x/R)$，在 $Q_{2R}$ 上等于一，支撑在 $Q_{3R}$。令 $F=G f_R$、$V=f_R^{\mathsf T}Gf_R$、$d_R=-\kappa_4(M_{f_R})/V^2$。作两次独立试验。每次按 $f_R(i)f_R(j)G(i-j)/V$ 选源并抽 $ij$ 源电流，另加一份独立真空电流。$S_i$ 是只看第 $i$ 份有源色的源分量，$K_i$ 是该次试验中加真空后的完整源分量。记

$$
 \mathcal T=K_1\cap K_2\cap Q_R,\qquad N=|\mathcal T|,\qquad m=EN,
 \qquad D=\{S_1\cap K_2\ne\varnothing\}.
$$

$D$ 容许在 $Q_R$ 外相遇。单站换源给 $\Pr(x\in K_i)=F_x^2/V$，所以 $m=\sum_{Q_R}F_x^4/V^2\asymp J_R$，用了 $F_x\asymp\chi_R$ 于内窗及 $V\asymp R^3\chi_R$。仓内四端换源在逐站给 $\Pr(D\mid x\in K_1\cap K_2)\ge2/3$，且在未偏置律给 $\Pr(D)\le d_R$。前者重拆同一真实四条磁腿，后者比较补一份真空前后实际两源的避免率。令 $\mathbb P^*$ 是按 $N/m$ 加权的完整报告，$\mathbb P^\dagger=\mathbb P^*(\,\cdot\mid D)$。则 $E[N\mathbf1_D]\ge 2m/3$。在 $\mathbb P^\dagger$ 下 $N>0$，可用 $\mu(x)=\mathbf1_{\{x\in\mathcal T\}}/N$ 给接触站等权。这里保留的本色相遇由两个原有源端和实际整数图决定。[共点换源、去偏与四点 (1)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

## 真实接触站的两点分布

给任意非负确定权 $w(z)$，置 $I_w=\sum_{x,y\in\mathcal T}\mu(x)\mu(y)w(y-x)$。在 $N=0$ 的报告置零。仅需 $w$ 在 $Q_{2R}$ 内的值。对每个 $R$ 有

$$
 E^\dagger\sqrt{I_w}\ \le\ C
 \left[\frac{d_R}{J_R}\sum_{z\in Q_{2R}}w(z)G(z)^2\right]^{1/2}.     \tag{P1}
$$

确实，单套根的两访上界为 $\Pr(x,y\in K_i)\le2 F_xF_yG(x-y)/V$，两套独立。于是
$E[N^2 I_w]\le C m\sum_{z\in Q_{2R}}w(z)G(z)^2$。在原报告上用 Cauchy–Schwarz 得 $E[N\mathbf1_D\sqrt{I_w}]\le\sqrt{\Pr(D)E[N^2 I_w]}$。除以 $E[N\mathbf1_D]$ 即得 (P1)。每个 $R$ 在有限自由宿主成立相同的换源与上下界，固定 $R$ 后耗尽即可。权可只读某一距离环，也可把多个距离按其实际平方泡加权。若取 $w=\mathbf1_{Q_{2R}}$，就收回 $d_R\gtrsim J_R/B_R$。

对整数 $M\ge1$、$1\le s\le R$，在同一完整报告中让 $L_{M,s}$ 表示观察所有电流后，任取 $M$ 枚直径不超过 $s$ 的格立方所能覆盖的最大 $\mu$ 质量。先打破这些盒的重叠，将须覆盖的站分配到其中一盒。各份额平方和至多为 $I_{\mathbf1_{Q_s}}$，所以逐报告有 $L_{M,s}\le\sqrt{M I_{\mathbf1_{Q_s}}}$。从 (P1) 得

$$
 d_R\ \ge\ c\,\frac{J_R}{M H(s)}\,[E^\dagger L_{M,s}]^2
 \ \ge\ c'\,\frac{A(R)^2}{M H(s)}\,[E^\dagger L_{M,s}]^2 .           \tag{P2}
$$

$\Pr^\dagger(L_{M,s}>\eta)\le (C/\eta)\sqrt{M d_R H(s)/J_R}$。这是直接针对原格归一四点的估计。与旧稿先按「两套都访过一盒」的盒数抽样相比，这里标记的是**同一格点**，并允许全部记录给出之后任意选择盖住最多共同站的盒。(P2) 保留了盒内各自承担的接触份额。[原内胞机会数与两本色相遇 (1)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/interior-cell-contact.md)

## 在振幅峰上用旧历史选实格距离

假设全体方差归一磁化场子列均为高斯，则 $d_R\to0$。上面的 $w=\mathbf1_{Q_{2R}}$ 情形及 $B_{2R}\lesssim B_R$ 给 $J_R/B_R\to0$。又 $B_{2R}-B_R\le CJ_R$，故在每个固定倍率 $t>0$ 有 $B_{\lfloor tR\rfloor}/B_R\to1$。在一切满足 $A(R)\to\infty$ 的尺度取

$$
 s_R=\max\{1\le s\le R:H(s)\le A(R)^2\}.
$$

此时 $s_R\to\infty$ 且 $s_R=o(R)$。第一项来自每个固定 $H(s)$ 都有限，第二项来自每个 $\delta>0$ 均有 $H(\lfloor\delta R\rfloor)\gtrsim B_{\lfloor\delta R\rfloor}\gg A(R)^2$。因此在每个这类原半径，

$$
             E^\dagger L_{M,s_R}\le C\sqrt{M d_R}.                    \tag{P3}
$$

特别地，任意固定 $M$ 个由实路选择的盒在此律下只能盖住趋零份额。若在一列原振幅峰上有固定 $M,\eta,\delta>0$ 使 $\Pr^\dagger(L_{M,s_R}\ge\eta)\ge\delta$，(P2) 给 $d_R\ge c\eta^2\delta^2/M$，直接取得固定 $p_*=3/2$ 的非高斯子列。也可只量 $\mathbb P^*$，在该律下以 $1/3+\delta$ 的概率发生同样覆盖就足够。这是因为 $\Pr^*(D)\ge2/3$。证明此充分条件只需在相应尺度能定义 $s_R$。$s_R=o(R)$ 是全高斯反设的进一步结论。

三维原格已有 $B_R/\log R\to\infty$，所以未加额外形状假设也能取到无界的 $A(R)$ 前缀记录。全高斯反设还要求对每个固定 $0<a<b$，每个大 $X$ 在 $[X^a,X^b]$ 内都有 $A(R)\ge(\log X)^{c(a,b)}$。于是 (P3) 同时适用于每张幂窗内的这些峰，历史 $H(s_R)$ 一直从原点累计。接用仓内较强的全尺度壳定理 $A(R)\to\infty$ 后，可在所有充分大的整数使用 (P3)。以上真接触判据及原场紧性继承所引研究稿的复核状态。[带号端点的幂窗反设 (5)](signed-endpoint.md) · [平方泡的超对数增长](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/marginal-shell-scale.md) · [全尺度轴振幅的下盖 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

## 慢变分支的检验

12 月 5 日稿在全尾 $A(r)\asymp\ell(r)$、$\ell$ 为正慢变函数时得到 $d_R\to0$，容许 $A$ 在包络内振荡。特别地，若 $\ell(r)=(\log r)^\alpha\exp[b(\log r)^\gamma]$，其中 $b>0$、$0<\gamma<1$，它的式 (3) 给 $d_R\asymp(\log R)^{\gamma-1}$。在这个原模型的条件分支，以 $T=\log R$ 计，(P3) 给

$$
 \log(R/s_R)=\frac{1-\gamma}{2b\gamma}\,T^{1-\gamma}\log T
                   +O(T^{1-\gamma}),\qquad
 E^\dagger L_{M,s_R}\le C\sqrt{M/T^{1-\gamma}} .                     \tag{P4}
$$

事实上 $H(s)\asymp (\log s)^{2\alpha+1-\gamma}\exp[2b(\log s)^\gamma]$，由轴壳积分或分部积分得到。把 $H(s_R)\asymp A(R)^2$ 取对数并在 $T$ 展开即为首式，取整误差由单个壳增量的相对量趋零支付。尽管 $s_R=R^{1-o(1)}$，在真正相遇且按共同站加权的律下，只用 $o(T^{1-\gamma})$ 个这样大的盒仍盖不住固定的共同站份额。该现象与旧稿的慢变高斯结论相容。原振幅记录及 $B_R/\log R\to\infty$ 还不能给出 (P2) 右端所缺的同一次相遇记录中的覆盖份额。[12 月 5 日的全尾慢变定理 (1)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md)

Panis 的三维反射正长程例取 $J_{xy}\propto |x-y|_1^{-9/2}$，其方差归一极限高斯。该例的红外上界给 $G(x)\lesssim (1+|x|)^{-3/2}$，故 $B_R=O(\log R)$。它和最近邻在是否具备上述发散的振幅记录及 $s_R\to\infty$ 入口上已有差别。把记录转成 (P2) 所需的几何下界，是两者区别还未支付的步骤。[Panis，推论 1.11](https://arxiv.org/html/2309.05797v2#S1.SS2.SSS1) · [长程空间红外界 (3.26)](https://arxiv.org/html/2309.05797v2#S3.E26)
