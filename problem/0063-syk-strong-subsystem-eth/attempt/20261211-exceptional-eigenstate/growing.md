# 随维数增长的低阶投影和能量转移谱

**状态。** 本文给出 [ladder.md](ladder.md) 的增长阶加强，尚待独立复核。对任意固定 $0<\delta<2/5$，给出前 $\lfloor N^\delta\rfloor$ 个非平凡能量转移慢模的同时估计。证明还给出去除热方向后的单个 Clifford 阶和一段低阶的 Hilbert–Schmidt 投影界。所求最大本征态缺陷仍有从 Hilbert–Schmidt 到算符范数的缺口。

## 结论

沿用 [ladder.md](ladder.md) 的记号和正号 $H$ 的 Hermite 多项式。该文的公式以下记为 (L.1) 等。全空间的偶阶矩阵与 $\bigoplus_{s\ {\rm even}}\mathcal F_s$ 等距对应，正宇称块与 $\bigoplus_{s<N/2,\ s\ {\rm even}}\mathcal F_s$ 等距对应。两者的 Hilbert–Schmidt 范数均以各自的归一化迹定义。低阶 $\mathcal F_s$ 在这两种表示中完全相同。记

$$
 \mathscr L=\frac{\sqrt N}{4}[H,\cdot],\qquad
 \mathsf T_{ij}=\binom N4^{-1}
     \sum_{|I|=4}|\langle\psi_i,\gamma_I\psi_j\rangle|^2,\qquad
 E=N(I-\mathsf T).
$$

$\mathsf T$ 取正宇称全谱，特征值 $\lambda_1\ge\lambda_2\ge\cdots$。其向量与能量对角矩阵等同，使用 $\|x\|_2^2=D_+^{-1}\sum_j|x_j|^2$。写

$$
 \kappa_s=\frac{(N-2s)^4-(6N-8)(N-2s)^2+3N(N-2)}
                  {N(N-1)(N-2)(N-3)},\qquad
 \mu_j=N(1-\kappa_{4j}),\quad p_j=\frac{h_j(H)}{\sqrt{j!}} .
$$

阶 $s$ 的热方向在 $4\mid s$ 时为四形式 $T^{\wedge(s/4)}$ 所张成的直线，其余正偶阶取零子空间。以 $W_s$ 记它在 $\mathcal F_s$ 内的正交补，$Q_s$ 为到 $W_s$ 的正交投影。任意方向均可依赖样本。

固定 $0<\delta<2/5$ 并令 $K=\lfloor N^\delta\rfloor$。存在只依赖于 $\delta$ 的 $C_\delta<\infty$ 和 $b_\delta>0$，使 (1)、(2) 与下述简单谱结论以趋一概率同时成立。式 (3) 另外给出概率阶。

**低阶投影。** 在全矩阵空间或正宇称块中，对任意 $\|x\|_2=1$ 的矩阵 $x$ 和实数 $\omega$，令 $\eta=\|(\mathscr L-\omega I)x\|_2$。有

$$
 \max_{2\le s\le4K,\ s\ {\rm even}}\|Q_s x\|_2^2
 \le C_\delta\left(\frac1{\log N}+(\log N)\eta^2\right),
 \qquad
 \sum_{\substack{2\le s\le4K\\s\ {\rm even}}}\|Q_s x\|_2^2
 \le 1-b_\delta+C_\delta(\log N)^2\eta^2 .
 \tag{1}
$$

还可在第二式将上限改为 $2\le M\le4K$ 并用上界 $C_\delta(1+\log M)((\log N)^{-1}+(\log N)\eta^2)$。第二式的固定正缺口在 $M$ 为 $N$ 的幂时仍有效。

**对角压缩。** 对所有 $2\le s\le 4K$ 的偶数 $s$ 同时成立

$$
 \left\|\mathcal J_s^\ast\mathcal D\mathcal J_s-\Pi_s^{\rm th}\right\|
 \le C_\delta/\log N ,
 \tag{2}
$$

其中 $\mathcal D$ 是正宇称能量对角投影，$\mathcal J_s,\Pi_s^{\rm th}$ 如 (L.36)。这给出 [rank.md](rank.md) 中全谱归一化矩阵的增长阶界。

**低谱。** $\mathsf T$ 的前 $K+1$ 个特征值简单。取相应的实单位特征向量 $e_j$ 对应于 $\lambda_{j+1}$，符号按 $p_j$ 选择，则

$$
 \boxed{\displaystyle
 \sum_{j=0}^K\left(
       |N(1-\lambda_{j+1})-\mu_j|
        +\|e_j-p_j\|_2^2\right)
       =O_{\Pr}\left(\frac{(K+1)^5}{N^2}\right)=o_{\Pr}(1).}
 \tag{3}
$$

对任意给定的失败概率容限，右侧 $O_{\Pr}$ 可取为依赖该容限的常数倍。特别地前 $K+1$ 个特征值与相应 $\kappa_{4j}$ 的误差绝对值之和为 $O_{\Pr}((K+1)^5/N^3)$。第一项 $j=0$ 是常数模。

证明用两个截断。在证明 (1) 时取阶数 $R$ 为比 $K$ 高的一个小幂，以便在 $K$ 和 $R$ 之间保留对数多个尺度。在证明 (3) 时先对比目标 $K$ 更长的 Hermite 序列使用 (1)，以排除其间夹杂的其他慢模。下文给出随阶数变化的界，不能直接将 (L.1) 中的固定阶常数视为一致。

## 增长阶的正交换子

固定 $\delta<\rho<2/5$，令 $R=2\lfloor N^\rho/2\rfloor$。以下各底层估计在同一高概率事件上成立，所有中间算符只需用于阶数不超过 $4R$ 的输入，端点多出的固定个数阶无碍。由 (L.6)、(L.9)–(L.13)，在 (L.7) 及其证明中可取

$$
 \epsilon_N=N^{-1+\chi},\qquad 0<\chi<1-2\rho,
$$

使两个底层矩阵的中心部分范数均至多 $\epsilon_N$，同时 $\|G-I\|\le C/N$ 和 $\|\mathsf F\|\le C/\sqrt N$。这只用 $\sqrt{\log N}/N=o(\epsilon_N)$ 和 Markov 不等式。因 $R^2\epsilon_N=o(1)$，(L.7)、(L.14)、(L.16) 的证明在上述范围直接给出

$$
 \|Q\|\le C,\qquad
 \|Z_s\|\le C s,\qquad
 \langle z,Z_s z\rangle\le (1+o(1))\lfloor s/3\rfloor\|z\|^2
 \quad(z\in\mathcal P_s).
 \tag{4}
$$

这里 $Q=(\{a_j,t_i^\ast\})_{ji}$ 是 (L.14) 的块算符，与投影 $Q_s$ 不同。$\mathcal P_s=\mathcal F_s\cap\ker b$，$P$ 是这些子空间直和的投影。$b^\ast=2L_T/\sqrt N$，$D=\sum_i t_i^\ast a_i$，$\mathscr L=D+D^\ast$。以下重新估计 (L.15)、(L.18) 中会限制阶数的项。

### 外乘的误差

在 $\mathcal F_s$ 上，

$$
 \|[b,b^\ast]-I\|\le C(s+1)/N,\qquad
 \|[\mathscr L,b^\ast]\|+\|[\mathscr L,b]\|
       \le C(s+1)^2/N .
 \tag{5}
$$

第一式中，(L.15) 证明的三产生三湮灭项正是 $-4Z_s/N$，改用 (4)。其余一体、二体项仍为 $O(s/N+s^2/N^2)$，标量项与一的差由 $\|G-I\|$ 控制。第二式中 $[D,b^\ast]=0$。在 $[D^\ast,b^\ast]$ 的一重收缩中，去掉 $2/\sqrt N$ 和总符号后得到

$$
 \sum_{i,k} c_i t_k^\ast L_{a_k T_i}^\ast .
$$

最右侧向量列 $x\mapsto(L_{a_kT_i}^\ast x)_{ik}$ 由 (L.4) 和二对二展平给出 $C(s+1)/\sqrt N$ 的范数界。随后按 $k$ 作用的 $(t_k^\ast)_k$ 行由 (4) 给出 $C\sqrt{s+1}$，再按 $i$ 作用的 $(c_i)_i$ 行也至多 $C\sqrt{s+1}$。故乘回 $2/\sqrt N$ 后得到所需界。二重收缩的底层映射由一形式到三形式，(L.15) 证明及 (L.4) 已给出 $C(s+1)^2/N$。三重收缩为零。取伴随可得其余交换子界。

### 一次导数的误差

沿用 (L.18)–(L.21)。为区别于下文极分解，记 $V=(I-P)DP$ 为 (L.20) 的泄漏。由 (5) 和 $bb^\ast\succeq I/2$，

$$
 \|V|_{\mathcal F_s}\|\le C(s+1)^2/N .
 \tag{6}
$$

还须改进 (L.19) 中 $E'$ 与 $D$ 的交换子。将 (L.7) 的增强项显式扣掉后，余项在辅助指标上是三种正规序提升，底层是 $G-I$、$A^{(1)}$ 的中心部分带负号再减去 $3I/(N-1)$、以及 $B^{(2)}$。三者的范数均至多 $C\epsilon_N$，包括 $B^{(2)}$ 的期望。故 (L.19) 的 $E'$ 是三项之和，每项可写成

$$
 \mathcal A_m^\ast (B_m\otimes I)\mathcal A_m,\qquad
 \mathcal A_m x=(a_{i_m}\cdots a_{i_1}x)_{i_1,\ldots,i_m},
 \qquad 1\le m\le3,\qquad \|B_m\|\le C\epsilon_N .
$$

原来的辅助指标用 $i_1$，其余指标中只取递增元，在全指标空间上将矩阵补零即可。这给出带 $c_i,a_j$ 外层因子的 (L.19)，没有额外的维数因子。

每个 $\mathcal A_m$ 及相应产生行的范数至多 $C_m(s+1)^{m/2}$。与 $D$ 作交换子后仍有同阶的界，这里交换子意指在相应一端作用 $I\otimes D$。事实上逐个因子计算，

$$
 [D,c_j]=t_j^\ast,\qquad
 [D,a_j]=-\sum_i\{a_j,t_i^\ast\}a_i .
$$

第一种替换把一个产生行换成 $(t_j^\ast)_j$，第二种把一个湮灭列换成 $-Q(a_i)_i$。其余指标作为辅助张量因子，调整次序只需酉置换。由 (4) 两种替换的范数仍是 $O(\sqrt{s+1})$，其余有限个因子不变。因此 $\|[E',D]|_{\mathcal F_s}\|\le C(s+1)^3\epsilon_N=O(s+1)$。
现在 (L.19)–(L.21) 给出 (L.18) 的全部结论，对 $1\le s\le 2R$ 的常数一致。具体地 $E'$ 本身为 $O(s(s+1)^2\epsilon_N)=o(s)$，$\|[Z,D]\|=O(s)$，而压缩产生的 $C_{\mathrm{full}}V$ 和 $[V^\ast V,D_0]$ 各至多 $O(s)$，用 (6) 即可。

## 正交分解及总误差

以下用极分解替换 (L.22) 中固定次数的幂估计。记

$$
 B=b^\ast b,\qquad S=(bb^\ast)^{1/2},\qquad
 U=b^\ast S^{-1},\qquad
 S^2=B+I+F,\quad F=[b,b^\ast]-I .
$$

只在所用低阶取逆，因 (5) 有 $S\ge I/\sqrt2$。下标 $s$ 表示该算符以 $\mathcal F_s$ 为输入的限制。$U_s$ 把 $\mathcal F_s$ 等距映到 $\mathcal P_{s+4}^\perp\cap\mathcal F_{s+4}$。特别地，

$$
 \mathcal F_s=\bigoplus_{j=0}^{\lfloor s/4\rfloor}
     U^j\mathcal P_{s-4j}
 \quad\text{为正交直和},\qquad
 B U=U S^2.
 \tag{7}
$$

后式由 $b^\ast=US$ 直接得到。由 $\|F_s\|\le C(s+1)/N$ 和 (7) 递推，有 $\|B_s\|\le\lfloor s/4\rfloor+C(s+1)^2/N$。特别是 $\|b^\ast|_{\mathcal F_s}\|=O(\sqrt{s+1})$。

### 极分解的交换子

令 $Y=[\mathscr L,b^\ast]$，$Z'=[\mathscr L,U]$。对阶数不超过 $2R$ 的输入，在所用范围内有

$$
 \|Z' U^h\|\le \frac{C R^2}{N\sqrt{h+1}},
 \quad 0\le h\le K,\qquad
 \text{要求 }U^h\text{ 的输出阶数不超过 }2R .
 \tag{8}
$$

为证此式，固定 $s$ 和 $p=s\pm2$，用 $\mathscr L_{p,s}$ 表示从第 $s$ 阶到第 $p$ 阶的块。设 $Y_{ps},Z'_{ps}$ 的两个指标指从 $s$ 到 $p+4$ 的块。则

$$
 Y_{ps}=\mathscr L_{p+4,s+4}U_s S_s-U_p S_p\mathscr L_{p,s},
 \quad
 Z'_{ps}=\mathscr L_{p+4,s+4}U_s-U_p\mathscr L_{p,s}.
$$

设 $X=U_p^\ast Z'_{ps}$。由自伴性，

$$
 \begin{aligned}
 (I-U_p U_p^\ast)Z'_{ps}
   &=(I-U_p U_p^\ast)Y_{ps} S_s^{-1},\\
 S_p X+X S_s&=U_p^\ast Y_{ps}+Y_{sp}^\ast U_s .
 \end{aligned}
 \tag{9}
$$

若 $p<0$，只需第一式，令 $U_p$ 的像为零。第二式右侧记为 $J$，其范数由 (5) 至多 $C R^2/N$。解为 $\int_0^\infty e^{-tS_p}J e^{-tS_s}\,dt$，这由对被积函数求导可验。

当 $s\ge4h$ 时令 $V_h=U^h|_{\mathcal F_{s-4h}}$。重复 (7) 得

$$
 \|S_s^2 V_h-V_h(B_{s-4h}+(h+1)I)\|
 \le C(h+1)R/N .
$$

若 $P_{<}=\mathbf1_{S_s^2<(h+1)/2}$，则 $\|P_{<}V_h\|\le C R/N$。确实，左乘此投影，左侧成为 $B_1 X-XB_2$，$X=P_{<}V_h$，其中 $B_1\le (h+1)I/2$ 在其子空间上成立，$B_2\ge(h+1)I$。将 $e^{tB_1}(B_1 X-XB_2)e^{-tB_2}$ 从零积分到无穷，得到至多 $2/(h+1)$ 倍的反解范数。因而

$$
 \|S_s^{-1}V_h\|\le\frac C{\sqrt{h+1}},\qquad
 \|e^{-tS_s}V_h\|
 \le e^{-t\sqrt{(h+1)/2}}+(C R/N)e^{-t/\sqrt2}.
$$

用在 (9) 的两个式子中得到 (8)，其中 $R/N\le C/\sqrt{h+1}$。合并各阶时每个块只有两个可能的阶数位移，不增加随 $R$ 增长的因子。

### 同时作用于各个副本

令 $\mathcal K_R$ 是 (L.25) 的正偶阶 $\ker b$ 截断，$w_j\in\mathcal K_R$，$0\le j\le K$。由 (7) 得 $\|\sum_j U^j w_j\|^2=\sum_j\|w_j\|^2$，因 $R+4K\le2R$ 对充分大 $N$ 成立。进一步有

$$
 \left\|\sum_{j=0}^K[\mathscr L,U^j]w_j\right\|
 \le \frac{C\sqrt K\log(2K)R^2}{N}
     \left(\sum_{j=0}^K\|w_j\|^2\right)^{1/2}.
 \tag{10}
$$

确实，左侧向量为

$$
 \sum_{\ell=0}^{K-1} U^\ell Z'
       \sum_{h=0}^{K-1-\ell} U^h w_{\ell+h+1}.
$$

将 $h$ 分为单点零和 $[m,2m)$ 的二进组。对每个固定 $\ell$，一个 $m\ge1$ 组的内层向量属于 $U^m$ 的像，由 (7) 其范数平方为组内 $\|w_{\ell+h+1}\|^2$ 之和。用 (8)，再对 $\ell$ 用 Cauchy–Schwarz，至多损失 $\sqrt K$，而每个 $\|w_j\|^2$ 重复至多 $m$ 次，开方后由 (8) 的分母抵消。零组直接用 $h=0$ 的 (8)。对所有组求和即得 (10)。

## 适用于整段阶数的检验

令 $L,A,C_R$ 为 (L.25) 中的截断算符。刚才证得的增长阶版 (L.18) 给出 (L.25)–(L.28) 所需的交换子和权重界，但初始向量也要允许其阶数增长。取固定 $\delta/\rho<\theta<1$，规定 $R^{-\theta}\le\varepsilon\le1$。令

$$
 G_\varepsilon=(L-\omega I-\mathrm i\varepsilon C_R)^{-1},
 \qquad \omega\in\mathbb R .
$$

在 $\mathcal K_R$ 内，用 $\mathcal I_s$ 记到 $[s,2s)$ 内各阶直和的正交投影，这里 $s=2,4,8,\ldots$，只取不超过 $R$ 的阶。

### 两个阶数区间之间的解算符

我们证明下列两个常数界，均不依赖于 $\omega,s,t$，

$$
 \begin{aligned}
 &\|\mathcal I_t G_\varepsilon\mathcal I_s\|\le C,\\
 &\varepsilon\!\sum_{l\le R} l\,e^{2c\varepsilon l}
       \|(G_\varepsilon f)_l\|^2\le C
   \quad\text{若 } f=\mathcal I_s f,\ \|f\|=1,\ \varepsilon\le1/s.
 \end{aligned}
 \tag{11}
$$

第二式对伴随也成立。设 $g=G_\varepsilon f,\ h=G_\varepsilon^\ast f,\ F=\langle f,G_\varepsilon f\rangle$。当 $\varepsilon\le1/s$ 时令 $W=\exp(c\varepsilon\mathcal N)$，$c>0$ 为足够小的绝对常数。按 (L.27) 的证明，由 $\|D_0|_{\mathcal P_l}\|\le C l$ 和 $C_R\succeq c_1\mathcal N$，有

$$
 \begin{aligned}
 \varepsilon\|\mathcal N^{1/2}Wg\|^2
 &\le C|\langle Wg,Wf\rangle|\\
 &\le C|F|+C\varepsilon\sqrt s\,\|\mathcal N^{1/2}Wg\|.
 \end{aligned}
$$

最后一步用 $\|(W^2-I)f\|\le C\varepsilon s$，且 $f$ 支撑在 $\mathcal N\ge s$。吸收第二项并同样处理 $h$，得到

$$
 \varepsilon(\|\mathcal N^{1/2}Wg\|^2+\|\mathcal N^{1/2}Wh\|^2)
   \le C(1+|F|).
 \tag{12}
$$

当 $1/s\ge R^{-\theta}$ 时，在起点 $\varepsilon=1/s$，$\|C_R^{1/2}G_\varepsilon C_R^{1/2}\|\le1/\varepsilon$，因为将 $C_R^{-1/2}(L-\omega I)C_R^{-1/2}$ 对角化即可。故 $|F(1/s)|\le C$。由 (L.28) 和 $\|\mathcal N^{-1/2}Af\|\le C\sqrt s$，

$$
 |F'|\le C\sqrt{s/\varepsilon}\,\sqrt{1+|F|}
       +C(1+|F|)\left(1+\frac R\varepsilon e^{-2c\varepsilon R}\right).
 \tag{13}
$$

这里端点项的因子由 $\|(G_\varepsilon f)_R\|$ 和相应伴随界经 (12) 给出。因 $\varepsilon R\ge R^{1-\theta}$，括号一致有界，且 $\int_0^{1/s}\sqrt{s/\varepsilon}\,d\varepsilon=2$。由 Grönwall 不等式 $|F|\le C$，代回 (12) 得 (11) 第二式。

现在取 $f=\mathcal I_s f$ 和 $v=\mathcal I_t v$ 均为单位向量，先设 $t\ge s$。在 $\varepsilon\ge1/s$ 区间，用上述 $C_R^{1/2}G_\varepsilon C_R^{1/2}$ 的范数界，得 $|\langle v,G_\varepsilon f\rangle|\le C/(\varepsilon\sqrt{st})\le C$。当 $1/t\le\varepsilon\le1/s$ 时，(11) 第二式给出 $C/\sqrt{\varepsilon t}\le C$。最后若 $R^{-\theta}\le\varepsilon\le1/t$，则 $f$ 和 $v$ 均可使用 (11) 第二式，分别用于 $G_\varepsilon f$ 和 $G_\varepsilon^\ast v$。对 $\langle v,G_\varepsilon f\rangle$ 用 (L.28)，其导数绝对值至多为 $C\sqrt{t/\varepsilon}+C(1+(R/\varepsilon)e^{-2c\varepsilon R})$。从 $1/t$ 向下积分即得常数界。$s>t$ 时互换两个输入并取伴随。这样证明 (11)。特别地

$$
 \|G_\varepsilon\mathcal I_s\|\le C\sqrt{\log R}
 \tag{14}
$$

因为输出仅有 $O(\log R)$ 个正交的二进阶数区间。这里避免了小 $\varepsilon$ 时直接使用 (12) 所损失的 $\varepsilon^{-1/2}$。

### 从解算符到传递估计

给定 (1) 中的 $x$，令 $z_j$ 是 $x$ 在 $U^j\mathcal K_R$ 上正交投影后用 $U^j$ 拉回的向量。若在正宇称块中工作，将所用低阶先作等距嵌入。$2R+4<N/2$ 时，在这些低阶上的 $\mathscr L$ 与全空间的相同。测试方程只用低阶及其一次升降，故可直接使用同一组测试向量，归一化不损失常数。

由 (7) 有 $\sum_{j=0}^K\|z_j\|^2\le1$。与 (L.31) 相同地分解

$$
 (L-\omega I)z_j=e_j^{\rm err}+e_j^{\rm top},
 \qquad e_j^{\rm top}\in\mathcal P_R .
$$

这些向量可取为满足

$$
 \sum_j\|e_j^{\rm err}\|^2\le C\left(\eta^2+
       \frac{K\log^2(2K)R^4}{N^2}\right),\qquad
 \sum_j\|e_j^{\rm top}\|^2\le C R^2 .
 \tag{15}
$$

事实上将 $(\mathscr L-\omega I)x$ 与 $\sum_j U^j w_j$ 配对，$\sum_j\|w_j\|^2=1$。交换误差由 (10) 控制。余下 $\mathscr L w_j=Lw_j+Vw_j+D_0 P_R w_j$，其中 $P_R$ 为单个 $\mathcal P_R$ 上的投影。由 (6)，$\sum_j U^j V w_j$ 的范数至多为 $C\sqrt{K+1}R^2/N$。端点向量 $U^j D_0 P_R w_j$ 属于互相正交的 $U^j\mathcal P_{R+2}$，其和的范数至多为 $C R(\sum_j\|P_R w_j\|^2)^{1/2}$。分别对误差和端点项使用 Hilbert 空间对偶，即得 (15)。

固定 $s\le 4K$ 的二进阶数区间。令 $\mathcal T_s$ 为所有介于 $R^{-\theta}$ 和 $1/s$ 间的 $2^{-n}$，则 $|\mathcal T_s|\ge c_\delta\log N$，其中已将 $\rho,\theta$ 固定为只依赖 $\delta$ 的数。对 $f=\mathcal I_s f$ 单位，令 $y_\varepsilon=\mathrm i\varepsilon C_R G_\varepsilon f$。按 (L.30) 从 (11) 第二式导出

$$
 \sum_{\varepsilon\in\mathcal T_s}
       |\langle y_\varepsilon,z_j\rangle|^2
 \le C\sum_{l\le R}\min(1,l/s)\|(z_j)_l\|^2 .
 \tag{16}
$$

这里保留了起始尺度的权重，因为 $\sum_{\varepsilon\in\mathcal T_s}\varepsilon l e^{-2c\varepsilon l}
 \le C\min(1,l/s)$。用 $(L-\omega I)G_\varepsilon f=f+y_\varepsilon$ 测试 $z_j$ 的方程，利用 (14)、(16) 并除以尺度个数，得到

$$
 \|\mathcal I_s z_j\|^2
 \le \frac{C_\delta}{\log N}
       \sum_{l\le R}\min(1,l/s)\|(z_j)_l\|^2
     +C\log R\,\|e_j^{\rm err}\|^2
     +O_A(N^{-A})\|e_j^{\rm top}\|^2
 \tag{17}
$$

对任意固定 $A>0$ 成立。端点项用 (11) 的 $e^{-c\varepsilon R}$，并有 $\varepsilon R\ge R^{1-\theta}$。左侧来自对该区间的一切单位 $f$ 取上确界，所有常数与 $f$ 无关。

### 从单个阶到整段阶

先以 $\widehat W_l$ 表示第 $l$ 阶去掉 $U^{l/4}\mathbf1$ 后的正交补，若 $4\nmid l$ 则不去掉任何方向。若 $2\le l\le4K$，(7) 给出 $x$ 在 $\widehat W_l$ 上的质量为 $\sum_{j:\,l-4j>0}\|(z_j)_{l-4j}\|^2$。对各 $j$ 选取包含 $l-4j$ 的一个区间，分别用 (17) 再求和。因 (15) 中的 $K\log^2(2K)R^4/N^2$ 以固定负幂衰减，得到 (1) 的单阶估计。这里每个 $z_j$ 只使用一次。

对整段估计，令

$$
 m_t=\sum_{j=0}^K\|\mathcal I_{2^t}z_j\|^2,\qquad
 T_t=\sum_{i\ge t}m_i,\qquad
 B_t=\sum_{i<t}2^{i-t}m_i,\qquad
 t_*=\lfloor\log_2(4K)\rfloor .
$$

这里 $t,i$ 从 $1$ 起，$T_1\le1$，$\sum_{t\ge1}B_t\le1$。由 (15)、(17)，有固定 $\zeta>0$ 使对 $1\le t\le t_*$，

$$
 m_t\le a_N(T_t+B_t)+r_N,\qquad
 a_N=C_\delta/\log N,\qquad
 r_N=C_\delta(\log N)\eta^2+O_\delta(N^{-\zeta}).
 \tag{18}
$$

将 (18) 简单求和至 $\lfloor\log_2 M\rfloor$ 就得到 (1) 后所说的带 $\log M$ 的版本。为了保证固定正缺口，用 $(1-a_N)T_t\le T_{t+1}+a_N B_t+r_N$ 从后向前递推。因为 $(1-a_N)^{-t_*}\le C'_\delta$，所以

$$
 T_1\le C'_\delta\big(T_{t_*+1}+a_N+t_* r_N\big).
$$

从 $T_1\le1$ 推出

$$
 \sum_{t=1}^{t_*}m_t=T_1-T_{t_*+1}
 \le 1-1/C'_\delta+a_N+t_* r_N .
$$

左侧包含 $x$ 在所有 $2\le l\le4K$ 的 $\widehat W_l$ 上的质量。这个逆向递推不用假设 $C_\delta\delta$ 足够小。

### 恢复外乘幂

取 $u_j=(-U)^j\mathbf1$，$v_j=(-b^\ast)^j\mathbf1/\sqrt{j!}$。有一致估计

$$
 \|v_j-u_j\|\le C(j+1)^2/N\qquad (0\le j\le K).
 \tag{19}
$$

由 $B U=U(B+I+F)$ 得 $\|(B-j)u_j\|\le C(j+1)^2/N$。因此 $\|(S/\sqrt{j+1}-I)u_j\|\le C(j+1)/N$，可逐个特征值使用 $|\sqrt y-1|\le|y-1|$。另一方面，在第 $4j$ 阶上 $\|b^\ast/\sqrt{j+1}\|\le1+C(j+1)/N$，由 (7) 后的 $B_s$ 上界得到。比较 $v_{j+1}$ 与 $u_{j+1}$ 并迭代这两式，利用 $K^2/N=o(1)$ 即得 (19)。因此将 $\widehat W_l$ 的投影改为 $Q_l$，即使对整段取正交直和，算符范数误差也至多 $C(K+1)^2/N$。取稍小的 $b_\delta$，这就证明 (1)。

## Hermite 向量的加权 Wick 估计

为使 (L.35) 可用于增长的 $j$，下面给出直接的带阶数权估计。令 $P_l^{\mathrm{gr}}$ 是全空间第 $l$ 阶正交投影。有绝对常数 $c,C>0$ 使 $1\le j\le c\sqrt N$ 时

$$
 \mathbb E\sum_{l<4j} e^{4j-l}
     \|P_l^{\mathrm{gr}}p_j\|_2^2\le Cj^4/N^2,\qquad
 P_{4j}^{\mathrm{gr}}p_j=v_j .
 \tag{20}
$$

这里取充分大 $N$ 使 $4j<N/2$，所以左侧也可使用正宇称块。第二式由最高阶外乘直接得到。第一式使用 [window.md](window.md) 中的弦图表示，不过这里先在两组各 $j$ 个位置上作 Hermite 减项的抵消，再处理外代数阶数。

### 删留容斥

将 $\|P_l^{\mathrm{gr}}p_j\|_2^2$ 写成两个 $p_j$ 的迹配对，在两组各有 $j$ 个有序位置的圆周上作高斯配对，并除以 $j!$。把一条配对边称为弦，两端分属两组的为外弦，落在同组的为内弦。每条弦的标签为独立均匀四元组。对每个完整配对，要对内弦的任意子集作删除，每删一条乘以 $-1$。这是因为

$$
 h_j(x)=\sum_{u=0}^{\lfloor j/2\rfloor}
    \frac{j!(-1)^u}{2^u u!(j-2u)!}\,x^{j-2u}.
$$

系数绝对值正是在一组中指定 $u$ 条不共享端点的无序删除边的方式数，余下位置再作 Wick 配对。给删除边也独立配上四元组并平均，不改变数值。两组均先按原次序作乘积，因 $p_j$ 自伴且各阶投影保持自伴，可以在两个因子中使用同样的展开。

对给定的配对与标签，每组乘积的支撑都是所有外弦标签的对称差 $\Delta$，因为组内每个保留的内弦标签出现两次。故两组的等级投影只给条件 $l=|\Delta|$。把相同标记的算符移到一起消去，剩余符号为每对交错弦的 $(-1)^{|I\cap J|}$ 之积，$I,J$ 为两条弦的四元组。若某内弦与所有交错弦的标签都不交，则删除与保留这条弦的项相消。故删留和非零的必要条件是每条内弦都有另一条与之交错且标签相交的弦。

若两组各有 $u$ 条内弦，外弦数为 $r=j-2u$，总配对数除以 $j!$ 为

$$
 \frac{j!}{2^{2u}(u!)^2(j-2u)!}
 \le \frac{j^{2u}}{2^{2u}(u!)^2}.
 \tag{21}
$$

令 $X$ 是按任一顺序读入所有外弦标签时出现的重复坐标次数，每个坐标除首次外的每次出现都计一次。则

$$
 4j-|\Delta|\le 8u+2X .
$$

确实，一个出现 $h\ge1$ 次的坐标在取对称差时损失 $h-(h\bmod 2)\le 2(h-1)$。将每个均匀四元组看成四次不放回顺序抽取。在每个位置，给定过去的取值，该坐标重复的条件概率至多 $4j/(N-3)$。对指定的 $m$ 个位置逐个条件化再求和，

$$
 \Pr(X\ge m)\le\binom{4j}m\left(\frac{4j}{N-3}\right)^m
              \le\frac{(Cj^2/N)^m}{m!}.
$$

因此在所给范围内，$\mathbb E e^{2X}\le C$，且 $\mathbb E[e^{2X}\mathbf1_{X\ge2}]\le Cj^4/N^2$，对外弦数一致成立。

### 没有内弦

当 $u=0$ 且 $X=0$，等级为 $4j$，无须计入。若 $X=1$，仅有两条弦的标签共享一个坐标，且各自同其余标签都不相交。把第一组位置作为弦的编号，将这两条弦在第二组的端点互换。配对集合和权重不变，交错符号反转，故这一部分精确相消。其余贡献由 $\mathbb E[e^{2X}\mathbf1_{X\ge2}]$ 控制。

### 有内弦

给定外弦标签。在 $2u$ 条内弦中，按交错且标签相交的关系连边，取一组极大匹配，设大小为 $h$。对所有可能的匹配取并集，每次只要求这些配对确实连边且下述未匹配顶点的必要条件成立。每个未匹配顶点必须接触一个已匹配的顶点或一条外弦，否则由上面的消去条件或匹配的极大性排除。这里估计指定配对的概率时，并不将匹配的极大性作为条件。指定匹配的每对标签相交的概率至多 $C/N$，不同匹配对相互独立。先揭示匹配对的标签，再看未匹配的各内弦，它们独立，命中某个已揭示的标签的概率各至多 $Cj/N$。于是删留和非零的条件概率至多

$$
 \sum_{h=0}^u
 \frac{(2u)!}{2^h h!(2u-2h)!}
 \left(\frac C N\right)^h
 \left(\frac{Cj}{N}\right)^{2u-2h}.
 \tag{22}
$$

若 $u=1$，两条内弦各在一组，不能交错，故只需 $h=0$。删留和绝对值至多 $2^{2u}$，阶数权至多 $e^{8u+2X}$。将 (22) 与这两个因子及 (21) 相乘，使用 $\binom{2u}u\le 4^u$ 和 $\mathbb E e^{2X}\le C$，每对 $(u,h)$ 的总上界为

$$
 \frac{C}{h!(2u-2h)!}
   \left(\frac{C' j^2}{N}\right)^{2u-h}.
$$

$u\ge2$ 或 $(u,h)=(1,0)$ 都有 $2u-h\ge2$。缩小绝对常数 $c$，即可对全部 $(u,h)$ 求和得到 (20)。证明只用了内弦必须接触和单次外弦重叠的抵消，无需对迹的高次项分别取不带符号的上界。

## 全谱压缩和增长序号的慢模

记 $\mathcal M=N(I-\Phi)$。在正宇称块上它的第 $l$ 阶乘数为 $N(1-\kappa_l)$。在 $0\le l\le4K$、$0\le j\le K$ 且充分大 $N$ 时，(L.37) 前的多项式给出绝对常数 $C$ 使

$$
 |N(\kappa_l-\kappa_{4j})|\le C|4j-l|,\qquad
 \mu_j=32j+O(j^2/N),\qquad
 \mu_{j+1}-\mu_j=32+O((j+1)/N).
 \tag{23}
$$

令 $\xi_j=(E-\mu_j)p_j$，$r_j=\langle p_j,\xi_j\rangle$。因为 $p_j$ 对角，$\mathcal M v_j=\mu_j v_j$，所以

$$
 \xi_j=\mathcal D(\mathcal M-\mu_j)(p_j-v_j),\qquad
 r_j=\langle p_j-v_j,(\mathcal M-\mu_j)(p_j-v_j)\rangle .
$$

结合 (19)、(20)、(23)，得到同时控制

$$
 \mathcal E_K:=
 \sum_{j=0}^K
  \left(\|p_j-u_j\|_2^2+\|p_j-v_j\|_2^2
             +\|\xi_j\|_2^2+|r_j|\right)
 =O_{\Pr}\left(\frac{(K+1)^5}{N^2}\right).
 \tag{24}
$$

具体地，(20) 的指数权吸收 $|4j-l|$ 和 $|4j-l|^2$，所以后三项的期望之和有该阶上界。第一项另用 (19) 的共同高概率事件。$u_j$ 只需在该事件上定义。$K=N^\delta$ 取整，故 (24) 是负幂尺度。

现在证明 (2)。将 (1) 限于任意单位对角矩阵 $x$，取 $\omega=\eta=0$，得到 $\|\mathcal D\mathcal J_s|_{W_s}\|^2\le C_\delta/\log N$，这里用到了取伴随不改变范数。若 $s=4j$，则在热方向上 $(I-\mathcal D)\mathcal J_s$ 作用于单位向量的范数至多为 $\|v_j-p_j\|_2/\|v_j\|_2$。由 (19)、(24) 这对所用的全部 $j$ 同时为 $o_{\Pr}(1/\log N)$。按 (L.36) 的两块分解即得 (2)。

### 排除额外的低谱

选取 $\delta<\delta'<2/5$，$K'=\lfloor N^{\delta'}\rfloor$。在这一更高的截断上使用 (1)、(19)、(24)，在各自高概率事件的交上工作。特别地 $\mathcal E_{K'}=o_{\Pr}(1)$。设 $\mu_j$ 的邻域为 $[\mu_j-1,\mu_j+1]$，$0\le j\le K'$。它们两两不交。因为所有 $p_j$ 的范数一致趋于一且其残差 $\xi_j$ 的范数一致趋零，每个邻域内至少有一个 $E$ 的特征值。

我们证明 $[0,\mu_K+5]$ 的谱子空间维数恰为 $K+1$。为此，先对 $0\le j\le K$ 将 $e_j$ 选为该邻域内 $p_j$ 的**谱投影的单位化**。此时 $e_j$ 暂时只要求属于相应谱子空间。对 $K<j\le K'$ 也同样选取。由于 $\mu_K+5<\mu_{K+1}-1$，若该初段谱空间维数超过 $K+1$，就可取单位 $Y$ 支撑于 $[0,\mu_K+5]$ 且与全部所选 $e_j$ 正交。对每个 $p_j$ 在其相应邻域外部的投影范数至多为 $\|\xi_j\|_2$。因此

$$
 \sum_{j=0}^{K'}|\langle Y,p_j\rangle|^2\le\mathcal E_{K'},\qquad
 \sum_{j=0}^{K'}|\langle Y,u_j\rangle|^2\le4\mathcal E_{K'}.
 \tag{25}
$$

这里 $Y$ 是能量对角矩阵，故 $\mathscr L Y=0$。由 (1) 在 $K'$ 下的整段界，使用 (19) 前的 $\widehat W_l$ 版本，结合 (25)，$Y$ 在第 $4K'$ 阶及以下的总质量至多 $1-b_{\delta'}+o_{\Pr}(1)$。另一方面，(L.37) 的端点比较仍成立，因为 $K'=o(N)$，故当 $4K'<l<N/2$ 时 $N(1-\kappa_l)\ge c K'$。由

$$
 \langle Y,\mathcal M Y\rangle
    =\langle Y,EY\rangle\le \mu_K+5=O(K+1)
$$

可知高于 $4K'$ 阶的总质量为 $O((K+1)/K')=o(1)$。这与单位范数矛盾。形式上只需将事件限制为 $4\mathcal E_{K'}< b_{\delta'}/4$，再取充分大的 $N$。故前 $K+1$ 个邻域都只含单个简单特征值，没有其它特征值夹在其间。

### 误差的合并

记 $\nu_j=N(1-\lambda_{j+1})$，$P_j^E$ 为相应的单特征值投影。对 $0\le j\le K$，$e_j=P_j^E p_j/\|P_j^E p_j\|_2$ 现为单位特征向量，且

$$
 \|(I-P_j^E)p_j\|_2\le\|\xi_j\|_2,\qquad
 |\nu_j-\mu_j|\,\|P_j^E p_j\|_2^2
 \le |r_j|+\|\xi_j\|_2^2 .
$$

另有 $|\|p_j\|_2-1|\le\|p_j-u_j\|_2$。由此 $\|e_j-p_j\|_2\le 2\|\xi_j\|_2+\|p_j-u_j\|_2$。因分母一致有正下界，使用目标截断 $K$ 本身的 (24) 求和，即得 (3)。这样较高截断 $K'$ 只用于排除额外模态，没有带入最终误差。

## 与原题的距离

(1) 给出增长阶范围内的正比例逃逸，(2) 控制单个阶在对角代数中的谱权，(3) 确定多项式个转移慢模。所有这些界都以 Hilbert–Schmidt 范数衡量。它们允许某个固定子系统出现指数稀疏的非热本征态，并不直接证明或否证 [#63](../../problem.md)。证明中 $2/5$ 一方面来自全部近似特征向量的平方残差可求和，另一方面来自 (15) 的集体误差。没有断言它是角度或动力学的实际临界值。
