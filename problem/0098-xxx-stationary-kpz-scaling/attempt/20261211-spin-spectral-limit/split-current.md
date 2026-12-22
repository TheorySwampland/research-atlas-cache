# 分段消去公共切口上的流源

2026-12-11，端名 `atlas-98`。以下为本次纸面推导，待独立复核。只用[单侧检验](one-sided-test.md)中的有限自旋变换、同切口乘积结构和微观动力学，不用流体假设。结论改进全空间动量上的流平均上界，尚未辨认原题的极限。

## 结果

在原题全迹 Hilbert 空间上记 $\theta=\theta_{b,0}$，其中 $b=1,\tfrac32,2,\ldots$ 对应辅助自旋 $b-\tfrac12$，快度为零。$j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z$，$\delta=i[H,\cdot]$。$\|\cdot\|_2$ 用归一迹，$\|\cdot\|_k$ 用平移纤维。具体地，$X_x$ 是 $X_0$ 的平移时，约定
\[
 \|X\|_k^2=\sum_{l\in\mathbb Z}e^{ikl}\langle X_l,X_0\rangle,\qquad
 \langle A,B\rangle=\tau(A^\dagger B).
\]
所有有限辅助因子在固定参数下都有指数衰减的迹 $L^2$ 空间尾。确实可把截断宽度等分给有限多行，每行对外侧辅助因子作单行吸收，保留已有物理和辅助因子为旁观张量因子。各行在等距映射后累加的误差仍指数衰减。对零均值向量的远距平移内积，由不交局域近似的迹因子化得到绝对可和性。下标 $2$ 代表物理范数时不与动量混用。

令 $P_n=n^{-1}\sum_{m=0}^{n-1}\theta^m$。证明对所有正整数 $n$，
\[
 \boxed{\displaystyle
 \sup_k\|P_n j\|_k\ \le\
 C\left[n^{-1/2}+\frac{\log(en)}{b}\right].}
 \tag{1}
\]
特别地，取 $n$ 约为 $b^2/\log^2(eb)$，右端为 $O(\log(eb)/b)$，优于用原来的 $O(n^{-1/2}+\sqrt n/b)$ 优化得到的 $O(b^{-1/2})$。

机制是同一公共切口上前段和反序后段的源具有联合的 Dirichlet 估计。将切口放在两个不同的完整序列中，后段源可以精确消去。直接估计单个前段源的逆能量范数会失去这个消去。

## 公共切口

固定辅助因子数 $N$。在每个物理站点 $p$，令
\[
 U_i=\frac{\frac12+\boldsymbol\sigma_p\cdot\boldsymbol J_i}{b},\qquad
 V=U_N\cdots U_1.
\]
各 $\boldsymbol J_i$ 分属独立辅助矩阵代数，各 $U_i$ 自伴、酉。设 $\mathcal A_N$ 为辅助矩阵代数的张量积。按正向顺序在切口 $x$ 作保迹嵌入
\[
 \iota_{N,x}(\boldsymbol J_i)=\theta^{i-1}\boldsymbol B_{b,0;x}.
\]
前 $m$ 个因子在 $N$ 个因子中的像和单独嵌入相同。连续 $m$ 个因子若在前面多了 $l$ 个因子，其像恰为原来像的 $\theta^l$。这两点来自定义，无需交换同标签因子。单站递推为
\[
 \iota_{N,x}(Z)=(\operatorname{id}_x\otimes\iota_{N,x+1})
 [V^\dagger(I\otimes Z)V].
 \tag{2}
\]
同理 $\theta^N$ 对单站输入 $X$ 用 $V^\dagger(X\otimes I)V$，对两站输入用 $V_0V_1$ 的共轭。用有限有序列先按站点重排，再逐层吸收辅助因子，即证 (2) 和这两个变换公式。

写
\[
 J_V(F)=\operatorname{tr}_p(V^\dagger F V),\quad
 E_V(Z)=J_V(I\otimes Z),\qquad
 R(V)=J_V(\boldsymbol\sigma\otimes I).
\]
$E_V$ 是辅助因子上的保迹压缩。对作用在相互独立因子上的向量定义
\[
 C(v,w)=(v^y w^x-v^x w^y)/4,\qquad
 Q(V)=J_V\big(C(\boldsymbol\sigma,R(V))\big).
 \tag{3}
\]
取空列时 $R=0,Q=0$，这一约定将用于端点。把 $j_0$ 先经 $\theta^m$ 作用，然后取对 $[2,\infty)$ 的条件期望，得到
\[
 \mathbb E_{\ge2}\theta^m j_0
 =\iota_{m,2}\big(Q(U_m\cdots U_1)\big)=:q_m .
 \tag{4}
\]
事实上，先迹掉物理站点 $0$ 将 $j_0$ 中的首个 Pauli 变为 $R(U_m\cdots U_1)$，留下次站点的 Pauli 和 (3) 的符号，接着迹掉站点 $1$。$q_m$ 为物理链上的向量，$Q(V)$ 是辅助矩阵。

## 允许非零物理偏迹的估计

对 $\xi=e^{ik}$，写 $\zeta=\bar\xi$。对任一作用在单个物理站及辅助因子上的 $F$，置
\[
 Z=J_V(F)-\zeta\,\operatorname{tr}_p F,\qquad
 \mathfrak d_\xi(X)=\operatorname{Re}\langle X,(I-\xi E_V)X\rangle.
\]
假设 $Z$ 的辅助迹为零。则
\[
 \boxed{\displaystyle
 \|\iota_{N,2}(Z)\|_k\le 2\|F\|_2 .}
 \tag{5}
\]
确有
\[
 \langle Z,X\rangle=\langle F,V(I\otimes X)V^\dagger-\xi(I\otimes X)\rangle,
 \quad
 |\langle Z,X\rangle|^2\le2\|F\|_2^2\mathfrak d_\xi(X).
\]
第二式通过展开差的平方范数得到。对 $0<\rho<1$ 令 $X=(I-\rho\xi E_V)^{-1}Z$。因为
$\operatorname{Re}\langle X,Z\rangle=(1-\rho)\|X\|_2^2+\rho\,\mathfrak d_\xi(X)$，有 $\operatorname{Re}\langle X,Z\rangle\le2\|F\|_2^2/\rho$。另一方面 (2) 给
$\langle\iota_{N,2+l}(Z),\iota_{N,2}(Z)\rangle=\langle Z,E_V^l Z\rangle$ 对 $l\ge0$ 成立。故让 $\rho\uparrow1$，$2\operatorname{Re}\langle Z,X\rangle-\|Z\|_2^2$ 趋于 (5) 左侧的平方。每个动量都可单独选择 $F$。这一步不使用统一谱隙。

## 两段的联合估计

在 $0\le m\le N$ 处把单站门分段，
\[
 V=V_R V_L,\quad V_L=U_m\cdots U_1,\quad V_R=U_N\cdots U_{m+1},\qquad
 r_m=R(V_L),\quad s_m=R(V_R^\dagger).
\]
使用两个提升
\[
 F_m=V_R C(\boldsymbol\sigma,r_m)V_R^\dagger,\qquad
 G_m=V_R C(\boldsymbol\sigma,s_m)V_R^\dagger.
\]
令 $g_m=C(s_m,r_m)$，因 $r_m,s_m$ 作用在不交因子上，可交换两者并改变符号。四个偏迹恰为
\[
 \begin{array}{c|cc}
    & J_V & \operatorname{tr}_p\\ \hline
 F_m& Q(V_L)& g_m\\
 G_m&-g_m& Q(V_R^\dagger)
 \end{array}
\]
例如 $J_V(G_m)=\operatorname{tr}_p(V_L^\dagger C(\boldsymbol\sigma,s_m)V_L)=C(r_m,s_m)$。因此
\[
 \boxed{\displaystyle
 (J_V-\zeta\operatorname{tr}_p)(F_m-\zeta G_m)
 =Q(V_L)+\zeta^2 Q(V_R^\dagger).}
 \tag{6}
\]
这两个源分别只占据前 $m$ 和后 $N-m$ 个因子。反向后段的符号和 $\zeta^2$ 在两次使用时必须一致。

下面计算提升的整个 Gram 矩阵。设
\[
 t=1-\frac{4\chi_b}{b^4},\qquad
 \alpha=-\frac{1-b^{-2}}3 .
\]
当 $0\le m\le l\le N$ 时，
\[
 \boxed{\displaystyle
 \langle F_m,F_l\rangle=\frac{1-t^m}{8}\alpha^{l-m},
 \qquad
 \langle G_m,G_l\rangle=\frac{1-t^{N-l}}8\alpha^{l-m}.}
 \tag{7}
\]
设 $V_D=U_l\cdots U_{m+1}$。定义 $A_D$ 为物理 Pauli 部分的系数，即
$V_D^\dagger\sigma^i V_D=\sum_j A_D^{ij}\sigma^j+R(V_D)^i$。于是 $r_l=A_D r_m+R(V_D)$。消去 $F_m,F_l$ 中共同的最右段 $U_N\cdots U_{l+1}$，其内积为
\[
 \big\langle V_D C(\boldsymbol\sigma,r_m)V_D^\dagger,\,
 C(\boldsymbol\sigma,A_Dr_m+R(V_D))\big\rangle.
 \tag{8}
\]
$R(V_D)$ 一项因 $\operatorname{tr}_L r_m^i=0$ 消失。由物理 Pauli 部分的正交性和逐因子迹，
$\operatorname{tr}_L(r_m^i r_m^j)=(1-t^m)\delta_{ij}$，参见[单侧检验](one-sided-test.md)式 (13) 之前的计算。又因每个单门的实指标系数矩阵对称，各因子代数互相交换，逆序的系数矩阵恰为 $A_D^{\mathsf T}$。故在 (8) 对物理站及前段取迹后得到
\[
 (1-t^m)\operatorname{tr}_D\det
 \begin{pmatrix}
 A_D^{xx}&A_D^{xy}\\ A_D^{yx}&A_D^{yy}
 \end{pmatrix}\bigg/8 .
\]
这里二阶行列式按先第一行后第二行定义，改变两个因子的次序不改变迹。为避免在非交换代数上使用行列式乘法，也可直接把这个归一迹写成 $\operatorname{tr}_D[A_D\otimes A_D]$ 在单位反对称张量 $(e_x\otimes e_y-e_y\otimes e_x)/\sqrt2$ 上的矩阵元。

单门的系数为
\[
 A^{ij}=(-1+1/(2b^2))\delta_{ij}+\{J^i,J^j\}/b^2.
\]
于是 $\operatorname{Tr}_3 A=3\alpha I$ 且 $\operatorname{tr}_s\operatorname{Tr}_3(A^2)=3t$，前者用 Casimir，后者用物理标量部分 $2\boldsymbol J/b^2$ 的平方范数。由旋转协变，$\operatorname{tr}_s[A\otimes A]$ 在反对称张量上为标量，取反对称子空间的迹给出系数
\[
 \frac{9\alpha^2-3t}{6}=\alpha .
\]
不同门分属不同辅助因子，按原先的指标乘法顺序有 $\operatorname{tr}_D[A_D\otimes A_D]=(\operatorname{tr}_s[A\otimes A])^{l-m}$。这证明 (7) 第一式。对所有 $G_m$ 同时作 $V^\dagger(\cdot)V$ 共轭，得 $V_L^\dagger C(\boldsymbol\sigma,s_m)V_L$，恰为整列反序后在 $N-m$ 切分的 $F$，故第二式也成立。

任取 $M$ 个切分点组成的区间 $I\subseteq\{0,\ldots,N\}$，利用 $|\alpha|\le1/3$，$1-t^N\le\min(1,4N/(3b^2))$，由 (5)–(7) 得
\[
 \boxed{\displaystyle
 \left\|\iota_{N,2}\left(\frac1M\sum_{m\in I}
 [Q(V_L)+\zeta^2Q(V_R^\dagger)]\right)\right\|_k
 \le C \sqrt{\frac{\min(1,N/b^2)}{M}} .}
 \tag{9}
\]
式 (9) 的两项分别使用 (7) 后用三角不等式合并，不需要 $F_m$ 与 $G_l$ 间的交叉估计。

## 消去后段

取 $N=2M$ 及 $I=\{M,\ldots,2M-1\}$，再另取 $N=M$ 及 $I=\{0,\ldots,M-1\}$。第二个等式整体施加 $\theta^M$，于是后段的各项在同一切口的同一批因子上，与第一个等式的后段逐项相同。两个平均的差因此满足
\[
 \left\|\frac1M\sum_{m=0}^{M-1}(q_{m+M}-\theta^M q_m)\right\|_k
 \le C\min\{M^{-1/2},b^{-1}\}.
 \tag{10}
\]
用到的等距性来自保迹性与平移交换，对每个固定的变换及本文向量，绝对可和性保证适用于每个 $k$。

设 $A_M=M^{-1}\sum_{m=0}^{M-1}q_m$。由 (10)，
\[
 \left\|A_{2M}-\tfrac12(I+\theta^M)A_M\right\|_k
 \le C\min\{M^{-1/2},b^{-1}\}.
\]
从 $A_1=0$ 逐次加倍，得 $\|A_{2^l}\|_k\le Cl/b$。对 $n=2^l$，将 $P_nj_0$ 分解为
\[
 (I-\mathbb E_{\ge1})P_nj_0
 +(\mathbb E_{\ge1}-\mathbb E_{\ge2})P_nj_0+A_n .
\]
前两项各自有确定的首个非恒等 Pauli 站点，故各自的任意不同平移正交，纤维范数等于物理点范数。每一项的点范数均至多 $\|P_nj_0\|_2\le C/\sqrt n$，最后的界用 $\tau(j_0\theta^m j_0)=\alpha^m/8$，见[单侧检验](one-sided-test.md)式 (12) 后的两站证明。因此 (1) 对二的幂成立。对普通 $n$ 将正向平均区间按二进制分成连续块，每种长度至多一块。每块是相应平均的酉平移，$\sum_{2^l\le n}2^{l/2}\le C\sqrt n$ 给出 (1)。同证明将对数截到 $\log(e\min\{n,b^2\})$ 也成立，因为 (10) 中 $M>b^2$ 的加倍误差之和至多 $C/b$。

## 物理时间后果

对每个固定 $b,n$，由 $\delta B_{b,0;x+1}=(I-\theta)j_x$，
\[
 j_x-P_nj_x=\delta D_x,\qquad
 D_x=\frac1n\sum_{i=0}^{n-2}(n-1-i)\theta^i B_{b,0;x+1}.
\]
精确协方差 $\tau(B_{b,0;l}B_{b,0;0})=\chi_b(1-b^{-2})^{|l|}$ 给出
\[
 \sup_k\|D\|_k\le C n b^2.
\]
由酉性，
\[
 \left\|\int_0^t\alpha_s(j)\,ds\right\|_k
 \le C\left[n b^2+|t|\left(n^{-1/2}+\frac{\log(en)}b\right)\right].
 \tag{11}
\]
可先对所有有限物理包使用此界，右端再乘包系数的 $\ell^2$ 范数，避免对纤维生成元定义域另作假设。对左端由局域性得连续 Fourier 谱，有限包的界遂给逐 $k$ 的估计。对 $t\gg1$ 用
\[
 b\asymp t^{1/5}(\log t)^{3/5},\qquad
 n\asymp t^{2/5}(\log t)^{-4/5},
\]
取允许的整数。对 $F$ 用[相同约定](one-sided-test.md)，自旋连续性与 (11) 给
\[
 \begin{aligned}
 1-F(k,t)
 &= 2|1-e^{ik}|^2
   \left\|\int_0^t\alpha_s(j)\,ds\right\|_k^2\\
 &\le C |1-e^{ik}|^2 t^{8/5}(\log t)^{4/5},\\
 \boxed{\displaystyle
 M_2(t)=4\sum_x x^2 C(x,t)\ \le C t^{8/5}(\log t)^{4/5}.}
 \end{aligned}
 \tag{12}
\]
第二行以下的矩界用有限时刻的空间指数尾和 $k\to0$。因 $|F|\le1$，对每个复 Schwartz 测试 $\varphi$，
\[
 4\sum_x C(x,t)\varphi(x/L(t))\longrightarrow\varphi(0)
 \quad\text{若}\quad
 L(t)\gg t^{4/5}(\log t)^{2/5}.
\]
同样，用 $z\int_0^\infty e^{-zt}\int_0^t\alpha_s(j)\,ds\,dt$ 及谱定理，对 $z\downarrow0$ 有
\[
 \sup_k\ z\int_0^\infty e^{-zt}
 \operatorname{Re}\langle j,\alpha_t j\rangle_k\,dt
 \le C z^{2/5}[\log(1/z)]^{4/5}.
 \tag{13}
\]
由 (1) 改写[单侧检验](one-sided-test.md)式 (8) 的参数为
$b\asymp R^{1/4}(\log R)^{1/2}$、$n\asymp R^{1/2}/\log R$，取常数使 $n\chi_b\le\chi_{\lceil\sqrt R\rceil}/4$，还得到
\[
 \mathscr D_\phi(R,z)
 \ \ge\ \frac{c_\phi R^{-3}}{z^2+R^{-5/2}\log R}.
\]
这里仍有衰减，未得出所需正极限。

## 两级平均

可以再改善 (1) 所得的幂次。定义 $P_{a,m}=m^{-1}\sum_{i=0}^{m-1}\theta_{a,0}^i$，$P_{b,n}$ 同理。以下全都在零快度取探针，$\theta_a,\theta_b$ 表示相应变换。首要估计为
\[
 \boxed{\displaystyle
 \sup_k\|P_{a,m} P_{b,n}j\|_k
 \le C\left[
  \|P_{a,m} P_{b,n}j_0\|_2+
  \sqrt{\frac{m}{a^2 n}}+\frac{\log(en)}{b}
 \right].}
 \tag{14}
\]
本式对所有允许的 $a,b,m,n$ 成立。注意 $m$ 所伴随的平方代价被后一级的次数 $n$ 除掉。只把 (1) 的两个结果用三角不等式合并不会给出这个因子。

证明 (14) 时，固定 $0\le i<m$，在切口取前 $i$ 个标签为 $a$、后 $n$ 个标签为 $b$ 的独立因子。把 (6) 的切分点改成 $i+l$，$0\le l<n$，使 $V_L$ 含 $i$ 个 $a$ 因子和 $l$ 个 $b$ 因子，$V_R$ 只含 $n-l$ 个 $b$ 因子。两段的迹运算原封不变。记 $t_v=1-4\chi_v/v^4$ 和 $\alpha_b=-(1-b^{-2})/3$，则 $l\le h$ 时 (7) 的对应式为
\[
 \langle F_{i+l},F_{i+h}\rangle
 =\frac{1-t_a^i t_b^l}{8}\alpha_b^{h-l},\qquad
 \langle G_{i+l},G_{i+h}\rangle
 =\frac{1-t_b^{n-h}}8\alpha_b^{h-l}.
\]
这是因为在两切分点之间只传播 $b$ 门，前段的物理 Pauli 部分则有 Gram 系数 $t_a^i t_b^l$。故两提升的 $l$ 平均的平方范数至多 $C(i/a^2+n/b^2)/n$。在 (5) 使用这些提升，再减去全为 $b$ 的长度 $n$ 的 (9) 经 $\theta_a^i$ 作用的结果。与 (10) 相同，后段精确消去。写 $q(W)=\mathbb E_{\ge2} Wj_0$，得到
\[
 \left\|\frac1n\sum_{l=0}^{n-1}
 \big(q(\theta_a^i\theta_b^l)-\theta_a^i q(\theta_b^l)\big)
 \right\|_k\le C\left[\sqrt{\frac{i}{a^2n}}+\frac1b\right].
 \tag{15}
\]
由 (1) 证明中的 $A_n$ 界，第二个平均的范数至多 $C[n^{-1/2}+\log(en)/b]$，但此处可改用更精确的
\[
 \|A_n\|_k\le C\log(en)/b\quad\text{对所有整数 }n .
 \tag{16}
\]
为证 (16)，用 (9) 的两次消去，将 $N=L+M$ 的末 $M$ 个切分点和长度 $M$ 的所有切分点比较，得到
\[
 \left\|M^{-1}\sum_{i=0}^{M-1}q_{L+i}-\theta^L A_M\right\|_k
 \le (C/b)\sqrt{(L+M)/M}.
\]
当 $L=\lfloor n/2\rfloor$、$M=\lceil n/2\rceil$ 时右侧为 $O(1/b)$，于是 $\|A_n\|_k\le\max(\|A_L\|_k,\|A_M\|_k)+C/b$。由 $A_1=0$ 归纳即证。回到 (15) 对 $i$ 平均，得到全尾的界。与 (10) 后的证明相同，首两站各自的条件期望差的纤维范数不超过整个两级平均的点范数。相加得 (14)。

### 点范数

用[有限载体上的压缩通道](https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/retained-carrier-channel.md)的如下估计，补全常数和论证。置 $A_*=2+(m-1)a$。则
\[
 \boxed{\displaystyle
 b\ge576 A_*^2
 \quad\Longrightarrow\quad
 \|P_{a,m}P_{b,n}j_0\|_2^2\le\frac{9}{8mn}.}
 \tag{17}
\]
在切口 $0$ 保留 $m-1$ 个 $a$ 因子和两个基本标签 $1$。基本变换是向右平移，故对每个 $0\le i<m$，将前 $i$ 个 $a$ 因子后接两个基本标签，便把 $\theta_a^i j_0$ 放入同一个有限代数。不同次序的像相同，因[单侧检验](one-sided-test.md)式 (15) 逐次交换相邻因子。$H_*=P_{a,m}j_0$ 在此代数中是共同旋转下的自旋一向量的一个分量。

一般地，保留标签 $a_1,\ldots,a_d$，和为 $A_*$。在尾端加入一个新 $b$ 因子并将其移到首端。由同一换序公式，$\theta_b$ 在保留代数上的作用是与新因子作酉共轭，所用酉矩阵 $V_*$ 是各 $\mathbb R_{a_j,b}(0)$ 按换序次序的乘积。对新因子取迹得到通道
\[
 \Phi(X)=\operatorname{tr}_b[V_*(X\otimes I)V_*^\dagger].
\]
顺序反向的约定同样适用后面的界。重复作用时新因子分别是保留序列之后的第一个、第二个、依次下去的独立 $b$ 因子。因为 $\theta_b$ 与保留序列的变换交换，它把这一串新因子中的第 $j$ 个移到第 $j+1$ 个。故对保留代数的条件期望精确为 $\Phi^l$。这个迭代使用了完整的有限保留代数。

具体估计单个门。若保留自旋为 $t=c-\tfrac12$，新自旋为 $s=b-\tfrac12$，$b\ge2c$，快度差为零的 $\mathbb R$ 在总自旋 $F$ 上取值 $(-1)^{s+t-F}$。对新因子取沿单位向量 $e$ 的最高权相干态 $|s,e\rangle$。在这种输入上把门换成保留自旋的旋转
$U_c(e)=\exp[i\pi(t-\boldsymbol J_c\cdot e)]$，误差满足
\[
 \big\|(\mathbb R-U_c(e)\otimes I)(\psi\otimes |s,e\rangle)\big\|
 \le \frac{2c}{\sqrt b}\|\psi\|.
 \tag{18}
\]
将 $e$ 旋至北极并取保留自旋磁量子数 $v$。总磁量子数是 $s+v$，允许的 $F=s+u$ 满足 $u\ge v$。算子 $\boldsymbol J_c\cdot\boldsymbol J_b/b$ 的本征值
\[
 x_u=u+\frac{u^2-t(t+1)}{2b}
\]
满足 $x_u-x_v\ge(u-v)/2$。此算子的期望与 $x_v$ 之差为
$[t(t+1)-v(v+1)]/(2b)\le c^2/(2b)$，所以 $u>v$ 的概率至多 $c^2/b$。$u=v$ 时两门相位相同，其他分量的相位差模至多二。不同 $v$ 给正交的误差，故 (18) 对所有输入和任意旁观因子均成立。

令 $W_*(e)=\bigotimes_j U_{a_j}(e)$。在相干态上逐个换门，用 (18) 得 $V_*$ 和 $W_*(e)\otimes I$ 的作用之差至多 $2A_*/\sqrt b$。逐项相减时，右侧已经换成的旋转不动新因子，左侧尚未换的门都是酉矩阵。对 $V_*^\dagger$ 同样成立。相干态的均匀平均为归一迹态，这是旋转不变性和不可约性的直接推论。用作用于输入的两个等距映射估计共轭之差，可知 $\Phi$ 与共同半周旋转的平均通道 $\mathcal R$ 的 $\infty\to\infty$ 差至多 $4A_*/\sqrt b$。对伴随通道应用同一论证并对偶得 $1\to1$ 界。有限维 Schatten 插值于是给出
\[
 \|\Phi-\mathcal R\|_{2\to2}\le 4A_*/\sqrt b .
\]
$\Phi$ 旋转协变，而 $\mathcal R$ 在所有自旋一分量上均为 $-I/3$，由三维半周旋转的迹为 $-1$ 即得。若 $b\ge576A_*^2$，则 $\Phi$ 在整个自旋一部分上的范数至多 $1/2$。遂有
$|\langle H_*,\theta_b^l H_*\rangle|\le2^{-l}\|H_*\|_2^2$ 对 $l\ge0$。因 $\|H_*\|_2^2\le3/(8m)$，按几何级数估计 $\|P_{b,n}H_*\|_2^2\le3\|H_*\|_2^2/n$ 给出 (17)。

### 无条件幂次

由 (14)、(17)，在 $b\ge576[2+(m-1)a]^2$ 下，
\[
 \sup_k\|P_{a,m}P_{b,n}j\|_k^2
 \le C\left(\frac1{mn}+\frac m{a^2 n}+\frac{\log^2(en)}{b^2}\right).
 \tag{19}
\]
取整数 $a\ge2$，
\[
 m=a,\qquad b=576 a^4,\qquad
 n=\left\lceil a^7/\log^2(ea)\right\rceil.
\]
因 $2+(a-1)a\le a^2$，满足条件。余流的平方范数为 $O(a^{-8}\log^2(ea))$。把 (11) 前的两条原函数相加，具体使用 $D_{a,m}+P_{a,m}D_{b,n}$，其纤维范数为
$O(ma^2+nb^2)=O(a^{15}/\log^2(ea))$。因此
\[
 \sup_k\left\|\int_0^t\alpha_s(j)\,ds\right\|_k
 \le C\left[\frac{a^{15}}{\log^2(ea)}+|t|\frac{\log(ea)}{a^4}\right].
\]
取 $a\asymp t^{1/19}(\log t)^{3/19}$，用 (12)–(13) 的同一论证，有
\[
 \boxed{\displaystyle
 \begin{aligned}
 M_2(t)&\le C t^{30/19}(\log t)^{14/19},\\
 1-F(k,t)&\le C |1-e^{ik}|^2 t^{30/19}(\log t)^{14/19},\\
 \sup_k z\int_0^\infty e^{-zt}\operatorname{Re}\langle j,\alpha_tj\rangle_k\,dt
 &\le C z^{8/19}[\log(1/z)]^{14/19}.
 \end{aligned}}
 \tag{20}
\]
特别地冻结的充分尺度改善为 $L(t)\gg t^{15/19}(\log t)^{7/19}$。

再令 $a\asymp R^{1/15}(\log R)^{2/15}$，取足够小的固定比例使 $m\chi_a+n\chi_b\le\chi_{\lceil\sqrt R\rceil}/4$。两级平均的伴随是逆向平均，因为变换酉且互相交换，两者对任意向量给相同范数。由[单侧检验](one-sided-test.md)式 (6)、(11) 得
\[
 \boxed{\displaystyle
 \mathscr D_\phi(R,z)
 \ge\frac{c_\phi R^{-3}}
 {z^2+ R^{-2-8/15}(\log R)^{14/15}}.}
 \tag{21}
\]
在 $z=R^{-3/2}$ 得 $c_\phi R^{-7/15}(\log R)^{-14/15}$，幂次优于 $R^{-1/2}$。这个比较只涉及 Abel 展宽及可传递的晚时间窗结论，没有保留[锥外计算](light-cone.md)所给的频带上端。

### 条件改进

若另能证明点范数的 $O(1/(mn))$ 平方界只需 $b\ge c_\epsilon(2+ma^2)^{1/2}a^\epsilon$，对任意 $\epsilon>0$、$m=a$、$n$ 至多为 $a$ 的某一足够高的固定次幂成立，则 (14) 仍适用。取 $b\asymp a^{3/2+\epsilon}$，$n\asymp b^2/(a\log^2 a)$，将得到余流平方范数 $O(a^{-3-2\epsilon}\log^2 a)$、原函数范数 $O(a^{5+4\epsilon}/\log^2 a)$。这意味着对任意 $\varepsilon>0$ 可得 $M_2(t)\le C_\varepsilon t^{20/13+\varepsilon}$ 以及 $\mathscr D_\phi(R,R^{-3/2})\ge c_{\phi,\varepsilon} R^{-2/5-\varepsilon}$。本条件没有用在 (19)–(21) 中。

## 多级平均只需点估计

下面消去 (14) 中的 $\sqrt m$ 损失，并推广到任意有限层。关键是同时在各切分坐标上平均提升，保留第一物理站的条件期望。为给出清晰的依赖，设
\[
 a_1,\ldots,a_d\ge1,\qquad
 m_1,\ldots,m_d\ge1,\qquad
 U_i=\theta_{a_i,0},\qquad
 P=\prod_{i=1}^d P_{a_i,m_i},\qquad M_{>i}=\prod_{j=i+1}^d m_j,\quad
 M=\prod_{i=1}^d m_i .
\]
设 $K\ge1$ 满足下面的**点估计**。每个 $1\le i\le d$ 和 $1\le l\le m_i$ 都有
\[
 \left\|P_{a_i,l}\prod_{j>i}P_{a_j,m_j}j_0\right\|_2^2
 \le \frac{K}{lM_{>i}} .
 \tag{22}
\]
只要一个后缀的第一边长度可以变，后面的长度可固定。将证明如下**全动量估计**，其中 $C_0$ 为绝对常数，
\[
 \boxed{\displaystyle
 \sup_k\|Pj\|_k
 \le C_0^d\sqrt K
 \left[
 \frac1{\sqrt M}+
 \log(eM)\sum_{i=1}^d\frac1{a_i\sqrt{M_{>i}}}
 \right].}
 \tag{23}
\]
(22) 是静态有限辅助张量问题。由 (17) 的证明，若每个 $j\ge2$ 都满足
\[
 a_j\ \ge\ 576\left[2+\sum_{i<j}(m_i-1)a_i\right]^2 ,
 \tag{24}
\]
依次加入新载体就可以取 $K=3^d$，因为所有子区间平均仍在同一保留代数中。[低阶估计](low-rank.md)式 (1) 将给出更强的替代条件。

### 首站的精确损失

设 $C=\mathbb E_{\ge1}$，作用在右半链 $[0,\infty)$ 上。本小节 $\Theta=\theta_{a,0}$、$t=1-4\chi_a/a^4$。对 $CX=0$，
\[
 \|(I-C)\Theta^l X\|_2^2=t^l\|X\|_2^2 .
\]
事实上 $X=\sum_\alpha\sigma_0^\alpha X_\alpha$，$X_\alpha$ 属于 $[1,\infty)$，变换后首站的 Pauli 系数由 $l$ 个门的 $A$ 矩阵乘积给出。它们的归一辅助 Gram 为 $t^l I$，与其右侧的 $\Theta^l X_\alpha$ 迹独立。此计算对任意 $L^2$ 的右尾系数由稠密性成立。因为 $\Theta$ 保持右半链及其平移，$(I-C)\Theta^l C=0$。故极化后，$i\le j$ 时有精确等式
\[
 \begin{aligned}
 \langle (I-C)\Theta^i X,(I-C)\Theta^j X\rangle
 &=t^i\langle X,\Theta^{j-i}X\rangle,\\
 \langle C\Theta^i X,C\Theta^j X\rangle
 &=(1-t^i)\langle X,\Theta^{j-i}X\rangle .
 \end{aligned}
 \tag{25}
\]
将第二行的 $1-t^{\min(i,j)}$ 展成几何和。任意整数 $L\ge0$、$l\ge1$ 有
\[
 \boxed{\displaystyle
 \|C\Theta^L P_{a,l}X\|_2^2
 =(1-t^L)\|P_{a,l}X\|_2^2
 +\frac1{l^2}\sum_{u=1}^{l-1}(1-t)t^{L+u-1}
 (l-u)^2\|P_{a,l-u}X\|_2^2 .}
 \tag{26}
\]

对第一边长度 $l\le m_i$ 的第 $i$ 个后缀，各边允许在相应正向序列上平移 $0\le L_i\le l$、$0\le L_j\le m_j$（$j>i$）。记该平移后的平均为 $P_{[i,d]}^{L,l}$。由 (22)、(26)，
\[
 \|C P_{[i,d]}^{L,l}j_0\|_2\le C_1^d\sqrt K\,
 \sum_{j=i}^d\frac1{a_j\sqrt{M_{>j}}}
 =:E_i .
 \tag{27}
\]
详证如下。记 $Y=\prod_{j>i}(U_j^{L_j}P_{a_j,m_j})j_0$，$e=\|CY\|_2$，$X=(I-C)Y$。因平移可交换且酉，(22) 给
$\|P_{a_i,h} X\|_2^2\le 2K/(hM_{>i})+2e^2$ 对 $1\le h\le l$。代入 (26)，用 $1-t^{L_i}\le L_i(1-t)$ 和 $\sum_{u=1}^{l-1}(l-u)\le l^2/2$，对应 $K$ 的部分至多 $3(1-t)K/M_{>i}$。对应 $2e^2$ 的权重和至多一。最后加回 $CY$ 的贡献，得
\[
 \|C U_i^{L_i}P_{a_i,l}Y\|_2
 \le \frac{2\sqrt K}{a_i\sqrt{M_{>i}}}+(1+\sqrt2)e .
\]
末端 $Cj_0=0$，从后往前迭代可取 $C_1=3$。这里 $1-t\le 4/(3a_i^2)$。尤其在两级情形，首项为 $O(1/(a\sqrt n))$，用各个 $\theta_a^i$ 的范数分别相加会多付 $\sqrt m$。

### 不同次序的公共提升

对一个标签序列 $\mathcal I$ 用 $V_\mathcal I$ 表示按此顺序先后作用的单站乘积，故写成矩阵时最后一个标签在最左。对每个将要平均的前段 $W$，把 $\mathcal I$ 重排成 $\pi$，使 $W$ 在前、余下标签 $W'$ 在后。用 $\mathscr R_\pi$ 表示逐次换序的辅助酉矩阵，使
\[
 V_\pi=\mathscr R_\pi V_\mathcal I\mathscr R_\pi^\dagger,\qquad
 \iota_{\pi,x}(Z)=
 \iota_{\mathcal I,x}(\mathscr R_\pi^\dagger Z\mathscr R_\pi).
\]
因各门均为零快度，$V_{\mathrm{rev}\,\mathcal I}=V_\mathcal I^\dagger$，并且同一 $\mathscr R_\pi$ 实施反序列间的换序。确实每次相邻交换在倒序时仍交换同两因子，零快度的 $\mathbb R$ 自伴且逆矩阵是自身。用倒序中的相应交换依同一次序逐步作用即可。

将 (6) 中的 $F_m,G_m$ 在次序 $\pi$ 中构成，再分别用 $\mathscr R_\pi^\dagger(\cdot)\mathscr R_\pi$ 转回共同坐标，记为 $\widetilde F_W,\widetilde G_W$。在共同物理站 $1$ 及切口 $2$ 中有
\[
 \begin{aligned}
 (\operatorname{id}\otimes\iota_{\mathcal I,2})
 [V_\mathcal I^\dagger\widetilde F_W V_\mathcal I]
 &= C W j_0,\\
 (\operatorname{id}\otimes\iota_{\mathrm{rev}\,\mathcal I,2})
 [\widetilde G_W]&=C W' j_0 .
 \end{aligned}
 \tag{28}
\]
第一行在 $\pi$ 坐标中等于 $V_L^\dagger C(\boldsymbol\sigma,r_m)V_L$ 的像，正是只迹掉首站的变换后流。第二行在倒序坐标中使用 $V_R^\dagger$ 作前段的单站乘积，故只迹掉首站恰得 $V_R C(\boldsymbol\sigma,s_m)V_R^\dagger$ 的像。此处 $C(v,w)$ 是 (3) 的双线性式，$C Wj_0$ 中的 $C$ 是条件期望。各 $\theta$ 交换，故倒序的前段变换等于 $W'$。两种嵌入均为保迹等距，(28) 因而控制整个平均提升的点范数。

设一组切分使用非负权重 $p_W$，和为一。记 $D_{\mathcal I}(W')$ 为 $Q(V_R^\dagger)$ 在 $\pi$ 坐标下按原切口 $2$ 嵌入的结果。由 (5)、(6)、(28) 得
\[
 \boxed{\displaystyle
 \left\|\sum_W p_W\,[q(W)+\zeta^2 D_{\mathcal I}(W')]\right\|_k
 \le 2\left[
 \left\|C\sum_W p_W Wj_0\right\|_2+
 \left\|C\sum_W p_W W'j_0\right\|_2\right].}
 \tag{29}
\]
等式 (28) 的使用不要求不同的前段形成包含关系。这里固定的是整个有序序列，各切分点都可独立选择重排。若在序列最前加上固定标签串 $W_0$ 而将所有切分的前段改成 $W_0W$，使用只对原来各槽换序的选择，后段项变为 $W_0D_{\mathcal I}(W')$。这由嵌入的定义直接成立，未将后段解释为独立随机向量。

### 多级二分

固定后缀 $i,\ldots,d$，记
\[
 B_i(l)=C_2 P_{a_i,l}\prod_{j>i}P_{a_j,m_j}j_0,\qquad
 C_2=\mathbb E_{\ge2}.
\]
对 $2\le l\le m_i$ 分成 $L=\lfloor l/2\rfloor$ 与 $N=l-L$。第一次在标签数 $(N,m_{i+1},\ldots,m_d)$ 上作 (29)，各前段次数独立地均匀取 $0,\ldots,N-1$ 和 $0,\ldots,m_j-1$。对应的后段次数于是各在 $1,\ldots,N$ 和 $1,\ldots,m_j$ 上均匀。第二次在整个序列前加 $L$ 个 $a_i$ 标签，在每个前段前加上相同的 $L$ 个标签。两次右端都由 (27) 控制，因 $L\le N$。将第一次的平均施以 $U_i^L$，再从第二次减去它，(29) 的后段完全消去。因此
\[
 \left\| C_2 U_i^L P_{a_i,N}\prod_{j>i}P_{a_j,m_j}j_0
   - U_i^L B_i(N)\right\|_k\le8 E_i .
\]
由两块的平均权重，
\[
 \|B_i(l)\|_k\le
 \max\{\|B_i(L)\|_k,\|B_i(N)\|_k\}+8E_i .
\]
$\|B_i(1)\|_k$ 是下一后缀的全长尾范数，最后的空后缀为零。迭代所有层，得到 $\|C_2 Pj_0\|_k\le8\sum_i \lceil\log_2 m_i\rceil E_i$。再加首两站条件期望差的纤维范数，至多 $2\sqrt{K/M}$，从而 (23) 成立。
