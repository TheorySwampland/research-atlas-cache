# 整个同能原子之外的四极矩响应

## 结论与范围

沿用 [旋转恒等式](rotation.md) 的记号。令 $W:\mathcal K=\mathcal F\otimes V\to\mathcal H_N$ 是任一有限维不可约正能超多重态的等距嵌入，$E>0$ 是它的能量，$P=\mathbf1_{\{E\}}(h_N)$ 取整个本征空间。记 $\|D\|_\tau^2=\tau(D^*D)$，其中 $\tau$ 总在输入 $\mathcal K$ 上归一化。设
\[
 G_{ij}=\operatorname{Tr}(X_iX_j),\qquad
 A_{ij}=G_{ij}-\tfrac19\delta_{ij}\operatorname{tr}G,\qquad
 \alpha^2=\sum_{i,j}A_{ij}^2.
\]

若 $\langle\alpha^2\rangle_W<\infty$，则
\[
 \boxed{\qquad E^2\sum_{i,j}\|(1-P)A_{ij}W\|_\tau^2
 \ \ge\ \frac{55\sqrt{63}}{288} .\qquad} \tag{1}
\]
仅假设 $A_{ij}W$ 有限范数。$P$ 可有其它简并，甚至可有无限重数。无需对其它多重态假设位置矩，也无需 $r^2W$ 有限范数。式 (1) 计算的响应包括其它本征值和连续谱，没有给出它在能量上的远近。

与 [旋转恒等式 (2)](rotation.md#二次矩常数) 的同多重态压缩下界相加，得到
\[
 E^2\langle\alpha^2\rangle_W\ \ge\
 \frac{77}{18}(4+c)+\frac{55\sqrt{63}}{288}. \tag{2}
\]
式 (2) 允许左边无限大。这里 $c$ 为 $V$ 上的旋转 Casimir。原题质量窗内，若二次矩有限，则至少有常数倍 $N^2$ 的四极矩平方响应位于同能原子以外。证明的关键是同能压缩具有固定的 Clifford 四级分量。两个压缩矩阵的交换子留下一个六级分量，原来的两个标量乘子却对易。

## 有限的同能列空间

写 $S=\mathbb C^{16}$ 为九维空间旋量表示，$U=\mathbb C^9$ 为矢量表示。两者使用实正交基复化给出的双线性型。记 $\gamma(z)=\sum_i z_i\gamma^i$，$\Gamma(v)=\sum_\alpha v_\alpha\Gamma_\alpha$。$\Gamma$ 是正能原子上除以 $q=\sqrt E$ 的超荷，$\mathcal F$ 是其 256 维不可约模。

在 $P\mathcal H_N$ 中取包含 $W\mathcal K$ 和所有 $PA_{ij}W\mathcal K$ 的有限维超荷与旋转共同不变空间 $\widetilde{\mathcal K}$。确实，这些像的和在旋转下闭合，再加上所有 $\Gamma$ 单项式的像即可。记它的嵌入为 $\widetilde W$。可写成 $\widetilde{\mathcal K}=\mathcal F\otimes\widetilde V$，使 $\widetilde W^*W=1\otimes I$，$I:V\to\widetilde V$ 为等距嵌入。两个空间上的 $\Gamma$ 使用同一标准模 $\mathcal F$，故对矩形列也可用交换子、反交换子和 [旋转恒等式 (6)](rotation.md#核心恒等式) 中的 $D_{ij}$。置
\[
 M_{ij}=\widetilde W^* A_{ij} W,\qquad M(z,z)=\sum_{i,j}z_i z_j M_{ij}.
\]

对任意互异 $i,j,k$，有
\[
 E D_{ij}(2M_{kk}-M_{ii}-M_{jj})
 =R_{ij}\otimes I+1\otimes IT_{ij}. \tag{3}
\]
此外，对复迷向量 $z\in U$（$z^tz=0$）及 $\gamma(z)v=0$ 有
\[
 [\Gamma(v),M(z,z)]=0 . \tag{4}
\]
式 (3) 是先前径向截断证明的矩形版本。对 $w=\chi(r/R)$，$[Q,w]B$ 在壳层一致有界，配对后趋零，$[Q,w]F$ 对输入的范数由 $C\|\alpha W\|_\tau/R$ 控制。式 (4) 用的是 $A(z,z)=\operatorname{Tr}(\sum z_iX_i)^2$，其与 $Q(v)$ 的交换子含 $\gamma(z)v$，故为零。同一截断下只有 $[Q(v),w]A(z,z)$ 的余项，也由 $C_{v,z}\|\alpha W\|_\tau/R$ 控制。这两步均只对输入使用矩。

## 迷向量施加的次数约束

采用下面的次数约定，以免预先排除不同宇称多重态之间的项。令 $\Gamma_*=\Gamma_1\cdots\Gamma_{16}$。将 $\operatorname{End}(\mathcal F)$ 按正交 Clifford 单项式分解，偶数 $k$ 用普通 $k$ 级，奇数 $k$ 用普通 $k$ 级右乘 $\Gamma_*$。奇数部分只是把普通次数 $k$ 换成 $16-k$，没有漏项。用 $\widehat u$ 表示 $u\in\Lambda^k S$ 的普通 Clifford 像，$\epsilon=k\bmod 2$。则
\[
 [\Gamma(v),\widehat u\Gamma_*^\epsilon]
   =2\widehat{\iota_v u}\Gamma_*^\epsilon,\qquad
 \{\Gamma(w),[\Gamma(v),\widehat u\Gamma_*^\epsilon]\}
   =4\widehat{\iota_w\iota_v u}\Gamma_*^\epsilon . \tag{5}
\]
所以 $D_{ij}$ 降两级，且在外代数上与任一收缩对易。式 (4) 的各级可以分开，因为 (5) 第一式在不同输入级上落入互异的普通次数。

固定 $\operatorname{Hom}(V,\widetilde V)$ 的任一矩阵元。第 $k$ 级给出线性映射
\[
 a:\operatorname{Sym}^2_0 U\longrightarrow\Lambda^k S,\qquad
 a(z\otimes z)\in\Lambda^k L_z,\qquad L_z=\ker\gamma(z)
 \quad(z\ne0,\ z^tz=0). \tag{6}
\]
这里 $\gamma(z)^2=0$，取 $z'$ 使 $2z^tz'=1$，用反对易式可知 $\ker\gamma(z)=\operatorname{im}\gamma(z)$。由对称性，$L_z=L_z^\perp$，维数为八。因此 (5) 的所有收缩为零正给出 (6)。

以下证明满足 (6) 的映射的三个性质。

* $k>4$ 时只能为零。
* $k=4$ 时组成一维空间，且均为旋转交织映射。
* $k=3$ 时全由上面四级映射收缩一个固定旋量得到。

取 $z_0=e_1+i e_2$，$u_0=z_0\otimes z_0$。将第一 Cartan 权规范为 $z_0$ 的权为 1。由 $(1+i\gamma^{12})v=0$ 可见 $L=L_{z_0}$ 是 $S$ 的 $+1/2$ 权空间。对 $g\in\operatorname{Spin}(9)$ 考虑有限矩阵系数函数
\[
 h(g)=g^{-1}a(g u_0)\in\Lambda^k L . \tag{7}
\]
轨道 $gu_0$ 张成 $\operatorname{Sym}^2_0 U$，故 $a\mapsto h$ 单射。对右平移 $h(g)\mapsto h(gb)$，$h$ 的第一权为 $2-k/2$。所有提高第一权的根算子都杀死 $h$，因为它们同时杀死 $u_0$ 和 $\Lambda^k L$。在 $B_4$ 的标准权坐标 $e_1,\ldots,e_4$ 中，这些根为 $e_1$ 及 $e_1\pm e_j$，$2\le j\le4$。

只需在有限维酉表示中使用最高权理论。先取短根 $e_1$ 的 $\mathfrak{sl}_2$，最高权非负给出 $k\le4$。当 $k=4$ 时，第一权为零。被所有提高第一权的根杀死且第一权固定的空间在其余七维旋转 $\operatorname{Spin}(7)$ 下不变。取该子群的任一最高权向量，便是全群最高权向量。全群主导权满足 $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$，因此这里只能有平凡表示，$h$ 恒定。故 $a$ 是交织映射，其值 $h(1)$ 属于 $(\Lambda^4 L)^{\operatorname{Spin}(7)}$。当 $k=3$ 时，同一论证给出首权 $1/2$，因其余坐标与首坐标同为半整数，惟一可能的最高权为 $(1/2,1/2,1/2,1/2)$，即 $S$。

这里给出所用的重数核对。余下 $\operatorname{Spin}(7)$ 在 $L$ 上保持非退化对称双线性型 $v^t\gamma^1 w$。$\gamma^3,\ldots,\gamma^9$ 保持 $L$，对该型反对称。它们在 $L$ 上的零至三级单项式共 $1+7+21+35=64$ 个，按 Hermitian 迹积正交。确实，任意两个不同单项式的迹积化为一至六级的迹，可由某一个伽马共轭反号。这给出
\[
 L\otimes L=1\oplus 7\oplus21\oplus35,\qquad
 \Lambda^2 L=7\oplus21.
\]
各项为七维矢量表示的外幂，前三个非零次数的外幂不可约且互不等价，这也可由行列式一的符号变换与带符号置换作用于外幂基看出。因而 $(L\otimes L\otimes\Lambda^2 L)^{\operatorname{Spin}(7)}$ 维数为二。其中由度量给出的配对 $g_{ac}g_{bd}-g_{ad}g_{bc}$ 在后三个指标上不全反对称，故 $(L\otimes\Lambda^3 L)^{\operatorname{Spin}(7)}$ 及其子空间 $(\Lambda^4 L)^{\operatorname{Spin}(7)}$ 的维数都至多为一。

对三级，(7) 的各标量分量都是 $S$ 的矩阵系数，右侧输入必须取在 $L$ 中。具体地，它们形如 $\ell(gp)$ 的有限和，$\ell\in S^*$，$p\in L$。这是对右平移表示在单位元取值所得的矩阵系数表达。又因 $h(gb)=b^{-1}h(g)$ 对 $b\in\operatorname{Spin}(7)$ 成立，其系数可在 $L\otimes\Lambda^3 L$ 上做子群平均。所以三级的总维数至多为 $\dim S^*=16$。

## 固定的四级分量

用 [旋转恒等式](rotation.md#二次矩常数) 的 $B_i=\sum_{j\ne i}(R_{ij}^2-1/2)$。其极化 $B$ 是非零的四级交织映射。具体写作
\[
 B(z,z)=\sum_j\left(\sum_i z_i R_{ij}\right)^2-4(z^tz)\mathbf1,\qquad R_{ii}=0 .
\]
因 $\sum_{i<j}R_{ij}^2=18$，它无迹。单位实方向的值均为 $B_1$ 的旋转，故纯四级。$B(z_0,z_0)$ 权为二，自动在 $\Lambda^4L$ 中。每个非零复迷向量均为 $z_0$ 旋转后的实倍数，因为其实部、虚部等长且正交。因此 $B$ 满足 (6)，验证了四级恰有一维。

由此，$M$ 的四级为 $B\otimes Z$。将 (3) 与 $R_{ij}$ 做归一化偏迹配对，正如 [旋转恒等式](rotation.md#二次矩常数) 末段，得
\[
 E\sum_i\tau_{\mathcal F}(B_iM_{ii})=14 I,\qquad
 \sum_i\tau_{\mathcal F}(B_i^2)=63,\qquad
 Z=\frac{2}{9E}I. \tag{8}
\]
再取 (3) 的二级，得到 $D_{ij}(2B_k-B_i-B_j)=9R_{ij}/2$。对任一 $v\in S$，映射 $\iota_v B$ 满足三级的 (6)，由 (5) 其同一组合在 $D_{ij}$ 下成为 $9\iota_vR_{ij}/2$。$R_{ij}$ 对应的二形式非退化，故 $v\mapsto\iota_v B$ 单射。这已给出 16 维，穷尽三级。因 (3) 右边没有一级，$M$ 的三级为零。

综上，在前述次数约定下，每个 $M_{ii}$ 只有零、一、二、四级。四级恰为 $2B_i\otimes I/(9E)$，进入相同的 $W$。这里一级是普通的十五级，专门保留了这种可能的交叉项。

## 六级交换子的检出

取 $C=[B_1,B_2]$，在 $\mathcal F$ 上令 $U_C$ 为 $C$ 的极分解部分等距，核上取零。它是 $C$ 的实系数奇多项式，因为 $C^*=-C$，可对 $-C^2$ 的有限谱插值逆平方根，在零取零。下文用到
\[
 \|U_C\|\le1,\qquad \tau_{\mathcal F}(U_C^* C)=\tau_{\mathcal F}|C|
      =\frac{5\sqrt{63}}{32}. \tag{9}
\]

先说明为何这个测试只检出所需分量。Clifford 反序是固定各 $\Gamma_\alpha$ 的复线性反自同构，在偶数普通 $k$ 级上乘 $(-1)^{k/2}$。反序固定 $B_i$，将 $C,U_C$ 反号。因此 $U_C$ 只有偶级且没有零级、四级。它也没有二级。事实上行列式一的九维对角符号变换均固定 $B_i$，故固定 $U_C$。普通二级为 $\Lambda^2 S$，由 $\gamma^{ij}$ 与 $\gamma^{ijk}$ 张成，分别按空间二形式和三形式变换，在对角符号变换下均无不变量。这里伽马的 $36+84=120$ 个矩阵恰为全部反对称矩阵的迹正交基。相同理由加上四级相乘所得八级在交换子中相消，说明 $C$ 本身为纯六级。

记 $M_i=M_{ii}$。由 (8)，$M_1^*M_2-M_2^*M_1$ 与 $U_C\otimes1_V$ 的配对只有两个四级相乘的贡献。零级、二级彼此相乘最多四级。任何一个普通十五级与偶级相乘均为奇级，两个普通十五级相乘至多二级。剩余的二级与四级混合项，由于四级只含嵌入 $I$，先将二级压回 $W$ 后得到 Hermitian 二级矩阵与固定 $B_i$ 的交换子。二级的交换作用保持四级，故也不贡献。于是
\[
 \tau\big((U_C^*\otimes1_V)(M_1^*M_2-M_2^*M_1)\big)
      =\frac{4}{81E^2}\tau_{\mathcal F}|C|. \tag{10}
\]

下面核对 (9)。采用标准分解
\[
 \mathcal F=\operatorname{Sym}^2_0 U\ \oplus\ \Lambda^3 U
 \oplus\ \{v\in U\otimes S:\sum_j\gamma^jv_j=0\}.
\]
可参见 [Hoppe、Lundholm 与 Trzetrzelewski，附录 A](https://arxiv.org/pdf/0809.5270)。也可由权直接验证。$S$ 的 16 个权为四个独立的 $\pm1/2$，取首坐标为正的八个作共轭权对的代表。在相应八个实旋转平面中，Clifford 模的权为
\[
 \frac14\sum_{s\in\{\pm1\}^3}\eta_s(1,s),\qquad\eta_s\in\{\pm1\}.
\]
取零个负号得到最高权 $(2,0,0,0)$，取一个负号得到主导代表 $(3/2,1/2,1/2,1/2)$。取两个负号，选相应的 $s$ 仅差一位，得到 $(1,1,1,0)$ 的主导代表。第三个权不属于前两个模，且首坐标为一的权中没有更大的主导权。三个最高权的维数依次为 $44,128,84$，由 $B_4$ 的 Weyl 维数公式即得，总和为 256。它们分别由无迹对称二阶张量、伽马无迹矢量旋量和三形式实现。

在无迹对称张量的对角子空间 $\{t\in\mathbb C^9:\sum_i t_i=0\}$，直接对平面旋转求二阶导数得到
\[
 B_i t=-2t+18t_i(e_i-\mathbf1/9)=(-2+16P_i)t ,
\]
其中 $P_i$ 是到 $e_i-\mathbf1/9$ 方向的正交投影。两个不同单位方向的内积是 $-1/8$。非对角子空间和三形式中的每个自然基向量各自张成其表示内一个单重的对角符号特征空间，故两者均无交换子贡献。

在伽马无迹矢量旋量中，定义
\[
 (D_i s)_l=\delta_{il}s-\tfrac19\gamma^l\gamma^i s,
 \qquad D_i^*v=v_i.
\]
此处 $D_i$ 只有一个下标。令 $F_{ij}=e_ie_j^t-e_je_i^t$。将 $R_{ij}=iF_{ij}\otimes1+1\otimes i\gamma^{ij}/2$ 平方并对 $j\ne i$ 求和，再减去 $4$，利用 $\sum_l\gamma^l v_l=0$，得到
\[
 (B_i v)_l=-v_l+9\delta_{il}v_i-\gamma^l\gamma^i v_i,\qquad
 B_i=-1+9D_iD_i^*=-1+8P_i .
\]
这里 $P_i$ 为到 $D_i S$ 的投影。$D_i^*D_i=8/9$，不同的 $i,j$ 满足 $D_i^*D_j=-\gamma^i\gamma^j/9$。因此两个归一化嵌入之间的 16 个重叠奇异值均为 $1/8$。

两个等秩投影的归一化嵌入若重叠奇异值为 $a\in(0,1)$，则在相应的二维平面内，交换子有两个奇异值 $a\sqrt{1-a^2}$。这是将第一条单位方向写作 $(1,0)$，第二条写作 $(a,\sqrt{1-a^2})$ 的直接计算，不同奇异向量对张成正交平面。故 $C$ 在对角子空间有两个奇异值 $16^2\sqrt{63}/64=4\sqrt{63}$，在矢量旋量中有 $32$ 个奇异值 $8^2\sqrt{63}/64=\sqrt{63}$。除以 256 后得到 (9)。

## 从交换子到能量响应

令 $Y_i=(1-P)A_{ii}W$。由于 $PA_{ii}W=\widetilde W M_i$，两个原始实标量乘子对易给出
\[
 M_1^*M_2-M_2^*M_1=Y_2^*Y_1-Y_1^*Y_2 .
\]
这里用的只是两个 $L^2$ 列之间的内积，无须将乘积再作用于 $W$。用 (9)、(10) 和 Cauchy 不等式，
\[
 \frac{5\sqrt{63}}{648E^2}
 \le 2\|Y_1\|_\tau\|Y_2\|_\tau
 \le \|Y_1\|_\tau^2+\|Y_2\|_\tau^2.
\]
由旋转对称性，九个对角列的平方范数相等。把无迹对角子空间扩展到全无迹对称子空间，与 [同能估计](rotation.md#二次矩常数) 一样再乘 $44/8$。总因子为 $(9/2)(44/8)$，即得 (1)。

## 剩余问题

式 (1) 强制一个在整层之外的响应，未断言其落在连续谱、与原本征值有量化距离或进入实际散射通道。特别地，若质量窗中存在一个点态，附近其它点态或连续谱都可能承载这个下界。这里没有排除这种可能，也没有构造原题所需的点态。
