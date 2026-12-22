# 切线、格点估计与高斯报告

## 采用的结果

研究对象为[题面](../../../problem.md)的无限体积最近邻临界自由态。引用以下仓内推导作为输入，文中的推论均依赖相应引理的正确性。

* [基本尺度比较][scale]、[矩紧性与 Wick 上盖][moment]。记 $g_n=\sqrt{G(0,n e_1)}$，$n\ge1$；约定 $g_0=1$。
* [全尺度平方泡][bubble]和[滑动上幂界][upper]。有常数 $1/2<\alpha<\gamma<3/4$ 使 $1\le s\le R$ 时
  $$
           c(s/R)^\gamma\le g_R/g_s\le C(s/R)^\alpha .              \tag{1}
  $$
  还用[全正臂](../../20261211-tangent-uniqueness/core/wired.md) $m_s^+\le Cg_s$、[有号场的端面比较][posterior]及其引用的 [Ding–Song–Sun 不等式](https://arxiv.org/abs/2107.09243)。
* [观测错配下的屏蔽][mismatch]，用于单元替换。对数密度的局部正则性另证，二者分开使用。
* 取具备欧氏不变性和分离正则性的非零切线。这两项的证明不在本目录重复，参见[旋转推导][rotation]与[形式化项目的接口说明][lean]。本文中也可将两项明确作为假设。

## 固定网格序列

对发散的正实半径 $R$，写 $X_R(x)=\sigma_{\lfloor R x\rfloor}/g_{\lfloor R\rfloor}$，用格胞常值密度取积分。这与直接按格点对光滑测试求和的差在 $L^2$ 中趋零，由[统一半范数][moment]和格内一阶误差得到。对任一固定的非负非零 Schwartz 探针，此归一与按实际标准差归一的换算因子有正上下界。

以下沿同一序列令 $X_R$ 按场律与全部混合矩收敛到 $X$。若从另一归一的非零切线出发，再抽子列即可换算为正常数倍。事实上从紧性和任一探针方差的正下界，配合 Wick 四阶上界与 Paley–Zygmund，换算因子趋于无穷违反紧性，趋于零则全律为零。正常数倍保持尺度和共形协变。

要求切线具有尺度律 $c^\Delta X(c\,\cdot)\stackrel{\rm law}=X$。由[差分界](../fold/difference.md)、MMS 与固定倍率比较，格点二点核在远离零处沿子列局部一致收敛，取整误差趋零。原点附近由 $C|x|^{-2\gamma}$ 控制而无接触项。由矩收敛和欧氏不变性，极限在单位距离为一，故
$$
         K(x,y)=|x-y|^{-p},\qquad
         p=2\Delta,\qquad
         \lim_R g_{\lfloor uR\rfloor}/g_{\lfloor R\rfloor}=u^{-\Delta}
                       \quad(u>0).                                \tag{2}
$$
由 (1) 得 $1<p<3/2$。此处每个倍率用同一场序列的比值，无需沿全部格距的正则变化。

## 任意局部函数

内外两端的原格估计如下。令 $F$ 只读 $Q_s$，$H$ 只读 $Q_n^\circ$ 外的自旋，$n/s$ 充分大。始终取绝对一阶矩。
$$
 \frac{|\operatorname{Cov}(F,H)|}{E|F| E|H|}
 \ \lesssim\
 \begin{cases}
       g_n/g_s &\text{任意 $F$},\\
       (g_n/g_s)^2 &\text{$F$ 翻号偶},\\
       (s/n)\,g_n/g_s &\text{$F$ 关于过中心的一个坐标镜为奇},\\
       (s/n)\,(g_n/g_s)^2 &\text{以上两种对称性兼有}.
 \end{cases}                                                     \tag{3}
$$
各行分别见[一般图样][mix]、[偶图样][even]、[反射奇通道](../fold/vector.md)。由于可取任意外部事件，右端因子乘 $E|F|$ 同时上盖 $E[F\mid\mathrm{外部}]-EF$ 的绝对值，甚至可将外部按任意非负函数改权。这在处理任意有号外场时很重要。

在连续场上用 (2) 传递 (3)。先对有限组光滑紧支测试的有界连续函数使用原格不等式，所需奇偶性可通过有限群平均实施。格上镜面对准最近的站镜，偏移引起的测试误差由二阶半范数消失。再以柱函数稠密性和截断推广到开集资料的任意可积函数。若两个区域分别为半径 $r,l$ 的盒，相距 $d\gg\max(r,l)$，则两端因子可相乘。确实，先在原格各盒外加半径 $d/4$ 的分隔层。两层内区给定外部后条件独立，中心化条件均值各自按 (3) 控制，随后传极限。无需对连续场额外假设 Markov 性。加入分区独立且对称的白噪声后，把两端噪声分别积分即可保留 (3) 和两端版本。

在原格有另一项有用的绝对估计。任意有号背景场若在 $Q_n(x)$ 内为零，则
$$
 |E_h\sigma_x|\lesssim g_n,\qquad
 |E_h(\sigma_{x+e_i}-\sigma_{x-e_i})|\lesssim g_n/n .                \tag{4}
$$
第一式为全正臂，第二式在 (3) 取 $s=1$。两式也对任意给定的盒外记录成立。

## 有界域的观测

设 $D$ 有界，$a$ 为固定有界 Borel 函数，$g$ 在邻域内为双 Lipschitz 光滑坐标变换，令 $S(x)=a(x)X(gx)$，观测 $Y=W+S$。$W$ 为 $L^2(D)$ 上独立的标准实白噪声。测试按换元及 $L^2$ 延拓，由二点局部可积得到。以一个可数正交基实施，读数空间为可数实坐标的乘积。记 $\Gamma_D$ 为白噪声律。观测密度及混合插入有表示
$$
 \begin{aligned}
 P_D(y)&=\sum_{m\ge0}\frac1{m!} I_m(E S^{\otimes m})(y),\\
 P_D(y) M_n(y,z)
     &=\sum_{m\ge0}\frac1{m!} I_m(E[X(z_1)\cdots X(z_n) S^{\otimes m}])(y).
 \end{aligned}                                                      \tag{5}
$$
$I_m$ 是 $m$ 次 Wiener 积分，平方范数带 $m!$。$M_n$ 为给定报告后原信号在任意固定有界区域的条件矩密度。公式对有限网格是高斯平移公式。不同区域可以用不同的掩膜，计算某个读数域的边际时只用该域的信号。

说明 (5) 在场极限的意义。固定任一有界大盒 $V$ 容纳所有物理区域。有
$$
      \sup_R E\exp\!\left(t\int_V X_R X'_R\right)<\infty
                   \qquad (0<t<\infty),                            \tag{6}
$$
撇号为独立副本。可引用[双层估计][overlap]及全尺度泡界。也可直接对重叠的积分作条件期望分解，见下段。各固定阶矩核在有界域的 $L^2$ 中强收敛。事实上，先在各点沿各轴投影均互异的开集上取紧集。以任一坐标为时间，按时间排序，改变一个间隙一格。在间隙内取距离两组各至少 $cR$ 的两张站镜，其间仍留至少 $cR$ 格。将两组自旋乘积当作两张截面上的反射向量，变动项就是夹入 $T^l(T-1)$，$l\ge cR$，$T$ 为正的单格转移压缩。每个含 $j$ 枚自旋的向量由 Wick 上盖有范数 $O(g_R^j)$，因为其镜像并图中所有点分离。故归一矩的一格变化为 $O(1/R)$。移动一个点至多改变两个间隙。由矩收敛即有局部一致收敛。其余投影相等处是零测集。由 Wick 上盖，任一配对乘积在 $L^2$ 中有共同包络 $\prod_{ij} C|x_i-x_j|^{-2\gamma}$，因为 $4\gamma<3$。这证明强收敛。
为直接得到 (6)，令 $\zeta_i=\sigma_i\sigma'_i$。取 $s=1,2,4,\ldots$，以 $\zeta_i^{(s)}$ 表给定两份 $Q_s(i)$ 外自旋的条件均值。两份独立和全正臂上界给 $|\zeta_i^{(s)}|\le Cg_s^2$。把 $\zeta_i$ 望远镜展开至 $s\asymp R$，末项的归一和绝对有界。每个尺度按宽 $s$ 的格块合并 $\zeta_i^{(s)}-\zeta_i^{(2s)}$，首项同理。每块对归一重叠的贡献绝对值至多 $C_V s^3 g_s^2/(R^3g_R^2)$，允许有逐格有界权。将块染成固定种颜色，使同色的 $2s$ 邻域互不相邻。给定这些邻域并集以外的两份自旋，同色块独立且条件均值为零。Hoeffding 给出尺度 $s$ 同色和的次高斯参数
$$
             C_V(R/s)^{3/2} \frac{s^3 g_s^2}{R^3 g_R^2}
                      \lesssim_V (s/R)^{3/2-2\gamma} .
$$
参数可和，按参数比例用 Hölder 即得 (6)。这是[双层波动证明][vertical]的无固定边界情形。

由 (6) 的偶次展开，$\sum t^j\|E X_R^{\otimes j}\|_{L^2(V^j)}^2/j!$ 在每个 $t$ 一致有界。再取更大 $t$ 可支付 (5) 中的固定个插入、各坐标权及换元 Jacobian，得到 $L^2(\Gamma_D\times V^n)$ 的强收敛。第一行由所有有限维的特征函数确定为真密度；第二行按光滑测试积分后同样识别。高斯超压缩或对固定整数偶阶的 Wick 展开也给第一行在每个有限 $L^m(\Gamma_D)$ 中收敛。

$P_D$ 几乎处处严格正。一个直接理由是原格上相对独立标准布朗坐标作观测，令 $C_t,m_t$ 为报告为 $W_t$ 时的条件协方差矩阵和条件均值向量，坐标为各格胞上信号的单位方向。给定模型的漂移为站自旋乘确定系数，每站的平方确定。由高斯平移公式和 Itô 公式，
$$
         d m_t=C_t(dW_t-m_t\,dt),\qquad
         d\log P_t=m_t\cdot dW_t-\tfrac12|m_t|^2dt .               \tag{7}
$$
$P_t$ 为截至 $t$ 的似然。任意实场下 $C_t$ 正半定且由逐项 DSS 给 $\|C_t\|_{\rm HS}^2\le C_D$，常数可依固定权，这是二点核平方可积。因此 $E_\Gamma|m_t|^2\le |m_0|^2+C_Dt$，$m_0=0$。对数的负部均值一致有界，因 $E_\Gamma(\log P_1)^+\le1$。由 Fatou 得正性。对于 (5) 的比值，可同时取几乎处处收敛子列。这允许把实际的外报告替换为对相同白噪声绝对连续的另一份输入，而后验公式本身始终使用原先验。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[moment]: ../../20261211-critical-magnetic-path/paper/field.tex
[bubble]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[upper]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[even]: ../../20261211-tangent-uniqueness/fk/even.md
[posterior]: ../../20261211-tangent-uniqueness/box/posterior.md
[mismatch]: ../../20261211-tangent-uniqueness/box/mismatch.md
[overlap]: ../../20261211-tangent-uniqueness/core/selection.md
[vertical]: ../../20261211-tangent-uniqueness/harnack/antisymmetric.md
[rotation]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md
[lean]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/output/README.md
