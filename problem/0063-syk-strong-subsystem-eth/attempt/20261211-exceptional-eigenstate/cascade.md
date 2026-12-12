# 从二次均方到各阶及增长的子系统

**结论**　对 [#63](../../problem.md)，以 [macroscopic.md](macroscopic.md) 的二次均方估计为输入，可以同时压低各固定阶 Clifford 系数的总平方和，允许优化相互作用系数和态。利用多列梯度的联合网，[attenuation.md (1)](attenuation.md) 的固定子系统上界还适用于

$$
 \boxed{\quad
 m=m_N=o\big((\log\log N)^{1/24}\big),\qquad
 \Delta_{N,m}\le 1-\frac1{\sqrt2}+o_{\Pr}(1).
 \quad}
 \tag{1}
$$

这里仍是常数上界。另有先选态再均匀选取 Majorana 坐标时、允许 $O(\sqrt N)$ 根坐标的趋零结论。后者的量词不同于原题。

## 能窗内各阶的均方界

采用 [macroscopic.md](macroscopic.md) 的物理 Hamiltonian $h=\sqrt N H/4$，写 $T=c_0\log N$，$\eta=(\log(2+T))^{-1/4}$。记 $\Gamma_s(a)=\sum_{|I|=s} a_I\Gamma_I$，其中 $\Gamma_I=\mathrm i^{s(s-1)/2}\gamma_I$，$\gamma_I$ 为递增无相位乘积，$a$ 为实系数，$|a|$ 为系数欧氏范数。对 $h$ 的半宽至多 $1/T$ 的任意谱窗投影 $P$，设

$$
 M_s(P)=\sup_{|a|=1}\|\Gamma_s(a)P\|^2.
$$

以至少 $1-Ce^{-cN}$ 的概率，所有这些 $P$ 和全部 $1\le p\le N^{1/3}$ 同时满足

$$
 \boxed{\quad
 M_{2p}(P)\le C\eta N^p,\qquad
 M_{2p+1}(P)\le C(p+1)\eta N^p .
 \quad}
 \tag{2}
$$

$M_0,M_1\le1$。同一估计对定宇称或两宇称的相干态均适用。若 $\omega$ 支撑在 $P$ 上，

$$
 \sum_{|I|=s}|\omega(\Gamma_I)|^2\le M_s(P)
 \tag{3}
$$

由实对偶及 Cauchy–Schwarz 即得。

### 二次起点

[macroscopic.md (1)](macroscopic.md) 直接蕴含

$$
 \|Q(B)P\|\le C\eta
 \quad\text{对全部实斜对称收缩 } B,\qquad
 Q(B)=\frac{\mathrm i}N\sum_{i<j} B_{ij}\gamma_i\gamma_j .
 \tag{4}
$$

特别要保留输出不投影。确实若窗中心为 $E$，则 $Q(B)e^{-\mathrm i t(h-E)}P$ 作用于同一个输入向量时的时间均方受该文 (1) 控制。对 $0\le t\le T$ 平均该列，得到 $Q(B)e^{-\mathrm i T(h-E)/2}\operatorname{sinc}(T(h-E)/2)P$。在 $P$ 的像内，右侧滤波因子有一致有界的逆，故得 (4)。

任取二次单位系数，将对应斜矩阵写成标准块形，非负块参数 $b_j$ 满足 $\sum b_j^2=1$。阈值取 $u=(\eta N)^{-1/2}$。大于 $u$ 的部分按全空间算符范数估计至多 $\sum_{b_j>u}b_j\le1/u$。其余部分由 (4) 至多为 $C N\eta u$，这里原二次式未除以 $N$。这证明 $M_2(P)\le C\eta N$。

### 交替收缩

对 $s$ 形式 $a$ 和递增 $j$ 元组 $I$，记 $a_I$ 为将 $I$ 固定在前 $j$ 个位置的内乘，按有序交替系数理解。写 $Y=\Gamma_s(a)$、$Y_I=\Gamma_{s-j}(a_I)$。有 $\sum_{|I|=j}|a_I|^2=\binom sj |a|^2$。当 $s$ 为奇数时，有精确恒等式

$$
 Y^2=\sum_{j=1}^s(-1)^{j+1}\sum_{|I|=j}Y_I^2 .
 \tag{5}
$$

证明时看平方中两个单项式的对称化乘积，交叠数记为 $r$。只有 $r$ 为奇数时保留。若 $I$ 在共同支撑内，将每个单项式的 $I$ 提到最前，置换符号归入内乘。两项共同因子的平方为 $(-1)^{j(j-1)/2}$，移过第一项剩余部分再给出 $(-1)^{j(s-j)}$。这两项与两次 Hermitian 相位之比的平方
$(-1)^{s(s-1)/2-(s-j)(s-j-1)/2}$
相消。因此每次提取共同标号后得到的乘积与原乘积一致，且交叠与阶数同时减少 $j$，仍有相同的对易符号。右侧总计数为 $\sum_{j=1}^r(-1)^{j+1}\binom rj=1$，因保留项的 $r\ge1$。不保留的项在两边均消失。

在 (5) 中去掉偶数 $j$ 的减项。对偶数 $s$ 则用 $Y$ 等于 $\sum_i\gamma_iY_{\{i\}}/s$ 乘一个共同相位，按 $N$ 项作 Cauchy–Schwarz。略去 $P$，得到

$$
 M_s\le
 \begin{cases}
 \displaystyle\sum_{j\ {\rm odd}}\binom sj M_{s-j}, & s\ {\rm odd},\\[4pt]
 (N/s)M_{s-1}, & s\ {\rm even},\ s\ge2.
 \end{cases}
 \tag{6}
$$

令 $a_p^\circ=M_{2p}/N^p$。对 $p\ge2$，

$$
 a_p^\circ\le
 \sum_{q=0}^{p-1}\frac{\binom{2p-1}{2q+1}}{2p\,N^q}
          a_{p-q-1}^\circ .
$$

首系数至多为一，其后每个系数至多 $(4p^2/N)^q/(2q+1)!$。把含 $a_0^\circ$ 的末项单列，记 $u_p=\max_{1\le j\le p}a_j^\circ$，则对 $p\le N^{1/3}$，

$$
 u_p\le (1+C p^2/N)u_{p-1}+\frac{1}{2pN^{p-1}}.
$$

因 $\sum_{p\le N^{1/3}}p^2/N=O(1)$，从二次起点得 $u_p\le C\eta$。将此界代入 (6) 的奇数行，除末项 $M_0$ 外，归一化后各系数之和至多
$(2p+1)\sum_{q\ge0}((2p+1)^2/N)^q/(2q+1)!\le C(p+1)$，
即得 (2)。

## 均匀抽取坐标

给定任意定宇称窗内态及任意实正交基，在该基中均匀选取 $d=2m=O(\sqrt N)$ 个不同的 Majorana 坐标，按固定顺序配为局部模式。记相应态为 $\rho_U$。则在 (2) 的事件上，

$$
 \sup_{\omega,\,{\rm basis}}
 \mathbb E_U\!\left[2^m\operatorname{Tr}\rho_U^2-1\right]=o(1).
 \tag{7}
$$

这里每个 $\omega$ 支撑在某一允许的窗口中。因 $s$ 元组被选中的概率至多 $(d/N)^s$，奇次系数为零，对任意固定 $p\ge1$，(2)–(3) 使 $s=2p$ 的贡献至多 $C\eta(d^2/N)^p$。用 [purity.md (23)](purity.md) 的权枚举界，所有 $s\ge s_0$ 的尾项之和至多

$$
 2^{-s_0}\big(1+(2d/N)^2\big)^{N/2}\le 2^{-s_0}e^{2d^2/N}.
$$

先固定 $s_0$，再令其增长，即得 (7)。同一结论也适用于独立 Haar 标架，因可先选 Haar 基再抽取坐标。由局部 Clifford 展开，迹距离的平方不超过 (7) 中的纯度缺陷。这一结论允许先看样本再选态和基，仍须在抽取坐标之前选定它们。

## 一次打包整个局部代数

下面证明 (1)。令 $d=2m$，假设 $d^6\eta=o(1)$，固定任意小的常数 $\delta>0$。给定满足 (2) 的窗口中一个确定的定宇称态 $\omega$，以下误差和基数界对它一致。

### 实收缩的外幂作用

局部 Majorana 记为 $\beta_1,\ldots,\beta_d$。对任一实矩阵 $V:\mathbb R^d\to\mathbb R^N$，记 $\widehat V$ 为按阶采用外幂 $\Lambda^j V$ 的线性映射，即把无相位单项式的各输入作 $V$ 变换，再进行全反对称化。若 $V$ 是收缩，则 $\widehat V$ 保单位、完全正，因而也是算符范数收缩。事实上，将 $V$ 补成等距嵌入 $v\mapsto (Vv,\sqrt{I-V^\mathsf T V}\,v)$，它诱导到更大 Clifford 代数的保单位星同态。对所有新增坐标独立随机变号后取均值，恰好只留下不含新坐标的分量，给出 $\widehat V$。

记 $\rho_V$ 为 $\omega\circ\widehat V$ 在局部矩阵代数上的态。对任意局部偶 Hermitian 收缩 $A$，设

$$
 f_A(V)=\omega(\widehat V A),\qquad
 G_A(V)=\nabla_V f_A(V)\in\mathbb R^{N\times d}.
$$

在全体实矩阵上，$f_A$ 是关于各列分别仿射的实多项式，即使加噪后不再是收缩，也能继续按此多项式计算。记 $\partial_i$ 为按 $\beta_i$ 内乘的 Clifford 导数，$L_v$ 为按 $\gamma(v)$ 左外乘。对齐次宇称为 $e\in\{0,1\}$ 的算符 $D$，

$$
 \partial_i D=\tfrac12(\beta_i D-(-1)^e D\beta_i),\qquad
 L_v D=\tfrac12(\gamma(v)D+(-1)^eD\gamma(v)).
$$

前式在局部空间，后式在大空间。因此 $\|\partial_i D\|\le\|D\|$、$\|L_vD\|\le |v|\|D\|$。在第 $i$ 列沿 $v$ 求导，得到

$$
 \langle G_A(V)_{\cdot i},v\rangle
       =\omega(L_v\widehat V(\partial_i A)).
 \tag{8}
$$

这可在每个单项式上把被替换的列提到最前直接验证。故对 $\|V\|\le1$ 有 $\|G_A(V)\|_{\rm F}\le\sqrt d\,\|A\|$。再对其他互异列求导，每次只额外加一个外乘和一个内乘，顺序相应反向，可能有共同符号。

### 噪声误差

取独立的高斯列 $Z_i\sim\mathcal N(0,r^2 I_N/N)$，组成 $Z$。固定 $\|V\|,\|A\|\le1$。展开 $G_A(V+Z)$ 时，各噪声列子集之间在平方均值中正交。对第 $i$ 列梯度中用了 $j$ 个噪声列的项，令 $k=j+1$。由 (8) 的反复求导，除协方差因子 $(r^2/N)^j$ 外，需估计

$$
 W_k(D)=\sum_{a_1,\ldots,a_k}
     \left|\omega(L_{e_{a_1}}\cdots L_{e_{a_k}}D)\right|^2 ,
$$

其中 $D$ 是 $\widehat V$ 作用在 $A$ 的 $k$ 重内乘上的结果，$\|D\|\le1$，支撑在维数至多 $d$ 的 $\operatorname{ran} V$ 上。右边与正交坐标基无关。取前若干根张成该像空间，余下为正交补。外乘使重复标号全为零，每个无序集按 $k!$ 计。固定落在像空间内的 $l$ 根，将它们先外乘到 $D$ 上，所得 $D'$ 仍在像内且范数至多一。外侧标号的外乘就等于普通 Clifford 左乘。对这些外侧 $k-l$ 元组的系数作对偶，得

$$
 W_k(D)\le 2 k! \sum_{l=0}^k\binom dl M_{k-l}.
 \tag{9}
$$

确实对任意实单位系数 $a$，$|\omega(\Gamma_{k-l}(a)D')|^2\le\omega(\Gamma_{k-l}(a)^2)\omega(D'^\ast D')\le M_{k-l}$，分开实虚部即得因子二。把 $D'$ 放在右边，使窗口估计只需施于原态。

由 (2)，$W_2\le C(\eta N+d+d^2)\le C'\eta N$。对 $3\le k\le d$，(9) 给出

$$
 W_k\le C k!(k+1)(d+1) N^{\lfloor k/2\rfloor}.
$$

这是因为 $M_s\le C(s+1)N^{\lfloor s/2\rfloor}$，而
$\sum_l\binom dl N^{\lfloor(k-l)/2\rfloor-\lfloor k/2\rfloor}\le 1+\sqrt N((1+N^{-1/2})^d-1)\le C(d+1)$。
因此

$$
 \begin{aligned}
 \mathbb E\|G_A(V+Z)-G_A(V)\|_{\rm F}^2
 &\le d\sum_{j=1}^{d-1}\binom{d-1}j (r^2/N)^j\sup_D W_{j+1}(D)\\
 &\le C d^2\eta r^2+
 C d^2\sum_{j=2}^{d-1}(j+2)^2 (d r^2)^j N^{-\lfloor j/2\rfloor}.
 \end{aligned}
 \tag{10}
$$

这里 $(j+1)!$ 中的 $j!$ 已与选噪声列的二项式系数抵消，估计中不出现统一的 $d!$ 因子。

取 $r^2=c_1\delta^2/(\eta d^3)$，$c_1>0$ 为充分小的绝对常数。此时 $x=d r^2\le C_\delta/\eta$，(10) 的第二项至多 $C d^2(x^2+x^3)/N=o(1/d)$，由分开奇偶求几何级数得到。取 $\epsilon=\delta/(8\sqrt d)$，由 (10) 和 Markov 不等式，对充分大 $N$，

$$
 \Pr\{\|G_A(V+Z)-G_A(V)\|_{\rm F}\le\epsilon/3\}\ge1/2.
 \tag{11}
$$

### 梯度网与投影

对固定 $A$，沿用 [attenuation.md](attenuation.md) 的高斯平移打包。$V+Z$ 相对 $Z$ 的密度比平方积分是 $\exp(N\|V\|_{\rm F}^2/r^2)\le\exp(dN/r^2)$。所以把 (11) 中的 $V+Z$ 换成 $Z$，相同事件的概率仍至少为 $\tfrac14\exp(-dN/r^2)$。梯度像集的极大 $\epsilon$ 分离族给出半径 $\epsilon$ 的 Frobenius 网，因其 $\epsilon/3$ 邻域互不相交，大小至多 $4\exp(dN/r^2)$。

再在偶 Hermitian 收缩的算符范数球中取半径 $\epsilon/\sqrt d$ 的网，此实空间维数至多 $2^d$。用 (8) 的 Lipschitz 界，得到覆盖所有 $A,V$ 的梯度网 $\mathcal G$，半径 $2\epsilon$，每个网点的 Frobenius 范数至多 $\sqrt d$，且

$$
 \log|\mathcal G|\le C\eta d^4 N/\delta^2+C 2^d\log(Cd/\delta).
 \tag{12}
$$

设 $U$ 为任一 $d$ 标架。从投影 $\Pi=0$ 开始。若 $\|\rho_U-\rho_{\Pi U}\|_1>\delta$，可选偶 Hermitian 收缩 $A$ 见证这个距离，因为两个态都在奇算符上为零。令 $V_t=\Pi U+t(I-\Pi)U$，$0\le t\le1$。这整条线段都是收缩，所以对某个 $t$ 有

$$
 |\langle G_A(V_t),(I-\Pi)U\rangle_{\rm F}|>\delta .
$$

因 $\|(I-\Pi)U\|_{\rm F}\le\sqrt d$，有一个 $W\in\mathcal G$ 使同一个内积的绝对值大于 $\delta/2$。将 $W$ 的全部列添入投影空间，得到 $\Pi'$。由 $(\Pi'-\Pi)U$ 与 $W$ 的内积及 $\|W\|_{\rm F}\le\sqrt d$，有

$$
 \|\Pi' U\|_{\rm F}^2-\|\Pi U\|_{\rm F}^2
   =\|(\Pi'-\Pi)U\|_{\rm F}^2\ge\delta^2/(4d).
$$

该量累计不超过 $d$，故最多 $O(d^2/\delta^2)$ 步后终止。枚举这么多个网点给出与 $U$ 无关的投影列表，每个投影秩至多 $O(d^3/\delta^2)$，列表对数大小至多

$$
 C\eta d^6 N/\delta^4 + C d^2 2^d\log(Cd/\delta)/\delta^2=o(N)
$$

（$\delta$ 固定）。对每个 $U$，列表中总有 $\Pi$ 满足 $\|\rho_U-\rho_{\Pi U}\|_1\le\delta$。

## 行列式代价与迹距离

对独立 Haar 标架 $U$ 和列表中秩为 $b$ 的任一 $\Pi$，按 [minorization.md](minorization.md) 的逐列距离分解及 [fidelity.md](fidelity.md) 的 Beta 积分，对每个固定 $0<c<1$ 有

$$
 \mathbb E\det(I-U^\mathsf T\Pi U)^{-cN/2}
 \le\exp(C_c d(b+1))=\exp(o(N)).
$$

这里 $d+b=o(N)$，故 Beta 积分中的各分母仍有统一的正线性下界，且 $d(b+1)=o(N)$。取固定 $\log 2<l<7/10$ 和充分接近一的 $c$，对各列表及全部 $2^{N/2-1}$ 个正宇称精确本征态求并，失败概率至多 $\exp(N(\log 2-cl)/2+o(N))$。只需用列表对每个确定态的概率界，再对局部态数值事件求并。

在好事件中，任取见证 $\|\rho_U-\rho_{\Pi U}\|_1\le\delta$ 的投影，令 $s_i$ 为 $U^\mathsf T\Pi U$ 的本征值，则 $\sum_i-\log(1-s_i)\le l$。正交变换局部基后，$\rho_{\Pi U}$ 的每个偶次系数为某个正交标架的原系数乘以 $\prod_{i\in S}\sqrt{s_i}$。由 [attenuation.md (10)](attenuation.md) 的维数无关不等式，所有非空系数的平方和至多 $(1-e^{-l/2})^2$。所以

$$
 \|\rho_U-2^{-m}I\|_1\le \delta+1-e^{-l/2}.
$$

使用原四次律的旋转不变性返回指定局部坐标，再令 $\delta\downarrow0$、$l\downarrow\log2$，即得 (1)。这里先在整个局部代数的迹距离中作逼近，避免逐系数误差合并时出现指数因子。空带概率及几乎必然单谱沿用 [attenuation.md](attenuation.md) 的论证。
