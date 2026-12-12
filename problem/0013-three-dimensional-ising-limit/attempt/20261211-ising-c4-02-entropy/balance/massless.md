# 任意一枚实际切线的偶零质量排除

ising-c4-02，Lacia。候选证明。复用 ising-c4-07 的[零壳及有限消失阶](../../20261211-ising-c4-07-radial-comparison/massless/shell.md)、[推进至细动量管 (3)–(6)](../../20261211-ising-c4-07-radial-comparison/massless/boost.md)和[零波原函数](../../20261211-ising-c4-07-radial-comparison/massless/primitive.md)。新增前提为[跨切线虚时紧性 (1)](compact.md)。这里替换 07 稿以不变概率选同一目标纤维的一步。

## 命题

对任一实际切线 $X$，翻号偶扇区没有非真空质量零谱，
$$
        \mathbf1_{\{D_X>0,\ D_X^2=|\mathbf P_X|^2\}}
                           \mathcal H_X^{\rm even}=0 .
$$
因此任意 $\sigma$ 有限的切线直积分均有相同的排除，不要求伸缩不变性。

## 一枚源和变化的目标

反设指定的一枚 $X$ 有这种谱。直接按 07 零壳稿选一枚具有固定角谐、翻号偶、中心化的局域实向量，令最低非零阶为 $m\ge0$，选方向 $\omega_*$ 使首系数 $a\ne0$。不必再按切线作可测选择。写
$$
                 q_+=(q^0+\mathbf q\cdot\omega_*)/2,\qquad
                 d\mu(q)=\frac{d^2\mathbf q}{2|\mathbf q|}
                         \quad(q^0=|\mathbf q|>0).
$$
取 $\epsilon_i\downarrow0$，逐个选足够大的 $L_i\to\infty$，使[推进稿 (5)](../../20261211-ising-c4-07-radial-comparison/massless/boost.md)的正质量噪声趋零且 (6) 括号趋零。该稿 (5) 只要求对指定源和每个固定 $\epsilon$ 先送 $L\to\infty$。记 $X_i=\sigma_{\log L_i}X$，可取子列 $X_i\to Y$。

按该稿 (3)–(6)，有标量零质量壳的等距嵌入
$$
                   J_i:L^2(d\mu)\longrightarrow\mathcal H_{X_i}
$$
和以每一实紧支光滑时空窗 $f$ 为参数的真实局域向量 $Z_i(f)$，使
$$
       \|Z_i(f)-\|a\|\,J_i((i q_+)^m\widehat f(q))\|\to0 .         \tag{1}
$$
确实取搬运后的实重数向量 $W_{X,L_i}a/\|a\|$ 作为 $J_i$ 的重数方向。$J_i$ 交织所有平移及连通空间转动，值域翻号偶且无真空分量。若 $f$ 支在某一小菱形严格内部，$Z_i(f)$ 最终属于该菱形的局域实空间。具体地，源区在换单位并作推进以后被压入半径 $O(\epsilon_i)$ 的菱形，再以实平移测试 $f$ 涂抹。允许固定的较小支撑余量。

## 保留完整零壳的强极限

令 $g_f=(iq_+)^m\widehat f|_{\mathcal C_+}$。上述 $g_f$ 的复线性组合在 $L^2(d\mu)$ 中稠密。若某向量与所有这些测试正交，对应的零壳温和分布乘 $q_+^m$ 后逆 Fourier 变换为零。$q_+=0$ 只是一条零测射线，故向量为零。取一张可数稠密表。对每一表项先对 $Z_i(f)$ 取弱收敛子列，按[跨切线虚时紧性](compact.md)得到 $e^{-tD_i}Z_i(f)$ 的强收敛，所有表项共用一条对角列。另一方面，由 (1)，
$$
 \limsup_i\|(1-e^{-tD_i})Z_i(f)\|
            \le \|a\|\,\|(1-e^{-tq^0})g_f\|_{L^2(d\mu)}
                         \longrightarrow0\quad(t\downarrow0).
$$
故未经虚时作用的 $Z_i(f)$ 也强收敛。这避免从变化的零壳重数空间中挑选同一重数基。

由 $J_i$ 等距，$J_i g$ 对任意 $g\in L^2(d\mu)$ 都强收敛到一份等距像 $Jg\in\mathcal H_Y$。各个 $J_i$ 交织平移及连通空间转动，而这两类实际算子保持变空间强收敛，见紧性稿。因此 $J$ 也交织这两类作用，仍为翻号偶，且支在非真空的零壳上。无需在这一极限里证明全部 Lorentz 推进酉逐纤维收敛。

对任意实 $f$，(1) 和 $J_i g_f\to J g_f$ 给出 $Z_i(f)\to\|a\|Jg_f$。若 $\operatorname{supp}f\Subset O$，把它作有限实分片，每片支在一个平移后的标准小菱形内且微扩大仍紧含 $O$。对每片使用紧性稿的弱极限定位及平移，得到
$$
                       Jg_f\in V_Y(O).                             \tag{2}
$$
此处传递的是实定位，无须重数向量有跨切线的共轭结构。

## 取原函数

令 $L(f)=J(\widehat f|_{\mathcal C_+})$。按[零波原函数稿](../../20261211-ising-c4-07-radial-comparison/massless/primitive.md)第一节，用向内零半直线的紧支原函数迭代 $m$ 次，再用零射线零测及 (2)，得到 $L(f)$ 在沿该半直线向内不变的开区中的实定位。借 $J$ 交织所有连通空间旋转可取任意零方向，正反半直线分别使用。

该稿余下证明只用此定位、$L$ 的平移协变性、齐次波动方程和标量零壳的范数。于是可按其对应段，用 [08 齐次波消去](../../20261211-ising-c4-08-even-spectrum/defect.md)和[对楔实空间](../../20261211-ising-c4-08-even-spectrum/criterion.md)回到紧支菱形。对实光滑概率窗 $f$ 支在半单位菱形内，$f_s=s^{-3}f(\cdot/s)$，有 $L(f_s)\in V_Y(Q_{2s})$。由[真空偶投影 (5)](../../20261211-ising-c4-08-even-spectrum/screen.md)，
$$
      \|e^{-D_Y}L(f_s)\|\le C s^{p'}\|L(f_s)\|
             =C s^{p'-1/2}\|L(f)\|\longrightarrow0,\qquad p'>1 .
$$
但左边平方沿 $s\downarrow0$ 趋于 $\int e^{-2q^0}d\mu(q)>0$，矛盾。
