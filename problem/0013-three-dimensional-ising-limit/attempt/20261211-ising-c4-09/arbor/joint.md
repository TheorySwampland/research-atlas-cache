# 两份大磁荷并存需要多少枚近根

Lacia，ising-max-09。候选。继 04 [混合导数 (1)][relay]（12ef8741）、[单胞斜率 (1)][shift]（268a4ad8）、[沿程亏量 (1)][loss]（10b33bdb）和 01 [双窗单标 (1)–(2)][marker]（d1ba848f）。这里取一份源作背景，另一份源从零加到全量。利用磁荷导数为向量范数的**平方**，从 [对数坐标 (2)](slope.md) 获得比混合导数直接积分更大的增长系数。与[消元树](split.md)相互独立。

## 结论

题定三维临界最近邻单位耦合零场无限自由原格，或其任一实际磁切线的正单位。$a,b$ 为非零非负有限格表或有界紧支体窗，同在 $Q_R$，可重叠。$g=g_R$ 为该单位二点根。设 $F(a+b)<1$，$0<\delta\le1/2$，记
$$
        m=\#\{j:\lambda_j(a+b)\ge1-\delta\},
$$
其中 $\lambda_j$ 为配分的正倒根，计重数。只依模型的 $C$ 使
$$
  \boxed{\qquad
        \log\big(1+g\min\{J(a),J(b)\}\big)
               \le C\big[1+\log(1/\delta)+m\big] .
  \qquad}                                                          \tag{1}
$$
特别，若同一单位中两份磁荷均大于 $B/g$，$B\to\infty$，则合窗的 $1-B^{-\epsilon}$ 以上至少有 $c\log B$ 枚正倒根，$\epsilon,c$ 为固定模型常数。没有假定支撑分离、磁荷质量在首簇占固定比例、或合窗首根有一致余量。结论只强制根数增长。

## 固定一条背景线

先以 $g$ 乘全部磁荷和标记向量的平方范数。下文用 $J$ 表这个无量纲值，故
$$
              g|a|,g|b|\le C_0
$$
由 01 [质量 (3)][count]（514f31c5）。令 $T=\left(\begin{smallmatrix}D&Q\\ Q^*&E\end{smallmatrix}\right)$ 与 $b_a,b_b$ 为[双窗单标][marker]中的自伴算子与两份磁标，已将向量乘 $\sqrt g$。于是 $\|T\|=F(a+b)<1$，$D,E$ 的正负谱读各自倒根。置
$$
                   J(t,s)=J(ta+sb).
$$
固定 $s\in[1/2,1)$，写
$$
 \begin{gathered}
    V=(I-sE)^{-1},\qquad A=D+s QVQ^*,\qquad c=b_a+s QV b_b,\\
    J_0=J(0,s)=s\langle b_b,V b_b\rangle,\qquad
    h(t)=\partial_s J(t,s).
 \end{gathered}
$$
用 Schur 补和方向微分得
$$
 \boxed{\begin{aligned}
    J(t,s)&=J_0+t\langle c,(I-tA)^{-1}c\rangle,\\
    h(t)&=\|V b_b+t V Q^*(I-tA)^{-1}c\|^2 .
 \end{aligned}}                                                     \tag{2}
$$
第二式可直接对 $J=\langle b,(W^{-1}-T)^{-1}b\rangle$ 求导，$W=\operatorname{diag}(tI,sI)$，$t=0$ 按连续性读。由 $sQVQ^*\preceq I-D$ 得
$$
   -I\prec A\prec I,\qquad
      \|c\|^2\le C(1+J_0),\qquad
             \sqrt{1-s}\,\|VQ^*\|\le C .                          \tag{3}
$$
事实上 $\sqrt s\|QV^{1/2}\|\le\sqrt2$，$\|V^{1/2}\|\le(1-s)^{-1/2}$。交换两块后用 (2) 首行，$J(t,s)-J(t,0)$ 是 $s/(1-s\lambda)$ 的正组合，$\lambda<1$。逐项微分即得
$$
                    (1-s)h(t)\le J(t,s)/s\le 2J(t,s).              \tag{4}
$$

$A$ 的 $[1-\delta,1)$ 维数至多 $m$。确实将相应子空间中的 $v$ 送为 $(v,sVQ^*v)$，则 $\operatorname{diag}(I,s^{-1}I)-T$ 的二次型为 $\langle v,(I-A)v\rangle\le\delta\|v\|^2$。改用 $I-T$ 只会更小，向量范数只会增加。用最小最大原理。$E$ 的同一维数也至多 $m$。

## 选择未饱和的背景

取 $P=C_*/\delta$，$C_*$ 为足够大的模型常数。若 $J(b)<2P$ 已得 (1)。否则选 $s_0<s_1\le1$ 使 $J(0,s_0)=P,\ J(0,s_1)=2P$。由质量上盖，$s_0>1/2$。存在 $s\in[s_0,s_1)$ 使
$$
                    (1-s)h(0)\ge c_0 P/(1+m).                      \tag{5}
$$
为证此式，把 $J(0,s)=\sum_\lambda a_\lambda s/(1-s\lambda)$ 按 $E$ 的谱展开，含可能的零项，$a_\lambda\ge0$，总量至多 $C_0$。$\lambda<1-\delta$ 的全部增量至多 $C_0/\delta<P/2$。故某一枚 $\lambda\ge1-\delta$ 的增量至少 $P/(2m)$，同时 $m\ge1$。记 $d=1-\lambda$。若 $1-s_0\ge d$，该项的导数乘 $1-s$ 在 $s=s_0$ 时至少为 $c a_\lambda/(1-s_0)$。为覆盖 $d\ll1-s_0$ 时可能比这更大的增量，取 $1-s=\max\{d,1-s_1\}$，此时至少为 $c a_\lambda/(d+1-s_1)$，上盖所需增量至常数。若 $1-s_0<d$，在 $s_0$ 处至少为 $c a_\lambda(1-s_0)/d^2$，同样足够。若选到 $s_1$ 则略向内移，证明 (5)。

## 沿另一份源增长

固定刚选到的 $s$。记 $U(t)=J(t,s)$，$V_*(t)=\sqrt{(1-s)h(t)}$。两者非减。由 04 [混合导数 (1)][relay]且 $U\ge P\ge1$，
$$
        \partial_t\log h(t)\ge c_1\partial_t\log U(t),\qquad
        V_*(t)\ge c_2\sqrt{P/(1+m)}
                                 \left(U(t)/P\right)^{c_1/2}.      \tag{6}
$$
第二式用 (5) 和 $U(0)\in[P,2P]$。由 (2)–(3) 知 $U(1/2)\le C_3P$。在 $t\ge1/2$ 上取 $z=1-t,\ r=-\log z$，逐项用分式正性得
$$
          0\le d\log U/dr\le 1+(1-t)/t .
$$
右端余项在整条半轴上的积分不超过 $\log2$。因此满足[对数坐标 (1)](slope.md)。

把 (2) 次行中的向量乘 $\sqrt{1-s}$，仅在 $(I-tA)^{-1}$ 的位置保留谱 $\lambda\ge1-\delta$，常数向量保留，所得记为 $W(z)$。远部的范数由 (3) 至多 $C_4\sqrt P/\delta$。取
$$
        U_* = C_5 P\,[(1+m)/\delta^2]^{1/c_1}
$$
使 $U_*>C_3P$，且当 $U\ge U_*$ 时，(6) 使 $V_*\ge 2 C_4\sqrt P/\delta$。若 $U(1)\le U_*$ 已得结论。否则从首次达到 $U_*$ 的 $t_*>1/2$ 起，$\|W\|$ 与 $V_*$ 在二倍内。$W$ 的公共分母与分子次数至多 $m$。在 $[t_*,t]$ 上用[对数坐标 (2)](slope.md)，再用 (4)，得到
$$
      \frac{U(t)}{U_*}
        \le e^{C(1+m)}\frac{V_*(t)}{V_*(t_*)}
        \le e^{C(1+m)}\sqrt{\frac{2(1+m)U(t)}{c_0 P}} .
$$
令 $t\uparrow1$，整理后 $\log U(1)\le C[1+m+\log(1/\delta)]$。因 $J(a)\le J(a+sb)=U(1)$，得 (1)。若从一开始知道某个 $s\ge1/2$ 满足 $P\le J_0\le2P$ 且 $(1-s)h(0)\ge \eta P$，则同一证明给
$$
       \log(1+J(a))
          \le C\left[1+\log P+\log(1/\delta)+\log^+(1/\eta)
                                                +\mathcal C(W)\right] ,
                                                                    \tag{7}
$$
其中 $\mathcal C(W)$ 可用[配对费用 (4)](slope.md)。这里不必由 $m$ 给出 $\eta$。也可在 (5) 只计 $E$ 的实际正磁权原子数。

## 模型与范围

有限图到原格可逐固定窗、按 $\|T\|_2^2=G(a+b,a+b)$、$\|b_a\|^2+\|b_b\|^2=g(|a|+|b|)$ 作[双窗稿][marker]的谱截断取限。也可直接在有限图上操作到 (2)–(5)，但 (6) 需要原格或磁切线上的统一常数。对有界紧支体窗可先作正磨光逼近，$\delta$ 在逼近中取为 $\delta/2$，按零点计数只会使用原窗中本文所列的 $m$ 份。固定窗后取限，未要求 $F(a+b)$ 有跨窗的统一余量。

对于相距至少 $cR$ 的两窗，$G(a,b)\lesssim g^2|a||b|\lesssim1$。这时 $m$ 至多为两窗各自的 $1-2\delta$ 以上根数之和加 $O_c(\delta^{-2})$，这里取 $\delta<1/2$。因为非对角块的 Hilbert–Schmidt 范数平方为 $2G(a,b)$，除去至多 $O_c(\delta^{-2})$ 维后算子范数小于 $\delta$。对任意两份合窗并无这个常数上盖。

本稿只给两份大磁荷并存的必要条件。它没有单凭根数排除磁标在许多不同谱带上分散的情形，未证完整强分枝或 C。

[relay]: ../../20261211-scale-information/gap/relay.md
[shift]: ../../20261211-scale-information/gap/shift.md
[loss]: ../../20261211-scale-information/gap/loss.md
[marker]: ../../20261211-c4-01-dilation-order/polar/marker.md
[count]: ../../20261211-c4-01-dilation-order/rank/count.md
