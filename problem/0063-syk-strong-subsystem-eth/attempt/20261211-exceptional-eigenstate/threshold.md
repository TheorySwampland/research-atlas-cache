# 接近平方根阶数的压缩与慢模

**状态。** 这是 [growing.md](growing.md) 的加强，纸面证明尚待独立复核。适用于任何固定 $0<\delta<1/2$ 的多项式截断，还可接近 $\sqrt N$ 到对数幂因子。证明使用各列误差在 Clifford 阶和能量转移谱上的衰减。对真正的最坏本征态仍缺从能量对角平均到原题上确界的步骤。

## 陈述

沿用 [ladder.md](ladder.md) 和 [growing.md](growing.md) 的设定，分别用 (L.$j$)、(G.$j$) 引用其公式。记 $L=\log N$。有绝对常数 $B,C>0$，令

$$
 K=\lfloor \sqrt N/L^B\rfloor,\qquad
 \sigma_j=(j+1)^2/N,\qquad
 S_K=\operatorname{diag}(\sigma_0,\ldots,\sigma_K).
$$

下面的界在 [#63](../../problem.md) 的独立高斯四次模型上成立。$\mathscr L=\sqrt N[H,\cdot]/4$，$Q_s$ 是到第 $s$ 阶去掉可能的四形式外乘幂方向后的正交投影，$\mathcal D$ 为正宇称块能量对角投影，$\mathcal J_s$ 为该阶到正宇称块的等距映射。以趋一概率，对所有 $2\le s\le 4K$ 的偶数 $s$ 同时有

$$
 \left\|\mathcal J_s^\ast\mathcal D\mathcal J_s-\Pi_s^{\rm th}\right\|
 \le \frac C{\log L},
 \tag{1}
$$

其中 $\Pi_s^{\rm th}$ 是该阶被去掉的方向的投影。对全矩阵空间或正宇称块中的任意单位 Hilbert–Schmidt 向量 $x$，$\omega\in\mathbb R$，$\eta=\|(\mathscr L-\omega I)x\|_2$，在同一事件上有

$$
 \begin{aligned}
 \max_{2\le s\le 4K,\ s\ {\rm even}}\|Q_s x\|_2^2
      &\le C/(\log L)+C L\eta^2,\\
 \sum_{2\le s\le4K,\ s\ {\rm even}}\|Q_s x\|_2^2
      &\le 1-L^{-C}+C L^2\eta^2 .
 \end{aligned}
 \tag{2}
$$

对任意固定 $0<\delta<1/2$，若只取 $K=\lfloor N^\delta\rfloor$，则 (1) 和 (2) 第一式的 $C/(\log L)$ 可以改为 $C_\delta/L$，第二式的 $L^{-C}$ 可以改为固定 $b_\delta>0$。

正宇称能量转移矩阵 $\mathsf T$ 如 (L.33) 前所定义。写

$$
 E=N(I-\mathsf T),\qquad
 \nu_j=N(1-\lambda_{j+1}(\mathsf T)),\qquad
 \mu_j=N(1-\kappa_{4j}),\qquad
 p_j=\frac{h_j(H)}{\sqrt{j!}},
$$

其中 $\lambda$ 按降序排列，$\kappa_s$ 为 (G.23) 中的四次乘数。前 $K+1$ 个特征值以趋一概率都是简单的。令 $e_j$ 是 $E$ 在 $\nu_j$ 处的实单位特征向量，符号与 $p_j$ 的内积取非负。列算符 $\mathbf e_K,\mathbf p_K$ 从标准 $\ell^2(\{0,\ldots,K\})$ 映到正宇称能量对角空间，列分别为 $e_j,p_j$，目标空间采用归一化迹内积。则

$$
 \boxed{\displaystyle
 \max_{0\le j\le K}\frac{|\nu_j-\mu_j|}{\sigma_j^2}
   +\|(\mathbf e_K-\mathbf p_K)S_K^{-1}\|^2
       =O_{\Pr}(1).}
 \tag{3}
$$

在简单谱事件之外可以任意补定义。特别地 $\max_{j\le K}|\lambda_{j+1}(\mathsf T)-\kappa_{4j}|=O_{\Pr}((K+1)^4/N^3)$，整个特征向量列算符的误差为 $O_{\Pr}((K+1)^2/N)$。这些概率阶允许一个随机但依概率有界的共用常数。

证明有两个主要改动。第一，把 (G.5) 的交换子界改善到 $O((s+1)^{3/2}\sqrt{\log N}/N)$，再保留 (G.17) 中各个起始尺度的实际长度。第二，对 (G.20) 的带权误差本身取矩，用跨迹配对的支撑约束控制所有增长阶。最后用等级与谱序两个方向上的衰减处理列算符。

## 改进与外乘四形式的交换子

以下的 $A>1$ 是留待选取的固定常数，令

$$
 R=2\lfloor\sqrt N/(2L^A)\rfloor,\qquad
 K_*=\lfloor R/L^3\rfloor .
$$

本节只在外代数阶数 $s\le4R$ 的输入上使用估计，允许端点多出固定个数的阶。凡作用于特定阶的算符都取 Hilbert 空间算符范数。沿用 $b^\ast=2L_T/\sqrt N$，$D=\sum_i t_i^\ast a_i$，$\mathscr L=D+D^\ast$，$T_i=a_i T$，$t_i^\ast=L_{T_i}$，$c_i,a_i$ 为单个指标的产生和湮灭算符。将 (L.8) 里的 $L_{a_kT_i}$ 写作 $F_{ik}$。要证同一高概率事件上

$$
 \|[\mathscr L,b^\ast]|_{\mathcal F_s}\|
    \le C(s+1)^{3/2}\sqrt L/N .
 \tag{4}
$$

取 $p=2\lceil 2L\rceil$，写 $\|Y\|_{(p)}=(\mathbb E\|Y\|^p)^{1/p}$。以下估计允许把 $p$ 换成任意固定倍数，常数随该倍数变化。用 (L.11) 的证明对迹偶矩取 $h=\lceil p+\log(2n)\rceil$，得到高斯矩阵列的 $L^p$ 范数上界为 $C\sqrt{p+\log(2n)}$ 乘两个方差范数的较大值的平方根，其中 $n$ 是矩阵行列数之和。对二次列用独立副本解耦，即 (L.12) 的 $L^p$ 形式。由 (L.6) 的网尾界积分及 (L.13) 的条件方差计算，

$$
 \|G-I\|_{(p)}\le C/N,\qquad
 \|\mathsf F\|_{(p)}\le C/\sqrt N,\qquad
 \|A^{(1)}-\mathbb E A^{(1)}\|_{(p)}
     +\|B^{(2)}-\mathbb E B^{(2)}\|_{(p)}
     \le C\sqrt L/N .
 \tag{5}
$$

这里的底层矩阵均如 (L.9)，$G$ 为三形式的 Gram 矩阵，$\mathsf F$ 为四形式的二对二展平。按 Markov 不等式将上界乘足够大的固定数，可使失败概率至多 $N^{-5}$。因此 (G.4) 及 (G.6) 后对 $E'$ 一次导数的证明均可使用，取其中的 $\epsilon_N=C\sqrt L/N$，因为 $R^2\sqrt L/N=o(1)$。由 (L.14) 的恒等式和同样的矩界，还得到

$$
 \left\|\big(\{a_k,t_i^\ast\}\big)_{ki}
          \big|_{\mathbb C^N\otimes\mathcal F_s}\right\|_{(2p)}
 \le C .
 \tag{6}
$$

### 一重收缩的列范数

由 (L.15) 的证明，$[D^\ast,b^\ast]$ 的一重收缩在去掉 $2/\sqrt N$ 和总符号后为 $\sum_{i,k} c_i t_k^\ast F_{ik}^\ast$。置

$$
 B_k=\sum_i c_i F_{ik}^\ast,\qquad
 B_k:\mathcal F_s\longrightarrow\mathcal F_{s-1}.
$$

因为 $c_i$ 与 $t_k^\ast$ 反对易，这个收缩只差符号为 $\sum_k t_k^\ast B_k$。有

$$
 \left\|\sum_k B_k B_k^\ast\right\|_{(p)}\le C(s+1),\qquad
 \left\|\sum_k B_k^\ast B_k\right\|_{(p)}\le C(s+1)^2 L/N .
 \tag{7}
$$

第一式来自 $B_k^\ast=\sum_i F_{ik}a_i$。把这些伴随叠成列，即 (6) 的块算符乘以湮灭列，后者范数至多 $\sqrt{s+1}$。

为证第二式，只需 $s\ge2$。令 $X_s=\|\sum B_k^\ast B_k\|_{(p)}$，把 $T$ 的独立副本记为 $T'$。在 $\sum B_k(T)^\ast B_k(T')$ 中固定 $T$。其高斯系数矩阵为 $B_k^\ast c_i a_b a_a$ 乘变量 $T'_{ikab}$，$a<b$。每个独立高斯量只重复至多 $24$ 次，故两边方差可像 (L.13) 一样先分开估计，损失绝对常数。令 $v=\binom{N-1}3^{-1}$。两个方差的上界是

$$
 \begin{aligned}
 C v\left\|\sum_{k,i,a<b}
    B_k^\ast c_i a_b a_a c_a c_b a_i B_k\right\|
   &\le\frac{C s}N\left\|\sum_k B_k^\ast B_k\right\|,\\
 C v\left\|\sum_{k,i,a<b}
    c_a c_b a_i B_k B_k^\ast c_i a_b a_a\right\|
   &\le\frac{C s^2}{N^2}\left\|\sum_k B_k B_k^\ast\right\|.
 \end{aligned}
 \tag{8}
$$

这里在正矩阵和中放宽了禁止重复指标的条件。第一式先用 $\sum_{a<b}a_b a_a c_a c_b\preceq N^2 I$，再用 $\sum_i c_i a_i=\mathcal N$。第二式先对 $k$ 求和，再用 $\sum_i a_i c_i\preceq N I$ 和 $\sum_{a<b}c_a c_b a_b a_a=\binom{\mathcal N}2$。同样对 $B_k$ 的展开直接按系数求二次矩，$\|\mathbb E\sum B_k^\ast B_k\|\le C s^2/N$，因为第二式中将中间矩阵换为单位阵并多求和 $N$ 次即可。

条件高斯列使用的矩阵维数对数至多 $C s L$。因此解耦、(8) 和 (7) 第一式给出

$$
 X_s\le C s^2/N+C\sqrt{s L}\sqrt{(s/N)X_s+s^3/N^2}.
$$

吸收含 $\sqrt{X_s}$ 的项就得到 (7) 第二式。于是以高概率，$\sum_k t_k^\ast B_k$ 在第 $s$ 阶的范数至多为 $C(s+1)^{3/2}\sqrt{L/N}$，这里对 $(t_k^\ast)_k$ 的行使用 (G.4)。

### 二重收缩

同样去掉 $2/\sqrt N$ 和总符号，二重收缩为 $\sum_{i,j} c_i Y_{ij} a_j$，其中

$$
 Y_{ij}=\sum_{k<l}T_{iklj}F_{kl}.
$$

实反对称坐标的高斯协方差给出 $\mathbb E Y_{ij}=\binom{N-2}2 v c_i c_j$，所以均值在左乘 $c_i$ 后消失。取 $s\ge1$，估计 $(Y_{ij}-\mathbb E Y_{ij})_{ij}$ 在辅助指标与阶 $s-1$ 上的块范数。解耦后固定 $F_{kl}$，对 $T'_{iklj}$ 求条件方差。与 (8) 相同的重复系数估计表明，方差范数至多为

$$
 C v N \max\left\{
     \left\|\sum_{k<l}F_{kl}^\ast F_{kl}\right\|,
     \left\|\sum_{k<l}F_{kl}F_{kl}^\ast\right\|
      \right\}
 \le C v N^3\|\mathsf F\|^2 .
$$

最后一步在两个方向上都可把 $(F_{kl})_{k<l}$ 或其逐项伴随的列分解成标准二次产生或湮灭列再作用 $\mathsf F$，标准列的范数至多为 $N$。由 (5) 和条件高斯矩阵估计，中心块的 $L^p$ 范数至多 $C\sqrt{(s+1)L/N}$。两侧的单粒子行、列各至多损失 $C\sqrt{s+1}$。故二重收缩也满足所需界。所有阶同时成立可用上述 $p$ 和 Markov 不等式后作有限并集。三重收缩为零，且 $[D,b^\ast]=0$。乘回 $2/\sqrt N$ 后即得 (4)。

## 接近平方根时的阶数传递

现在取 $K_*$ 为前述较高截断，目标 $K$ 将取比它更小的对数幂倍数。沿用 (G.7) 的极分解 $U$，记 $u_j=(-U)^j\mathbf1$，$v_j=(-b^\ast)^j\mathbf1/\sqrt{j!}$，$0\le j\le K_*$。在 (G.7) 及其后两式中 $\|[b,b^\ast]-I\|\le C(s+1)/N$ 仍然成立。因此 $U$ 在所用各阶间等距，且有 (G.19)，

$$
 \|v_j-u_j\|\le C(j+1)^2/N .
 \tag{9}
$$

在 (G.8) 及 (G.10) 的证明中，将 $R^2/N$ 代换为 $R^{3/2}\sqrt L/N$，其余步骤不变。确实，(G.9) 两个式子的右侧只用到了 $[\mathscr L,b^\ast]$ 的共同范数界。式 (4) 给出新的上界。极分解中高次幂输入给出的 $1/\sqrt{1+h}$ 因子仍成立，因为 $R/N\le C/\sqrt{1+h}$ 对 $h\le K_*$ 一致。$\ker b$ 的泄漏也可将 (G.6) 中 $(s+1)^2/N$ 换成 $C(s+1)^{3/2}\sqrt L/N$，这里用 $[b,D]=[b,\mathscr L]$ 和 (4) 的伴随。故在 (G.15) 的未截断方程误差中，

$$
 \sum_{j=0}^{K_*}\|e_j^{\rm err}\|^2
 \le C\left(\eta^2+\frac{K_* R^3 L^3}{N^2}\right)
 \le C(\eta^2+L^{-4A}),\qquad
 \sum_{j=0}^{K_*}\|e_j^{\rm top}\|^2\le C R^2 .
 \tag{10}
$$

在 (G.11)–(G.17) 中令耗散参数下限为 $\varepsilon_{\min}=C_0 L/R$，$C_0$ 为足够大的绝对常数。这里的 $L$ 是 $\log N$，不表示那里的截断算符。这次 (G.13) 的端点因子 $(R/\varepsilon)e^{-2c\varepsilon R}$ 仍然一致有界，且在 (G.17) 的端点误差系数至多 $N^{-5}$，因为只需把 $C_0$ 取成足够大的常数。对 $s=2^t\le4K_*$，取 $\varepsilon_{\min}$ 到 $1/s$ 之间的二进尺度，数目至少为 $c\log(R/(s L))$。这是因为 $R/(s L)\ge L^2/4$。因此 (G.17) 改为

$$
 \|\mathcal I_s z_j\|^2\le
 \frac{C}{\log(R/(s L))}
      \sum_{l\le R}\min(1,l/s)\|(z_j)_l\|^2
   +C L\|e_j^{\rm err}\|^2+N^{-5}\|e_j^{\rm top}\|^2 .
 \tag{11}
$$

这里 $z_j$ 是 $x$ 在 $U^j\mathcal K_R$ 上投影后拉回的向量，正宇称块仍用低阶直接等距嵌入。$\mathcal I_s$ 投影到 $[s,2s)$ 内的截断阶。由 (G.7) 和 (10)，对每个固定的总阶 $l\le4K_*$，按 $j$ 选取包含 $l-4j>0$ 的相应区间并求和，可得 (2) 的单阶界，先用 $u_{l/4}$ 作为所去掉的方向。$4\nmid l$ 时不去掉方向。由 (9) 恢复 $v_{l/4}$ 时，所有这些阶的直和投影误差为 $O(K_*^2/N)$。

### 整段的质量

记 $m_t,T_t,B_t$ 为 (G.18) 前的量，$t_*=\lfloor\log_2(4K_*)\rfloor$。由 (10)–(11)，

$$
 \begin{aligned}
 m_t &\le a_t(T_t+B_t)+r,\qquad
 a_t=\frac{C_1}{\log(R/(2^t L))},\qquad
 r=C_1(L\eta^2+L^{1-4A}),\\
 T_{t+1}&=T_t-m_t,\qquad B_{t+1}=(B_t+m_t)/2,\qquad
 T_1\le1,\quad B_1=0 .
 \end{aligned}
 \tag{12}
$$

$C_1$ 可取为与 $A$ 无关的绝对常数，充分大 $N$ 的起点可随 $A$ 变化。在 $t\le t_*$ 范围有 $\max a_t=o(1)$。归纳可得 $B_t\le T_t+6r$。事实上若该式在第 $t$ 步成立，则 $m_t\le2a_t T_t+(1+6a_t)r$，代回两个递推式，在 $a_t\le1/6$ 下给下一步同一不等式。因此

$$
 T_{t_*+1}\ge \left(\prod_{t=1}^{t_*}(1-2a_t)\right)T_1-2t_* r .
$$

对分母为等差数列的 $a_t$ 求和，$\sum_t a_t\le C_2\log L$。故乘积至少为 $L^{-C_3}$，$C_2,C_3$ 均为绝对常数。于是

$$
 \sum_{t=1}^{t_*}m_t\le 1-L^{-C_3}+C L^2\eta^2+C L^{2-4A}.
 \tag{13}
$$

现在固定 $A>C_3+5$，$K_*^2/N=O(L^{-2A-6})$。取 $C_4=C_3+1$，从 $u_j$ 恢复 $v_j$ 后，至 $4K_*$ 的整段质量上界可取为 $1-L^{-C_4}+C L^2\eta^2$。$u_j$ 版本也有同一上界。这就证明 (2) 对 $K_*$ 的版本。对固定 $\delta<1/2$，若只需取 $K=\lfloor N^\delta\rfloor$，则 $s\le4K$ 时 (11) 的分母至少为 $c_\delta L$，对应 (12) 的 $\sum a_t$ 有界，故 (13) 中的正缺口有固定正下界。

## 跨迹配对的带权矩

以下给出不同于 (G.20) 的高次矩控制。对 $1\le j\le c\sqrt N$，令

$$
 Z_j=\sum_{l<4j} e^{4j-l}\|P_l^{\rm gr}p_j\|_2^2 .
$$

取足够小的绝对常数 $c>0$。对整数 $1\le p\le j^{2/3}$，有

$$
 \boxed{\displaystyle \mathbb E Z_j^p\le (C j^4/N^2)^p .}
 \tag{14}
$$

沿用 (G.20) 的删留容斥。现在有 $p$ 条有标号的迹，每条迹内左右各有一组 $j$ 个位置。对全部 $2pj$ 个位置 Wick 配对，并除以 $(j!)^p$。每条配对弦都带独立均匀四元组标签，标签数值允许重复。在一组内部的弦仍称为内弦，留在同一迹而连接左右两组的称为中弦，连接不同迹的称为跨迹弦。只有内弦可在 Hermite 展开中删除，每删一条乘以 $-1$。迹与迹之间不交换算符，各自在通常矩阵乘积下求迹。

### 未受影响的迹

先固定哪些迹有跨迹弦端点，称这些迹受影响，个数记为 $m$。没有端点的其余迹的完整求和恰好给 $(\mathbb E Z_j)^{p-m}$。这是因为这些迹的配对完全在各自内部，每条弦独立求和，未对它们的标签施加同其它迹的相等或不等条件。即使来自不同迹的数值偶然相同，也不影响这项因式分解。因此这些迹的单次坐标碰撞仍按 (G.20) 精确抵消，给出至多 $(Cj^4/N^2)^{p-m}$。在受影响的迹中，以下证明**不使用**这种相消。

若 $m=0$ 已经完成。其余情形令 $b$ 为跨迹弦条数。对于第 $t$ 条受影响的迹，记 $b_{t,L},b_{t,R}$ 为左右组的跨迹端点数，$h_{t,L},h_{t,R}$ 为内弦数，令

$$
 2u_t=b_{t,L}+b_{t,R},\qquad
 h_t=h_{t,L}+h_{t,R},\qquad
 r_t=j-u_t-h_t .
$$

$r_t$ 正是中弦数，因为两组各有 $r_t$ 个中弦端点。因此 $u_t$ 为正整数，$\sum_t u_t=b$，$m\le b\le pj$。

### 跨迹标签与阶数权

每个迹要有非零迹值，该迹所有跨迹端点的四元组标签必有空对称差，因为同迹弦的两个端点相互抵消。特别地，在 $b$ 个跨迹标签中每个出现的坐标都必须至少出现在两条不同的跨迹弦上。单条跨迹弦在一个给定迹只有一个端点，不能与自身抵消。因此 $4b$ 个坐标中至少有 $2b$ 次重复。依次揭示四元组的坐标，在每一位置条件重复概率至多 $4b/(N-3)$。这个必要事件的概率至多为

$$
 \binom{4b}{2b}\left(\frac{4b}{N-3}\right)^{2b}
 \le (C b/N)^{2b}.
 \tag{15}
$$

现在给定所有跨迹标签。第 $t$ 条迹的中弦标签对称差记作 $\Delta_t$，读入它们时的重复坐标次数记作 $X_t$。左组的支撑为 $\Delta_t$ 再对称差左组的跨迹标签，无论内弦如何删留都不变。若该迹贡献于等级 $l_t$，有

$$
 4j-l_t\le 4(j-r_t)+2X_t+4b_{t,L}
       \le 4h_t+12u_t+2X_t .
 \tag{16}
$$

这里允许跨迹标签恰好消去中弦中的坐标，没有把二者视作互不相交。每条迹的等级由支撑唯一确定。为取上界可放宽受影响迹的 $l_t<4j$ 条件。按 (G.20) 中同一顺序抽样界，$\mathbb E e^{2X_t}\le C$，对中弦数 $r_t\le j$ 一致成立，且中弦标签仍相互独立。

### 内弦的必要条件

给定跨迹与中弦标签，每条内弦必须在自己的两个端点之间见到某个与其标签相交的标签，否则删留将相消。对于两个端点都在当前迹的其它弦，只需计入与该内弦交错的情形，因为夹在其间的成对标签不改变符号。具体地，删去该内弦的两个算符时，把一端移动到另一端，相邻相同四次对合的乘积为单位。若其与所有交错的、或只有一端在中间的标签都不相交，则移动符号为正。等级条件由 (16) 前的支撑表示保持不变，故确实相消。即使其它迹与当前迹有共享标签，上述移动也只涉及当前迹。

在每条受影响的迹内部按内弦之间的交错且相交关系取极大匹配。若给定一个含 $h$ 条内弦的迹，指定匹配有 $q$ 对，则每对的相交概率至多 $C/N$。未匹配者都必须命中配对内弦、中弦或本迹的跨迹端点中至少一个标签。揭示匹配对标签后，其余每次命中的概率至多 $Cj/N$。这里对匹配方案先固定再作并集界，不以极大性作为条件。必要事件的条件概率至多

$$
 \sum_{q=0}^{\lfloor h/2\rfloor}
   \frac{h!}{2^q q!(h-2q)!}\left(\frac C N\right)^q
                       \left(\frac{Cj}N\right)^{h-2q}.
 \tag{17}
$$

这允许在受影响的迹上单独使用绝对值估计，每条迹的删留和绝对值至多 $2^h$。

### 标号计数

给定各组的端点数和内弦数，选择端点位置、配对内弦及中弦，并计入每条迹的 $1/j!$ 后，该迹的因子为

$$
 \frac{j!}{r_t!\,2^{h_t} h_{t,L}!h_{t,R}!\, b_{t,L}!b_{t,R}!}
 \le
 \frac{j^{u_t+h_t}}
 {2^{h_t}h_{t,L}!h_{t,R}!\, b_{t,L}!b_{t,R}!}.
 \tag{18}
$$

这是先在每组分出跨迹端点、内弦配对和中弦端点，再用 $r_t!$ 种方式配对左右中弦端点的结果。

先从 (18) 提取 $j^{u_t}/(b_{t,L}!b_{t,R}!)$。其余因子乘 (17)、$2^{h_t}$ 和 (16) 的指数权，平均中弦后，对 $h=h_t$ 和其两个分量求和至多为

$$
 C e^{12u_t}
 \sum_{h\ge0}\sum_{q\le h/2}
    \frac{(C' j^2/N)^{h-q}}{q!(h-2q)!}
 \le C''e^{12u_t}.
$$

这里先固定跨迹端点数，放宽关于 $h_{t,L},h_{t,R}$ 的相容性条件，使用 $\sum_{h_L+h_R=h}(h_L!h_R!)^{-1}=2^h/h!$。因以上界对已给定的跨迹标签一致，各迹可依次使用，再计入 (15)。

对全部 $2b$ 个跨迹端点，配对数不超过 $(2b-1)!!$。对 $2m$ 个端点数的分配求和，连同提取出的分母，得到

$$
 (2b-1)!!\sum_{\sum b_{t,\cdot}=2b}
       \frac1{\prod_t b_{t,L}!b_{t,R}!}
 =\frac{(2m)^{2b}}{2^b b!}.
$$

此处只是放宽计数，(15) 仅用于真正的跨迹配对，未将同迹边当作跨迹边处理。由 $\prod_t j^{u_t}=j^b$，给定 $m$ 个受影响的迹与 $b$ 条跨迹弦时，其贡献绝对值在这些迹上至多

$$
 \frac{(C p^2 j)^b}{b!}(C b/N)^{2b}
 \le (C' p^2 j b/N^2)^b
 \le (C'' j^4/N^2)^b .
$$

最后用 $b\le pj$ 和 $p^3\le j^2$。缩小 $c$ 使 $C''j^4/N^2\le1/2$，从 $b=m$ 起求和得到至多 $2(C''j^4/N^2)^m$。结合未受影响的迹，并按 $\binom p m$ 种选择求和，即证 (14)。

取 $p=\lfloor j^{2/3}\rfloor$，则对 $t>C$ 有

$$
 \Pr\left(\max_{1\le j\le K_*} Z_j/\sigma_j^2>t\right)
 \le \sum_{j\ge1}(C/t)^{\lfloor j^{2/3}\rfloor}.
$$

右端随 $t\to\infty$ 趋零。因此 $\max_{j\le K_*}Z_j/\sigma_j^2=O_{\Pr}(1)$，约定 $Z_0=0$。

## 列算符与低谱

按 (G.23)–(G.24)，记 $\xi_j=(E-\mu_j)p_j$，$r_j=\langle p_j,\xi_j\rangle$。由 (9)、(14) 后的共用概率界以及 $|N(\kappa_l-\kappa_{4j})|\le C|l-4j|$，有

$$
 \max_{0\le j\le K_*}
 \frac{\|\xi_j\|_2^2+|r_j|+\|p_j-u_j\|_2^2}{\sigma_j^2}
 =O_{\Pr}(1).
 \tag{19}
$$

这里用的是精确公式 $\xi_j=\mathcal D(\mathcal M-\mu_j)(p_j-v_j)$、 $r_j=\langle p_j-v_j,(\mathcal M-\mu_j)(p_j-v_j)\rangle$，其中 $\mathcal M=N(I-\Phi)$，而 $\mathcal M v_j=\mu_j v_j$。$j=0$ 的三项都为零。由 (9)、$\|p_j-v_j\|^2\le Z_j$ 和 $\mathcal D p_j=p_j$，所有热方向上的单位向量在投到对角的过程中损失的向量范数至多为 $O_{\Pr}((K_*+1)^2/N)$，远小于 $1/L$。因此由 (2) 和 (G.2) 的两块证明得到 (1)，也包括固定小幂时的改进。

### 去掉对列数的损失

令 $\mathbf u_{K_*}$ 以 $u_j$ 为列，目标取正宇称全部矩阵的 Hilbert–Schmidt 空间，将对角矩阵也视为其中的元素。由带权估计，

$$
 \|(\mathbf p_{K_*}-\mathbf u_{K_*})S_{K_*}^{-1}\|=O_{\Pr}(1).
 \tag{20}
$$

事实上，第 $j$ 个加权误差列在 $l$ 阶的分量于 $l>4j$ 时为零，在 $l\le4j$ 时至多为 $M_N e^{-(4j-l)/2}$，某个 $M_N=O_{\Pr}(1)$ 对全部 $j$ 适用。$l=4j$ 用 (9)，较低阶用 $Z_j$ 的定义。非负数阵 $\mathbf1_{l\le4j} e^{-(4j-l)/2}$ 的行和、列和都有常数上界，由 Cauchy–Schwarz 或 Schur 估计即证 (20)。

令 $P_j^E=\mathbf1_{[\mu_j-1,\mu_j+1]}(E)$，并置 $h_j^{\rm out}=(I-P_j^E)p_j$，表示 $p_j$ 在相应谱区间外的分量。相应列算符记为 $\mathbf h^{\rm out}_{K_*}$。还有

$$
 \|\mathbf h^{\rm out}_{K_*} S_{K_*}^{-1}\|=O_{\Pr}(1).
 \tag{21}
$$

确实，$h_j^{\rm out}=f_j(E)\xi_j$，其中 $f_j(x)=\mathbf1_{|x-\mu_j|>1}/(x-\mu_j)$，在被排除的区间内定义为零。因 $\mu_{j+1}-\mu_j=32+O((j+1)/N)$，有 $\sup_x\sum_{j\le K_*}|f_j(x)|^2\le C$。对任意单位对角矩阵 $Y$ 取内积，

$$
 \sum_{j\le K_*}\frac{|\langle Y,h_j^{\rm out}\rangle|^2}{\sigma_j^2}
 \le \max_{j\le K_*}\frac{\|\xi_j\|_2^2}{\sigma_j^2}
       \sum_{j\le K_*}\|f_j(E)Y\|_2^2
 \le C\max_{j\le K_*}\frac{\|\xi_j\|_2^2}{\sigma_j^2}.
$$

这证明 (21)。这里在取单个误差列的最大值后仍能控制列算符，靠的是各列相应的能量乘数围绕不同的中心。

### 排除额外慢模

取 $B>A+C_4+10$，$K=\lfloor\sqrt N/L^B\rfloor$，其中 $C_4$ 是 (13) 后的固定指数。$K/K_*=o(L^{-C_4})$。由 (19) 和 $\|u_j\|_2=1$，所有 $P_j^E p_j$，$j\le K_*$，同时非零的概率趋一。若 $[0,\mu_K+5]$ 的谱子空间维数大于 $K+1$，可在其中选单位 $Y$ 正交于全部 $P_j^E p_j$。这是因为各区间不交，且 $j>K$ 的区间已在该初段之外。由 (20)–(21)，

$$
 \sum_{j\le K_*}|\langle u_j,Y\rangle|^2
 \le 2\big(\|\mathbf u_{K_*}-\mathbf p_{K_*}\|^2+
           \|\mathbf h^{\rm out}_{K_*}\|^2\big)
 =O_{\Pr}\big((K_*+1)^4/N^2\big)=o_{\Pr}(L^{-C_4}).
$$

这里的上界对所有可能的 $Y$ 一致。因 $Y$ 对角，$\mathscr L Y=0$。由 (13) 后的 $u_j$ 版本，$Y$ 的第 $4K_*$ 阶及以下总质量最多为 $1-L^{-C_4}+o_{\Pr}(L^{-C_4})$。另一方面，$\langle Y,\mathcal M Y\rangle=\langle Y,EY\rangle\le\mu_K+5$，而 (L.37) 的凸函数端点比较在 $4K_*<l<N/2$ 给出 $N(1-\kappa_l)\ge c K_*$。故该范围内的总质量至多 $C(K+1)/K_*=o(L^{-C_4})$。这与 $Y$ 为单位向量矛盾。于是以趋一概率 $[0,\mu_K+5]$ 的谱子空间维数恰为 $K+1$，各个相应区间只含一个简单特征值。

对 $j\le K$，令 $e_j=P_j^E p_j/\|P_j^E p_j\|_2$。由 (19) 及

$$
 |\nu_j-\mu_j|\,\|P_j^E p_j\|_2^2
 \le |r_j|+\|\xi_j\|_2^2
$$

得 (3) 的特征值结论。又因为 $e_j$ 组成标准正交族，$e_j-P_j^E p_j$ 的列乘以 $\sigma_j^{-1}$ 后，列算符范数等于 $\max_{j\le K}|1-\|P_j^E p_j\|_2|/\sigma_j$，由 (19) 及 $\|h_j^{\rm out}\|_2\le\|\xi_j\|_2$ 受控为 $O_{\Pr}(1)$。再使用 (21) 就得到 (3) 其余部分。

## 适用边界

(1)–(3) 提供相同高概率事件或共用概率常数下的增长阶控制。它们没有涉及阶数为固定正比例 $N$ 的对角代数，也未建立指数小尺度的 Hilbert–Schmidt 投影估计。这里的接近平方根是现有证明所达区间，未断言它是实际转移谱的转折点。
