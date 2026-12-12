# 辅助变换平移误差的一致幂次

端名 `atlas-98`，2026-12-11。本次纸面推导，待独立复核。从[切口分段](split-current.md)推广到长度可变的局域输入，改进[平移误差](comoving.md)的辅助迭代幂次。全文只用原题的无限温全迹。以下 $m$ 始终是辅助变换迭代次数。

## 结论

沿用[平移误差](comoving.md)的记号。取 $S=S_0^z$，$B_b=B^z_{(b,0),0}$，
\[
 v_b=(4b^2-1)/3,\quad W_b=e^{-ikv_b}\theta_b,\quad
 h_b=e^{-ikv_b} B_b+\frac{e^{-ikv_b}-1}{e^{ik}-1}S,\qquad
 \Lambda(m)=\exp\sqrt{\log(e^e+m)\log\log(e^e+m)} .
\]
$\theta_b$ 是零快度变换，$b=1,\tfrac32,2,\ldots$，$k\in[-\pi,\pi]$，零动量处取连续值。有绝对常数 $C$，对全部 $b,k$ 及 $m\ge1$，
\[
 \boxed{\begin{aligned}
 \left\|\sum_{l=0}^{m-1} W_b^l h_b\right\|_k
 &\le C b^2 m^{2/3}\Lambda(m)^C,\\
 \|(\theta_b^m-e^{imv_b k})S\|_k
 &\le \min\{1,C|1-e^{ik}|\,b^2 m^{2/3}\Lambda(m)^C\}.
 \end{aligned}}
 \tag{1}
\]
特别地，$k=p/(m b^2)$ 时，平移误差在有界 $p$ 上为 $O(m^{-1/3}\Lambda(m)^C)$。对任意另一个载体 $B_u$（快度不限），将 $W_b$ 解释为在空间平移谱中逐纤维相乘，还有
\[
 \boxed{\displaystyle
 \|(I-W_b^m)B_u\|_2^2\le C b^2 m^{2/3}\Lambda(m)^C .}
 \tag{2}
\]
这里下标 $2$ 是物理迹范数。若希望在 (2) 只用整数平移，可以将 $m v_b$ 换为最近整数，误差只增加绝对常数。

## 首站的正交分解

令 $\mathcal H_+$ 是站点 $[0,\infty)$ 上可观测量的迹 Hilbert 空间，$E_h$ 为到 $[h,\infty)$ 的迹条件期望，$h\ge1$ 为整数。令 $\Theta=\theta_a$。这是 $\mathcal H_+$ 上的等距映射，且保持 $E_h\mathcal H_+$。记
\[
 R_h=E_h\Theta(I-E_h),\qquad
 \|R_h\|_{2\to2}\le C\sqrt h/a .
 \tag{3}
\]
为证不等式，把 $I-E_h$ 分成按首个非恒等站点 $j=0,\ldots,h-1$ 的正交分解。每一项由[首站公式](split-current.md)式 (25) 得 $\|E_{j+1}\Theta X_j\|_2^2=(1-t_a)\|X_j\|_2^2$，$1-t_a=4\chi_a/a^4$。再投到 $E_h$，按 $j$ 用 Cauchy–Schwarz 即得。

有 $\operatorname{Ran} R_h\subseteq E_h\mathcal H_+\ominus\Theta E_h\mathcal H_+$，因为 $\Theta$ 等距，$\Theta E_h\mathcal H_+\subseteq E_h\mathcal H_+$。因此 $\Theta^l R_h$ 的像随 $l\ge0$ 两两正交。由
\[
 E_h\Theta^l X=\Theta^l E_h X+\sum_{u=0}^{l-1}\Theta^u R_h\Theta^{l-1-u}X
\]
得对 $P_{a,n}=n^{-1}\sum_{l<n}\Theta^l$、$0\le L\le n$，
\[
 \|E_h\Theta^L P_{a,n}X\|_2
 \le\|E_h X\|_2+
 \frac{C\sqrt h}{a n}
 \left[L n^2\|P_{a,n}X\|_2^2+\sum_{v=1}^{n-1} v^2\|P_{a,v}X\|_2^2\right]^{1/2}.
 \tag{4}
\]
其中 $u<L$ 对应长度 $n$ 的平移和，$u\ge L$ 对应长度 $v=L+n-1-u$ 的和。这个不等式无需 $X$ 自身有首站标记。

## 长块的分段公式

取 $h\ge2$。物理输入 $F$ 支撑于 $[0,h-1]$ 且满足
\[
 E_1 F=0,\qquad E_{h-1}\widetilde F=0 ,
 \tag{5}
\]
其中 $\widetilde F$ 为此区间内站点反序。即首站一定被占据，且没有仅占据首站的项。**并未要求每个词都占据末站。** 这允许直接截断指数局域的输入。

采用[切口分段](split-current.md)式 (28)–(29) 的公共序列和零快度换序。对每个切分记前段变换为 $W$，后段为 $W'$，在公共切口 $h$ 的辅助因子坐标中操作。令 $V_j$ 为公共序列在站点 $j$ 的单站乘积，$V_{\ge j}=V_j\cdots V_{h-1}$，$V_{\ge h}=I$。用 $Y_W$ 表示 $WF$ 在这 $h$ 个物理站和辅助坐标中的矩阵。若按对应切分的次序看，$Y_W$ 就是只用前段的 $h$ 站乘积对 $F$ 的共轭，余下辅助槽是恒等。给切分赋非负权 $p_W$，总和为一，令 $Y=\sum_W p_W Y_W$。定义
\[
 X_j=\operatorname{tr}_{[0,h-1]}(V_{\ge j}Y V_{\ge j}^\dagger),\qquad
 G_j=\operatorname{tr}_{[0,h-1]\setminus\{j\}}(V_{\ge j}Y V_{\ge j}^\dagger)
 \quad(0\le j<h),
\]
并定义 $X_h=\operatorname{tr}_{[0,h-1]}Y$。各 $X_j$ 零均值。对单站写 $J_V(G)=\operatorname{tr}_p(V^\dagger G V)$，$E(Z)=J_V(I\otimes Z)$。于是
\[
 \operatorname{tr}_p G_j=X_j,\qquad J_V(G_j)=X_{j+1}.
\]
这是由 $V_{\ge j}=V_j V_{\ge j+1}$ 直接得到的。$X_h$ 是 $E_h\sum p_W WF$ 的切口矩阵。对每个切分，$V_{\ge0}Y_W V_{\ge0}^\dagger$ 在相应次序中恰为仅用后段门对 $F$ 作反向共轭。因为每站 $V_j=V_{R,j}V_{L,j}$，矩形乘积可把所有后段门移到前段门的左边，所有前段门正好消去。故 $X_0$ 在原切口中给出只含后段因子的矩阵平均。给整列与每个前段同时前置同一变换时，$X_0$ 的物理像恰施以此前置变换。

对 $G_0$ 先反转物理站点，再用完整辅助列表的反序坐标。各单门自伴，反向共轭在反序后变为正向共轭。相邻交换的零快度两体矩阵自伴且只作用在辅助因子上，原序与反序可用同一个换序乘积转回公共坐标，详见[切口分段](split-current.md)式 (28)。因此 $G_0$ 在这一反序嵌入中的像是 $E_{h-1}\sum p_W W'\widetilde F$，其未迹掉的物理站为 $h-1$，从而
\[
 \|G_0\|_2=\left\|E_{h-1}\sum_W p_W W'\widetilde F\right\|_2 .
 \tag{6}
\]

以下把 $X_j$ 都嵌入同一原序切口。令 $\zeta=e^{-ik}$，则
\[
 \boxed{\displaystyle
 \|X_h-\zeta^h X_0\|_k
 \le 2\|G_0\|_2+C\sqrt h\left\|E_1\sum_W p_W WF\right\|_2 .}
 \tag{7}
\]
为证此式，把左端写成 $X_{j+1}-\zeta X_j$ 的加相位望远镜和。$j=0$ 直接用[单站 Dirichlet 估计](split-current.md)式 (5)。$j\ge1$ 时可把 $Y$ 先对站点零取迹，因为其后使用的门不碰此站。记所得矩阵为 $\bar Y$，其范数即 (7) 右端的最后一个范数。

对 $j\ge1$ 写
\[
 H_j=G_j-I\otimes X_j,\qquad
 K_j=V_j^\dagger G_jV_j-I\otimes X_{j+1}.
\]
两者的物理偏迹均为零，且
\[
 \sum_{j=1}^{h-1}\|H_j\|_2^2\le\|\bar Y\|_2^2,\qquad
 \sum_{j=1}^{h-1}\|K_j\|_2^2\le\|\bar Y\|_2^2 .
 \tag{8}
\]
事实上，将单站物理偏迹为零的测试矩阵 $D_j$ 嵌入全块。映射 $\bar Y\mapsto H_j$ 的伴随在这类输入上为 $V_{\ge j}^\dagger D_j V_{\ge j}$。再同时用 $V_{\ge1}$ 共轭，得到 $V_1\cdots V_{j-1}D_j V_{j-1}^\dagger\cdots V_1^\dagger$，以 $j$ 为最后一个非恒等物理站点。不同 $j$ 正交。对 $K_j$ 的伴随直接是 $V_{\ge j+1}^\dagger D_jV_{\ge j+1}$，以 $j$ 为第一个非恒等站点。各伴随等距，Bessel 不等式给出 (8)。

现在
\[
 X_{j+1}-\zeta X_j=J_V(H_j)+(E-\zeta I)X_j .
\]
第一项的纤维范数至多 $2\|H_j\|_2$。第二项的纤维范数恰为
\[
 \|(E-\zeta I)X_j\|_k
 =\big(\|X_j\|_2^2-\|EX_j\|_2^2\big)^{1/2}
 \le\|H_j\|_2+\|K_j\|_2 .
 \tag{9}
\]
等号由切口递推得到。$X_j-T E X_j$ 是切口量扣去对下一切口的条件期望，故有首站标记，纤维范数等于点范数。乘相位 $-\zeta$ 即是所需差。不等号把同一差的点范数写成 $V_j^\dagger(I\otimes X_j)V_j$ 的物理无迹部分的范数，用 $G_j=I\otimes X_j+H_j$ 即得。最后按 $j$ 用 Cauchy–Schwarz 和 (8) 就证明了 (7)。

## 长块的多层推论

设 $P=\prod_{i=1}^d P_{a_i,n_i}$，$M=\prod_i n_i$，$M_{>i}=\prod_{j>i} n_j$。若 (5) 成立且有点估计
\[
 \left\|P_{a_i,l}\prod_{j>i} P_{a_j,n_j} F\right\|_2^2
 \le\frac{K}{l M_{>i}}\qquad(1\le l\le n_i,\ 1\le i\le d),
 \tag{10}
\]
则
\[
 \boxed{\displaystyle
 \sup_k\|PF\|_k\le C\sqrt K
 \left[\frac1{\sqrt M}+
 \sqrt h\log(eM)\sum_{i=1}^d \frac1{a_i\sqrt{M_{>i}}}\right].}
 \tag{11}
\]
常数 $C$ 是绝对常数。下面给出从 (4)、(7) 到 (11) 的细节。

由于各门零快度且自伴，空间反射将 $\theta_a$ 换成 $\theta_a^{-1}$。这可用双向有限列并取吸收极限证明，见[单侧检验](one-sided-test.md)对变换可逆性的论证。于是 (10) 同样适用于 $\widetilde F$，因为相互交换的酉算子的正向平均与其伴随作用在同一输入上范数相同。各层次数区间整体平移不改变点范数。

令 $B=\sum_{i=1}^d1/(a_i\sqrt{M_{>i}})$。对任一后缀矩形（首边长度任取 $1\le l\le n_i$，其余用指定全长），各边前置不超过该边长度的非负次数。记所得平均为 $\mathcal P$。逐层应用 (4)，每一层用 (10) 估计方括号内各个点范数。第 $i$ 层平方根中的量至多 $2K l^2/M_{>i}$，所以
\[
 \|E_1\mathcal P F\|_2\le C\sqrt K B,\qquad
 \|E_{h-1}\mathcal P \widetilde F\|_2\le C\sqrt{h K}\, B .
 \tag{12}
\]
没有剩余输入项，因有 (5)。合并 (6)–(7)，每个这样的前段和后段平均所付的代价至多 $C\sqrt{hK}\, B$。

对任一后缀的首边长度 $l\ge2$，置 $L=\lfloor l/2\rfloor$、$n=l-L$，暂记 $\Theta=\theta_{a_i}$ 和 $\mathcal Q=\prod_{j>i}P_{a_j,n_j}$。先取总次数 $(n,n_{i+1},\ldots,n_d)$ 的公共序列，前段在 $(0,\ldots,n-1)$ 和各后边 $(0,\ldots,n_j-1)$ 上独立均匀。后段次数从一到各边长度。再给公共序列及所有前段一起加 $L$ 个前置标签 $a_i$。由 (7)、(12) 以及两次 $X_0$ 的精确消去，
\[
 \|E_h\Theta^L P_{a_i,n}\mathcal QF
  -\Theta^L E_h P_{a_i,n}\mathcal QF\|_k
 \le C\sqrt{hK}\,B .
\]
由两块的平均权重，每次二分只须取较大的尾范数再加此误差。降至首边长度一再进入下一层。空后缀 $E_h F=0$，全部层的二分深度和为 $O(\log(eM))$，故尾部 $E_h PF$ 满足 (11) 的第二项界。$(I-E_1)PF$ 的纤维范数等于点范数，用 (10) 即可。$(E_1-E_h)PF$ 分成首个非恒等站点在 $1,\ldots,h-1$ 的正交分量，各分量纤维范数等于点范数，故相加至多 $\sqrt h\|E_1 PF\|_2$。这就证明了 (11)。

## 适用于大载体的点估计

按[平移误差](comoving.md)式 (3)–(5)，$r_b=1-b^{-2}$，置
\[
 A_b=b^2(I-r_bT)B_b-v_b S,\qquad F_\infty=A_b/b^2 .
\]
$F_\infty$ 在切口零的基本因子与 $b$ 因子上是总张量阶数至多三、共同旋转下自旋一的有界算子，$\|F_\infty\|_2\le C$。它的每个物理 Pauli 词都在站点零有标记且其余部分无迹。令 $F_h$ 为到 $[0,h-1]$ 的条件期望。则 (5) 成立，且
\[
 \sup_k \|F_h-F_\infty\|_k
 =\|F_h-F_\infty\|_2\le C e^{-c(h-1)/b^2}.
 \tag{13}
\]
等号来自首站标记。指数界的常数与 $b$ 无关。

对充分大的 $R$ 取
\[
 h=2+\lceil C_* b^2\log R\rceil,\qquad
 p=\lceil\log R\rceil,\qquad
 d=\left\lfloor\sqrt{\log R/\log\log R}\right\rfloor,\qquad B_*=p^A ,
\]
其中 $C_*$ 足够大使 (13) 至多 $R^{-4}$，$A$ 为下文所需的充分大绝对常数。设
\[
 n=\left\lfloor R^{1/(d+1)}B_*^{-2d/(d+1)}\right\rfloor,\qquad
 n_i=n,\qquad a_i=\lceil b\,n^{i/2} B_*^i\rceil .
 \tag{14}
\]
以下说明 (10) 对 $F_h$ 可取 $K=(Cp)^d$，与 $b$ 无关。与[显式误差](rate.md)的定量点估计相比，只有起始标签和起始次数需要核查。

* 若 $b\ge100(p+2)^2$，先对 $F_\infty$ 作点估计。每个已用子列表的变换像，在把子列表前置、继放标签 $1,b$ 的坐标中，总次数至多三。由[定量点估计](rate.md)式 (3)–(10) 的证明，把起始总阶数由二改为三，把 $3p+4$ 改为 $3p+6$，所有常数的多项式形式保持。新载体穿过第 $i$ 层之前全部标签时，所需小量为
\[
 \epsilon_i\le \frac{\sqrt{1+b^2+\sum_{j<i}(n-1)a_j^2}}{a_i}\le C/B_* .
\]
故每次平均的余项至多 $e^{-3p}$。逐层迭代 (3) 得 (10)，再以 (13) 和平均收缩性换回 $F_h$，因 $n^d\le R$ 可吸收 $R^{-4}$。

* 若 $b<100(p+2)^2$，直接以 $F_h$ 为输入，此时 $h\le C p^5$。将其放在连续 $h$ 个基本标签上，起始总次数至多 $h$。在[显式误差](rate.md)式 (5)–(10) 的证明中，把单站展开、等距坐标和位置计数用到的最大阶数改为 $2h+3p+4=O(p^5)$，累计使用的 Taylor 总阶仍是 $p$。基本因子各自只有秩零和一。其余旧标签与新标签均至少 $a_1$，后者超过 $100(2h+3p+4)^2$，因 $\log n\asymp\sqrt{\log R\log\log R}$。故单站修正的代价仍至多 $(Cp^C\eta_i)^s$，而主部等距。位置计数只需把每个修正可选择的占据位置数从 $O(p)$ 改为 $O(h+p)$，每阶仍只损失多项式。余项于是仍为 $(Cp^C\epsilon_i)^p$，其中
\[
 \epsilon_i\le\frac{\sqrt{h+\sum_{j<i}(n-1)a_j^2}}{a_i}
 \le \frac{C}{B_*}\left(1+\sqrt{\frac{\log R}{n}}\right).
\]
这也使得同一个足够大的 $A$ 可保证每次余项至多 $e^{-3p}$。通道幂次估计用到的 $4p$ 时间截断保持不变，故每层乘数仍为 $Cp$ 除以该层长度。逐层估计证明了 (10)。这一情形不要求把小标签 $b$ 的高阶量化作一致近似。

用 (11) 和 $M=n^d$，有
\[
 \sqrt h \sum_i \frac1{a_i\sqrt{M_{>i}}}
 \le \frac{C\sqrt{\log R}}{\sqrt M}\sum_{i=1}^d B_*^{-i}.
\]
由 (14) 及[显式误差](rate.md)式 (11) 后的取整估计，$\log M\ge\log R-O(\sqrt{\log R\log\log R})$。因此
\[
 \boxed{\displaystyle
 \sup_k\|P A_b\|_k\le C b^2 R^{-1/2}\Lambda(R)^C,\qquad
 \sum_{i=1}^d n a_i^2\le C b^2R .}
 \tag{15}
\]
这里对余下的未截断部分用 (13) 和逐纤维酉性。$\sqrt h$ 与第一级标签中的 $b$ 相消，故估计没有随 $b$ 增长的对数损失。

## 转回辅助迭代

由[平移误差](comoving.md)式 (4) 及相同的交换恒等式，
\[
 \|h_b-A_b\|_k\le C|k|b^4,\qquad
 (I-\theta_a)h_b=(I-W_b)B_a,\qquad
 (e^{ik}-1)h_b=(W_b-I)S .
\]
这些逐纤维恒等式在 $k\ne0$ 时由 $(T-I)B_a=(\theta_a-I)S$ 直接得出，零处由连续 Gram 极限成立。对每层望远镜求和，再将层间的差相加，可得
\[
 h_b=Ph_b+(I-W_b)D,\qquad
 \|D\|_k\le C\sum_i n a_i^2\le C b^2 R ,
\]
其中 $D$ 是已用平均和相应变换的幂作用在 $B_{a_i}$ 上的三角加权和。沿 $W_b$ 求和并用 (15)，取 $R=m^{2/3}$ 得
\[
 \left\|\sum_{l=0}^{m-1}W_b^l h_b\right\|_k
 \le C b^2\left[m^{2/3}\Lambda(m)^C + m b^2 |k|\right].
\]
若 $b^2|k|\le m^{-1/3}$ 则第二项已受控，反之直接用
$\|\sum_{l<m}W_b^l h_b\|_k\le1/|e^{ik}-1|\le Cb^2m^{1/3}$。有界的 $m$ 用 $\|h_b\|_k\le C b^2$。这证明 (1)。

最后，由同一个交换恒等式，对任意固定的 $u$ 有
\[
 (I-W_b^m)B_u=(I-\theta_u)\sum_{l<m}W_b^l h_b .
\]
右侧纤维范数至多 $2\min\{C b^2m^{2/3}\Lambda(m)^C,|e^{ik}-1|^{-1}\}$。平方后按 $dk/(2\pi)$ 积分，利用 $\int_{-\pi}^\pi\min(L^2,|k|^{-2})\,dk\le C L$，得 (2)。将 $m v_b$ 换成最近整数时额外因子的模至多 $|k|$，而 $|e^{ik}-1|\|B_u\|_k\le1$，故新增点范数有绝对界。这些推论控制载体迭代，尚无结论把它等同于原题的哈密顿时间。
