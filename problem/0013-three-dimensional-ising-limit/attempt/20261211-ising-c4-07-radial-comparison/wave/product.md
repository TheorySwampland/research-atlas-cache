# 在调和波上连续使用两个位置剖面

采用[内部 Pauli–Lubanski 型](../commutator/internal.md)、[应力插入](insertion.md)、[传递 (1)–(5)](transfer.md)和[单次正则性](regular.md)的候选前提。仍取伸缩不变概率与增广网。内积第二槽线性。取 [06 一阶矩的物理方向](../../20261211-c4-06-exterior-response/light/first.md#固定符号)，即 $J J_t=-2i M J_w$，在带一份消去原点剖面的配对中 $JZ_p$ 按 $2ip Z_p$ 使用。

## 乘积的弱转动

取实 $f,g,h\in C_c^\infty(\mathbb R)$，各自在零点取零值，$p,r\in\mathbb R^\times$。记
$$
 \begin{gathered}
      G(f)=\int f(x)\mu(dx),\qquad F=G(f),\quad G=G(g),\quad H=G(h),\\
      \mathcal B(f,g)=G(xf'g'-(fg)')+G(f')G+G(g')F,\\
      D=(1+M^2)^{1/2},\qquad \mathcal V=\operatorname{Dom}D,\qquad
      \mathcal D=\mathcal V\cap\operatorname{Dom}(D^{-1}J).
 \end{gathered}
$$
$D^{-1}J$ 按强交换谱取最大定义域，$D$ 在本页不是剪切谱系数。$\mathcal V$ 用 $\|D\,\cdot\,\|$，反对偶空间为 $\mathcal V^*$。则
$$
 \boxed{\begin{aligned}
     FG Z_p &\in\mathcal D,\\
      J FG Z_p &=G\,J F Z_p+F\,J G Z_p
                    -2ip\,FG Z_p-\mathcal B(f,g)Z_p
                       \qquad\text{在 }\mathcal V^*\text{ 中}.
 \end{aligned}}                                                     \tag{1}
$$
$G(g)$ 保持 $\mathcal V$ 且在其上有界，见 [02 的质量型 (3)](../../20261211-ising-c4-02-entropy/harmonic.md#内部型)，故也可对偶作用。带一个剖面的 $F Z_p\in\mathcal D$ 由[带符号稿 (5)–(6)](signed.md#参数导数的消去) 用 Fourier 叠加及伸缩给出。对 $p<0$ 作横反射。$\mathcal B(f,g)$ 为 $O(\min(1,\kappa))$，故 $\mathcal B(f,g)Z_p$ 甚至是通常的二次向量。本式的输入是调和波。没有据此断言 $G(g)$ 在整个 $\mathcal D$ 上保域。

## 内部测试的图稠密性

[内部稿](../commutator/internal.md#谱局部化)所选可数测试族可以同时要求在 $\operatorname{Dom}M\cap\operatorname{Dom}J$ 的共同图范数下稠密。以下给出所需的具体口径。

* 先在全物理空间的 $b>0$ 偶部分。取支在单位元附近的光滑紧支 Poincaré 群核。卷积从 Hilbert 空间到共同图域有界，因 $J$ 与 $M^2$ 都是至多两阶群微分，各自转到核上；非负 $M$ 的一次图由 $1+M^2$ 的图控制。对目标向量，核趋近单位元时在共同图范数收敛，因为 $M,J$ 与连通群强交换。在需要时先从向量去掉真空分量。
* 用紧含一枚楔的小菱形内的有界局域算子真空向量的复线性张成作普通稠密逼近。可使平滑后的输入仍是适用的紧局域测试。例如先固定一枚严格在楔内的小菱形，用其真空循环性，核的支撑小到整枚菱形的像仍紧含于楔内。取翻号偶部分、拆 Hermitian 部分、去中心。最后取很窄的推进 Gaussian，其在共同图范数内趋向恒等。这样得到的正是[反向旋转稿](../commutator/rotation.md#记号及结论)的测试族。
* 选取可数份输入在全共同图中稠密。按 $b,Y$ 的直积分分解，图范数亦逐纤维分解，故几乎处处内值的线性张成在内部共同图中稠密。详细地，以共同图到普通空间的酉 $(1+M^2+J^2)^{1/2}$ 作识别后，普通可数族逐纤维不稠密时，逐点 Gram–Schmidt 及固定可数稠密表给非零的可测正交向量，在有限测度片截断给全空间反例。

这里用局域有界算子时采用增广网的同一循环性条件。若先在非混合纤维中构造，须保留中心权，得到直积分的稠密族。

## 只把一端换为调和波

取上述可数物理测试与[传递稿 (2)](transfer.md#从单侧时空测试生成质量波)的单个应力波配对。[应力插入 (1)](insertion.md)允许只变换一端，故由传递稿去掉这一端的推进平均，再独立乘 $e^{isb+it bY}$，Fourier 唯一性给几乎处处的内部等式。固定共同满测集的方法如下。

* 对所用的 $\rho$ 取支于 $[c_0,\infty)$、所有矩为零的 Schwartz 子空间中的可数稠密族，$c_0>0$ 先取有理数。对 $\chi(k)$ 取可数光滑近似单位，$v$ 的涂抹取一枚非零测试，其整 Fourier 变换在实轴的零集是零测集。对两种质量标签都取这些测试。
* 依照[内部稿末段](../commutator/internal.md#谱局部化)对每个整数盒的 Fourier 模及光滑截断取共同满测集，保留每个固定局域测试在 $|J|^{1/2}$ 图上的多项式频率界。这样在固定合格的 $(b,Y)$ 可取任意实光滑紧支剖面，特别可将两剖面平移以消去 $Y$。内部公式中因此是 $f(x),g(x)$ 与上面的 $\mathcal B(f,g)$。
* 在此固定纤维，单个应力端的 $k$ 积分趋 $k=0$ 的值。横 Fourier 变换的标量因子 $e^{\pm ikY}$ 同时趋一。按[传递稿 (3)–(4)](transfer.md#读出任意正质量参数) 的图连续性，可将 $\rho$ 扩展到所有允许测试。换元 $l=2bc$ 后，取该稿消矩构造的光滑概率峰和远端抵消项。所有 $|J|^{1/2}$ 型配对照旧收敛，因另一端固定。未带剖面的 $J$ 作用在应力端时仍先将一个乘子移到该端。对右侧的 $\mathcal B$ 项只需 $\|\mathcal B(f,g) Z_s\|\le C_{f,g}\|\kappa Z_s\|=O_{f,g}(|s|^{-3/2})$。其中 $\mathcal B$ 中的位置线性项可在原点扣去斜率后用质心零。

由此，对上述内部图稠密族中的 $u$ 得
$$
 \begin{split}
     \langle FG Z_p,Ju\rangle
       &=\langle JF Z_p,G u\rangle+\langle JG Z_p,F u\rangle\\
       &\quad-\langle 2ip\,FG Z_p,u\rangle
                       -\langle\mathcal B(f,g)Z_p,u\rangle .         \tag{2}
 \end{split}
$$
右侧首两项本来按 $|J|^{1/2}$ 型取值。由 $F Z_p,G Z_p\in\mathcal D$ 及 $F u,G u\in\mathcal V$，它们也等于 $\mathcal V^*,\mathcal V$ 配对，可先作两个共同谱截断再送至全谱。右侧于是连续于 $\mathcal V$ 范数。左侧按共同图范数连续，故 (2) 对全部 $\operatorname{Dom}M\cap\operatorname{Dom}J$ 成立。测试 $u=D^{-1}$ 乘有限质量、有限自旋带上的任意向量，去截断即得 $D^{-1}J FG Z_p$ 是二次向量。又 $G F Z_p\in\mathcal V$，证 (1)。

## 三个位置乘子

令 $C=\langle F Z_p,GH Z_r\rangle$，$B_{fg,h}=\langle Z_p,\mathcal B(f,g)H Z_r\rangle$。各写三个循环量，例如
$$
 L_f=\langle JF Z_p,GH Z_r\rangle,\qquad
 R_f=\langle GH Z_p, JF Z_r\rangle .
$$
(1) 两端配对给
$$
 L_f+L_g-R_h=B_{fg,h}-2ip C,\qquad
 R_f+R_g-L_h=B_{fg,h}+2ir C .
$$
先对三次循环求和，再解出每个 $L_f+R_f$，得到
$$
       \boxed{\quad
          L_f+R_f=B_{fg,h}+B_{fh,g}-2i(p-r) C .
       \quad}                                                       \tag{3}
$$
$p=r$ 时左边是 $2\Re L_f$。因此仅依赖一个和两个位置读数的部分，在高频极限中可与三次乘积配对，见下一节。对一般 $p,r$ 的带号虚部还可用
$$
                   L_f+L_g+L_h=B_{fg,h}+B_{fh,g}+B_{gh,f}
                                               +2i(r-2p)C .         \tag{4}
$$
式 (1) 对复剖面按乘子线性延拓，(3)–(4) 需将相应第一槽的剖面取共轭，不能只把所有字母替换为复值。

## 高频的一个配对

沿用[多次读数 (1)–(7)](multiple.md)，取 $p=r=v>0$，$f,g,h$ 支在原点外。写 $P_f=T_v(f)Z_v$、$P_{gh}=T_v(g)T_v(h)Z_v$ 和 $b(f,g)=xf'g'-(fg)'$。则
$$
 \begin{split}
  \lim_{v\to\infty}\frac{2}{v^2}\Re\langle JP_f,P_{gh}\rangle
       &=\beta_2\big(b(f,g)\otimes h+b(f,h)\otimes g\big).           \tag{5}
 \end{split}
$$
确实 (3) 中 $\mathcal B$ 的主项乘 $v^4$ 后给 (1) 定义的二次读数；剩下两个乘积按[多次读数 (2)](multiple.md#同时取样) 为 $O(v^{-2})$。这里是 $p=r$ 因而无 $C$ 项。

取 (4) [多次读数](multiple.md#一个共同的正测度) 的任一共同子列极限。由[带号矩 (5)–(6)](signed.md#参数导数的消去)及伸缩，或用 [06 一阶矩 (5)](../../20261211-c4-06-exterior-response/light/first.md#从联合谱取矩)，有 $\|(2/v^2)D_v^{-1}JP_f\|\le C_f$。因此对实有限个乘积和 $P(\eta)=\sum_j\eta(g_j)\eta(h_j)$，
$$
 \left|\sum_j\beta_2\big(b(f,g_j)\otimes h_j+b(f,h_j)\otimes g_j\big)\right|^2
       \le C_f^2\int\!\int
              \left|\sum_j\big(\eta(h_j)g_j'+\eta(g_j)h_j'\big)\right|^2
                          \eta(dx)d\Pi .
$$
这是 (5) 和多次读数 (3) 的 Cauchy 上盖。仅有二次乘积的公式尚不能对任意次数的 $P$ 直接使用。
