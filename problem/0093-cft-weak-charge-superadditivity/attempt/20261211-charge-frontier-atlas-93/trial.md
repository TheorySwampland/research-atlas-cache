# 从受保护初态变分到精确的 $F=0$ 扇区

**条件结果。** 本节给出[斜率上界](threshold.md)的一种构造。它以确知手征初态为起点，用 $n$ 次同一荷移位精确消去 $F=n$，并把第 3 轴荷的均值提高到 $(\sqrt\delta+o(1))n$。保持所有量子操作在亲本内，最后一态严格在不变子理论中。先给出独立的算子引理，再把它的输入写成手征态及破缺真空的相关函数。没有假设被构造的长态满足大荷展开。

## 移位引理

设 $K_n\ge0$，单位向量 $\Psi_n$ 满足 $K_n\Psi_n=0$，$F\Psi_n=n\Psi_n$。另有生成元 $J$ 使 $\|J\Psi_n\|=o(n)$。省略下标 $n$。设 $V$ 为收缩，$[F,V]=-V$。要求 $V,V^\dagger$ 保持相关定义域，以下交换子有有界延拓。写 $\operatorname{ad}_K V=[K,V]$。假设

1. $\|V^n\Psi\|\to1$。
2. $\|[J,V]\|=O(1)$，$\|[[J,V],V]\|=O(n^{-2})$。
3. $\|[V^\dagger,[K,V]]\|+\|[[K,V],V]\|=O(n^{-2})$，$\|[[[K,V],V],V]\|=O(n^{-4})$，$\|[(\operatorname{ad}_K V)^\dagger,\operatorname{ad}_K^2 V]\|=O(n^{-2})$。这里要求至三阶的 $K$ 域运算合法。

则 $\Xi=V^n\Psi$ 有 $F=0$，且

$$
\begin{aligned}
\frac1n\langle\Xi,J\Xi\rangle
  &=\langle\Psi,V^\dagger[J,V]\Psi\rangle+o(1),\\
\langle\Xi,K\Xi\rangle
  &=\frac{n^2}2\langle\Psi,(V^2)^\dagger[[K,V],V]\Psi\rangle+o(1).
\end{aligned}
\tag{1}
$$

证明如下。任一合适的 $A$ 有

$$
\langle[A^\dagger,[K,A]]\rangle_\Psi
=\|K^{1/2}A\Psi\|^2+\|K^{1/2}A^\dagger\Psi\|^2 .
$$

分别取 $A=V,[K,V]$，得到 $\langle V^\dagger K V\rangle_\Psi=O(n^{-2})$ 和 $\|K^{3/2}V\Psi\|^2=O(n^{-2})$。用 $\lambda^2\le\lambda+\lambda^3$ 得 $n\|[K,V]\Psi\|=O(1)$。这一步同时控制了少量高能分量。

将交换子向右移，

$$
[K,V^n]=n V^{n-1}[K,V]
+\binom n2 V^{n-2}[[K,V],V]+O(n^{-1})
$$

为算符范数余项，因为三重余项至多有 $\binom n3$ 个，左右的 $V$ 幂均为收缩。对 $J$ 只保留第一项，余项为 $O(1)$。对 $j=1,2$，

$$
\|(V^{n-j})^\dagger V^n\Psi - V^j\Psi\|^2
\le \|V^j\Psi\|^2-\|V^n\Psi\|^2=o(1),
$$

这是对正收缩 $P=(V^{n-j})^\dagger V^{n-j}$ 使用 $(1-P)^2\le1-P$。故可在矩阵元中取掉长串乘积。$K$ 的一次项 $n\langle V^\dagger K V\rangle_\Psi$ 趋零，$J$ 作用到 $\Psi$ 的项除以 $n$ 后也趋零。得到 (1)。

### 极分解与成功率

设有一致有界的 $A_n$，$[F,A_n]=-A_n$，$T=A^\dagger A$，

$$
\|[A,A^\dagger]\|=O(n^{-2}),\qquad
\|(T-1)\Psi\|\longrightarrow0 .
$$

取非负光滑紧支撑 $h$，在一的邻域 $I$ 内 $h(s)=s^{-1/2}$，在 $s\ge0$ 上 $s h(s)^2\le1$，令

$$
V=A h(T).
$$

则 $V$ 是荷 $-1$ 的收缩。取光滑 $\chi$ 支撑于 $I$ 且在一附近等于一。$[\chi(T),V]=O(n^{-2})$，可由 Fourier 表示及 Duhamel 公式得到。令 $B=(1-V^\dagger V)^{1/2}$。因 $B\chi(T)=0$，

$$
\|BV^j\chi(T)\Psi\|\le Cj/n^2 .
$$

平方并对 $0\le j<n$ 求和，$\chi(T)\Psi$ 的平方范数损失为 $O(1/n)$。又 $\|(1-\chi(T))\Psi\|=o(1)$，收缩性证明条件 1。无需让初态的一次模长误差达到 $o(1/n)$。

## 应用于候选

球面物理半径取 $n$，令 $H_n=D/n$，$K_n=(D-R_{\rm sc})/n$，$J=Q$。$K_n\ge0$ 来自一侧超荷的自旋迹。取[模型](cone.md)中沿内部第 1 轴的最高权场 $X_{\rm high}$，指定 $Q$ 绕第 3 轴。采用其每个手征幂非零的标准输入，取相应单位态 $\Psi_n$。则

$$
D=R_{\rm sc}=\delta n,\quad F=n,\quad
\text{内部自旋}=\text{第 1 轴权}=n,\quad
\langle J^2\rangle=n/2 .
$$

令 $A_n$ 为下述带 $F=-1,R_{\rm sc}=-\delta$ 的反手征线性组合的宏观平均或其有界近似。于是 $[R_{\rm sc},V]=-\delta V$，$\Xi$ 有 $F=R_{\rm sc}=0$，从而 $\langle K_n\rangle_\Xi=\langle D/n\rangle_\Xi$。

**只需要下列两个响应。** 取极限或一列依次逼近的极限，使

$$
\langle V^\dagger[J,V]\rangle_{\Psi_n}\to\mu,\qquad
n^2\langle(V^2)^\dagger[[K_n,V],V]\rangle_{\Psi_n}\to 2\delta .
\tag{2}
$$

则由 (1)，归一化试态有 $\langle Q\rangle/n\to\mu$、$\langle D\rangle/n\to\delta$。于是 $\liminf f(q)/q\le\delta/\mu=\mu$，其中 $f$ 是固定 $F=0$ 后的谱。否则若 $f(q)\ge(\mu+\epsilon)q$ 对所有充分大正荷成立，由 $D\ge0$ 有全空间界 $D\ge(\mu+\epsilon)Q-C_\epsilon$，与试态矛盾。此步不需要 $Q$ 的方差估计。

## 如何由手征态的真空极限取得响应

以下是 (2) 的一组充分输入及推导，不是已经构造的 Wightman 网。

### 初态对应的点

若[跨尺度](scale.md)与[投影](projection.md)的输入也对这列手征态成立，就可识别其条件真空。用第 1 轴权替换 $Q$ 作比较。第一轴 Killing 场实模平方在 $X$ 支至多 $Br^2$，在第二支为零。以速度 $\delta K_1$ 配平方，因 $\delta^2 B=1/4$，得经典下界 $\delta$，手征态恰好取到。故在[式 (7)](projection.md) 中每个样本空间均匀，$s=0$，第一轴达到极点，$v=\delta K_1=\delta K_F$。相对于第 3 轴这是平衡点。由 $F/n=1$ 有

$$
4\pi r_*^2=(\delta B)^{-1}=4\delta.
$$

相位 $\varphi$ 为随机整体相位，由 $F$ 不变性其分布为 Haar。其余坐标可通过固定轴的选择使 $\psi=0$。也可把此处的单一相位真空混合与局域相关函数收敛直接作为对手征态的假设。

### 选取相位函数

固定代表点 $x_*$，在此点 $X_\pm=c_\pm\ne0$。定义复反手征线性组合及其真空相位

$$
a=\frac{1-\mu}{2}\frac{\bar X_+}{\bar c_+}
  +\frac{1+\mu}{2}\frac{\bar X_-}{\bar c_-},
\qquad \vartheta=\arg a.
\tag{3}
$$

本节的小写 $a$ 只表示该组合，不表示锥的指数。在初始相位轨道 $a=e^{-i\varphi}$。微分的径向、极角分量为零，故

$$
d\vartheta=-d\varphi+\mu\,d\psi,\qquad
d\vartheta(K_Q)=\mu,\qquad
\frac{|d\vartheta|^2}{4\pi}
=\frac{B^{-1}+\mu^2 A^{-1}}{4\pi r_*^2}=2\delta .
\tag{4}
$$

第一条响应是相位对指定圆周的变化。第二条是一个平直真空的零动量能量加权响应。

### 有界片条件

对固定物理时间窗 $g_T(t)=T^{-1}g(t/T)$，$g$ 实光滑、紧支撑、积分一，将空间分成 $O(n^2)$ 个固定尺寸的片。令 $A_n$ 近似

$$
\frac{1}{4\pi n^2}\int dt\,dA\ g_T(t)\,a(t,y).
$$

要求可用同荷、偶的有界局域片算符作平均。每个单片及用于 (1) 的时间导数、味导数在固定精度下有一致算符范数界，支撑略加大后邻接数仍有界。可取紧群 Fourier 分量来保持 $F,R_{\rm sc}$ 的精确权。还需初始态上的条件局域收敛适用于这些算符和导数，其宏观平均在每个条件真空中趋于相应的真空值。要求有界片近似在真空均值、其味导数和下述二次响应上可任意精确，并允许先固定近似与时间窗令 $n\to\infty$，再改进近似。可把 $A_n$ 乘常数，将初始相位轨道上的模长归一为一。

这些条件给 $A_n$、各阶使用的单导数 $O(1)$。两个此类平均的交换子为 $O(n^{-2})$，三重嵌套为 $O(n^{-4})$，因为每次新加入的片必须邻接已出现的片。对 $h(T)$ 用光滑函数的 Fourier 表示，导数每次插入一次交换子，再加上 Leibniz 法则，给出 (1) 所需的 $V$ 交换子界。此处 $T=A^\dagger A$ 只用于函数演算。若近似通过有间隙的大方片实现，可在固定时间窗后取方片边长远大于该窗的极限，边界面积比例趋零。

### 二阶响应

对两个宏观平均 $U,W$，记 $\mathcal B_n(U,W)=n^2[U,[H_n,W]]$。以平均生成元的函数为参数作链式法则时还会出现 $n^2[U,W][H_n,V_0]$ 一类项，其中 $V_0$ 为一个宏观生成元。这些项在初态矩中趋零。对 $A_n$ 及其伴随，$\|[H_n,A_n]\Psi_n\|=O(1/n)$ 由移位引理中同样的一阶、三阶正谱估计以及 $R_{\rm sc}$ 权得出。可把时间导数移到最右，因为与另一个平均的交换子为 $O(n^{-2})$，与已放大 $n^2$ 的交换子的再交换也为 $O(n^{-2})$。$n^2[U,W]$ 中的两个导数若都落在不同因子上，正是上述可忽略项。依此先对多项式、再对 Fourier 积分的光滑函数得到在极限中的双导子法则。对带荷 $V$，将 $H_n$ 换成 $K_n$ 不改变 $[[H_n,V],V]$。

$V$ 的符号在初态相位轨道附近为 $e^{i\vartheta}$。双导子法则及 $[J,\cdot]=-i\mathcal L_{K_Q}$ 在符号上的作用给

$$
V^\dagger[J,V]\ \leadsto\ d\vartheta(K_Q),\qquad
n^2(V^2)^\dagger[[H_n,V],V]\ \leadsto\ \mathcal B(\vartheta,\vartheta).
$$

第二式负号由 $[[H_n,V],V]=-[V,[H_n,V]]$ 与 $i^2$ 抵消。右边只需在给定相位处用 $a,\bar a$ 的一个实线性组合 $L$，使 $dL=d\vartheta$。例如 $L=\operatorname{Im}(e^{i\varphi}a)$，这里 $\varphi$ 是该样本的常参数。实际插入的 $V$ 无需得知样本。相位的系数来自函数演算。条件真空中 $n^2$ 放大的双交换子只剩靠近的两片，按类空局域性可先固定时间窗取平坦极限。其余远处的宏观因子由初始相位真空律取值。

为写出归一化，平坦真空 $x$ 中设

$$
\langle L(t,y)L(0,0)\rangle_{\rm conn}
=\int d\rho_x(m^2)\int\frac{d^2p}{(2\pi)^2\,2\omega}\,
e^{-i\omega t+ip\cdot y},\qquad \omega=\sqrt{|p|^2+m^2}.
$$

对单位时间窗涂抹的实场，$\langle[L,[H_{\rm flat},L]]\rangle=2\langle L H_{\rm flat} L\rangle$，能量权抵消 $2\omega$ 的分母。两个平均中一个面积积分给 $4\pi n^2$，相对位移积分取零动量。因此

$$
\mathcal B_T(\vartheta,\vartheta)
=\frac{1}{4\pi}\int |\widehat g(Tm)|^2\, d\rho_x(m^2)
\ \longrightarrow\ \frac{|d\vartheta|^2}{4\pi}.
$$

此处用标准温和谱测度与无质量原子 $\rho_x(\{0\})=|dL|^2$，后者是静态真空中实锥度量的归一化输入。相位相关的真空由精确味对称联系。由 (4) 即得 (2)。

## 范围

上界来自受保护初态的变分，不需要给每个目标扇区找一个预先指定的长多重态，更不要求同时构造辅助荷库。若不能验证有界片条件，就不能从公共域上的弱局域性直接使用范数交换子界。此处仅证明 (1) 的抽象引理和给定局域响应输入的条件推论。常数阶仍需要[另一侧的下界](probe.md)。

## 有界片近似的一种充分条件

若涂抹场是强局域网的闭关联算符，且[局域矩输入](scale.md) 对必要的全部固定阶乘积成立，则可直接对片算符作模长截断。对一片中的闭涂抹 $B$ 取 $B_b=B h_0(B^\dagger B/b^2)$，其中 $0\le h_0\le1$ 光滑、在 $[0,1]$ 为一、紧支撑。则 $\|B_b\|\le Cb$，且

$$
\|(B_b-B)v\|\le C_k b^{-2k}\|B(B^\dagger B)^k v\| .
$$

伴随式同理，可用极分解把截断移到 $BB^\dagger$ 上。要求此处各测试向量在相应乘积的域中。对固定阶相关函数从左到右作望远镜替换，左边已有界的因子只损失 $b$ 的固定次幂，右边尚未替换的因子及显示的高次幂由原始局域矩控制。因此误差可做到任意负幂。再作小时间卷积、味环面 Fourier 投影以获得所需的时间导数和精确荷。时间导数放在卷积核上，先保持卷积宽度固定，去掉模长截断后再令宽度趋零。

两个极限存在细节。第一，保留有限 $b$ 时只需 $\limsup_n\|(T-1)\Psi_n\|\le C_k b^{-k}$ 对每个 $k$，故成功率的损失在先取 $n$ 极限后也可压至任意负幂。移位引理中各交换子界的常数至多按 $b$ 的固定幂增长，选取更大的 $k$ 即可。第二，只需计算 $h(T)$ 及其有限阶导数。把它们移到右侧时二重与三重交换子按上述阶数控制，再用 $\|(h^{(j)}(T)-h^{(j)}(1))\Psi_n\|\le C_j\|(T-1)\Psi_n\|$。由此无需对任意有界函数先验假定矩确定性。放大的二阶交换子只有有界系数的局域近片平均，因此同样允许上述替换。强局域性及闭算符乘积域是本段使用的额外条件。

## 从平均改善为全序列上界

在同一宏观相位收敛输入下，试态的 $Q$ 涨落实际上是 $o(n)$。因为 $[J,V]$ 与 $\mu V$ 的符号在整个初态相位轨道上相同，对两者差的模平方也作宏观极限，就有 $\|([J,V]-\mu V)\Psi_n\|=o(1)$。交换子展开给

$$
\left\|(J/n-\mu)V^n\Psi_n\right\|
\le n^{-1}\|J\Psi_n\|+\|([J,V]-\mu V)\Psi_n\|+O(n^{-1}) .
$$

逼近误差仍按固定截断、大 $n$、再放宽截断的顺序处理。每个充分大的整数 $n$ 都有手征初态，因此可用逐段对角线取全序列。若起初只知每个子列有收敛的进一步子列，(4) 对所有允许样本相同，反证取子列即可。对每个正整数 $q$ 和固定 $\epsilon>0$，取 $n=\lceil(1+\epsilon)q/\mu\rceil$，则在归一化试态上 $Q\ge q$ 的概率趋于一。由 $D\ge0$ 和[单调性](threshold.md) 得

$$
\limsup_{q\to\infty}\frac{f(q)}q
\le \frac{\delta(1+\epsilon)}{\mu}.
$$

令 $\epsilon\downarrow0$，结合有条件的[领先下界](projection.md) 即有 $f(q)/q\to\mu$。

## 任意固定内部射线，且保持 $R_0=0$

荷移位法还给[边界判据](edge.md)所需的附加投影上界。固定 $0\le\nu=m/q<1$，令
$$
\omega=\sqrt{\delta/(1-t\nu^2)},\qquad
N=\operatorname{round}(q/\omega),\qquad l=N-m,\qquad
\kappa=\frac{\omega-\nu}{1-\nu\omega}.
$$
取物理半径 $N$ 和手征幂 $N$，把内部最高权轴旋转到与第 3 轴的夹角余弦为 $\nu$ 的方向。初态严格满足 $F=N$，$R_0=R_{\rm sc}-\delta F=0$，而 $Q/N$ 均方趋于 $\nu$。条件真空轨道取 $u=\nu$，仍有 $4\pi r_*^2=4\delta$。两极都未触及。把 (3) 中的 $\mu$ 改为 $\kappa$，用该轨道的 $c_\pm$ 归一。则 $d\vartheta=-d\varphi+\kappa\,d\psi$，且

$$
\frac{|d\vartheta|^2}{4\pi}
=\delta+\frac{(\kappa+\nu)^2}{1-\nu^2}
=\delta+\frac{\omega^2(1-\nu^2)}{(1-\nu\omega)^2}.
$$

将引理用于 $V^l$ 而非 $V^N$，只把交换子展开的系数换成 $l,\binom l2$，所有界照旧，因为 $l=O(N)$。在 $Q$ 估计里先减去数 $\nu N$。终态严格有 $F=m,R_0=0$。指定荷除以 $N$ 均方趋于
$\nu+(1-\nu\omega)\kappa=\omega$。能量除以 $N$ 趋于

$$
\delta\nu\omega+\frac12\left[\delta(1-\nu\omega)^2+
\omega^2(1-\nu^2)\right]=\delta .
$$

因此均值的能荷比趋于 $\delta/\omega$，恰为[射线的经典斜率](family.md)。为得到精确 $Q=q$ 的上界，固定稍大的目标 $q'=(1+\epsilon)q$，在上述公式中用 $q'$ 和 $\nu'=m/q'$，$m$ 保持不变。终态有 $Q\ge q$ 的概率趋于一。同一 $F,R_0$ 子空间有完整内部 $SO(3)$ 表示，故可用权的单调性。最后 $\epsilon\downarrow0$，得到
$$
\limsup E_n(\alpha n)/n\le\sqrt{\delta[(1+\alpha)^2-t]}
$$
对每个固定正有理数 $\alpha$ 成立。所有极限都只用固定方向的输入，各方向由味旋转得到。
