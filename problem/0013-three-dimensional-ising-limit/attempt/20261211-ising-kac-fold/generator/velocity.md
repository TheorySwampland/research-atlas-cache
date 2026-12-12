# 单个磁插槽的伸缩修正及一个可闭导子

**条件定理。** 用[单环 (1)–(3)](annulus.md)、t13t 的[共面逐边式 (1)–(4)](../../20261211-conformal-locality/choice/magnetic/planar.md)与 t13s 的[单面重建](../../20261211-tangent-uniqueness/fk/single.md)。下文从尺度律推回逐槽等式的一步另用 t13t 的[共形提升](../../20261211-conformal-locality/ward/sum.md)。均在固定一条实际磁切线上。记 $S_n,D_{0j},K,g$ 如单环稿。令 $\xi$ 为其真面磁迹，$\pi$ 为其律。

## 伸缩修正

存在唯一的连续实线性映射 $V:\mathcal S(\mathbb R^2)\to L^2(\pi)$，满足对任意光滑紧支面窗和 $P=\prod_{i=1}^n\xi(\phi_i)$，
$$
 \boxed{\quad
 E[V(f)P]=\frac12\int f(x)
      \sum_{j=1}^n |x-x_j|^2 D_{0j}S_{n+1}(x,\mathbf x)
                       \prod_i\phi_i(x_i)\,d^2x\,d\mathbf x .
 \quad}                                                           \tag{1}
$$
允许 $\phi_i$ 重叠。$V$ 翻号奇，与平面上全部平移和正交变换相容。对支在任意半径 $s$ 圆盘内的有界窗，
$$
       \|V(f)\|_2\le C s^2 g(s)\|f\|_\infty,\qquad
       E[V(f)\xi(h)]=-\frac12\iint f(x)h(y) r K'(r)\,d^2x\,d^2y,
                   \quad r=|x-y|.                                 \tag{2}
$$
在共同坐标换元 $X_{[s]}=X(s\,\cdot)/g(s)$ 下，
$$
       V_{X_{[s]}}(f)=V_X(f_s)/g(s),\qquad f_s(y)=s^{-2}f(y/s).
$$
式 (2) 是与同尺度原始磁窗同阶的估计。这里还未断言 $V(f)$ 只读 $f$ 支撑内记录。

取非负光滑径向 $\chi$ 支于 $1\le |z|\le4$，在 $\mathbb R^2\setminus\{0\}$ 上 $\sum_{j\in\mathbb Z}\chi(z/2^j)=1$。令 $q(z)=|z|^2\chi(z)$。由[单环 (2)](annulus.md)，
$$
          V(f)=\sum_{d=2^j} V_d^q(f)
$$
在二次空间绝对收敛。确实 $d\le s$ 的每档用 $C d g(d)s\|f\|_\infty$，$d>s$ 用 $C g(d)s^2(d/s)^{\rho/2}\|f\|_\infty$。$\beta<1$ 和 $\alpha>\rho/2$ 分别给两个尾的几何和。小于 $s/L$ 的项合计至多 $C L^{-(1-\beta)}s^2g(s)\|f\|_\infty$，大于 $sL$ 的项合计至多 $C L^{-(\alpha-\rho/2)}s^2g(s)\|f\|_\infty$。

按[逐边上盖 (4)](../../20261211-conformal-locality/choice/magnetic/planar.md)，$r^2D_{0j}S_{n+1}$ 非负且至多 $C K(r)$ 乘剩余磁矩。面内可积、Wick 和支配收敛给 (1)，奇数总阶时为零。磁多项式稠密给唯一性及上述协变性。按同心二幂环分割 $f$，(2) 给 Schwartz 连续性，故 (1) 也对 Schwartz 窗成立。

## 补上修正后的伸缩

置 $Bf=-\operatorname{div}(xf)$，这对应 $f_{e^u}$ 在 $u=0$ 的导数。由 (1) 对每一槽求和，恰得
$$
   \sum_{j=1}^n E\left[
        \big(\xi(B\phi_j)+V(\phi_j)\big)\prod_{k\ne j}\xi(\phi_k)
                  \right]=0 .                                     \tag{3}
$$
每个无序点对在 (1) 中出现两次，各带 $1/2$，与[共面运动 (2)](../../20261211-conformal-locality/choice/magnetic/planar.md)的符号相消。此处 $V$ 是一枚实际 $L^2$ 随机变量，(3) 没有将真空应力乘法项本身视为平方可积。

在 $L^2(\pi;\mathbb C)$ 的磁指数线性张成上定义
$$
       \mathsf D e^{i\xi(f)}
          = i e^{i\xi(f)}\big(\xi(Bf)+V(f)\big),\qquad f\ \text{实}.
                                                                    \tag{4}
$$
$\mathsf D$ 良定义、稠密定义、反对称并可闭，是该代数上的实导子，指对共轭相容且遵守乘积律。确实 (3) 由指数矩及 Cauchy 给 $E\mathsf D e^{i\xi(f)}=0$。乘积求导给反对称性。任一表示为零的线性组合，其导数与全部指数正交，因而为零。总张性给稠密性及可闭性。由 $t\to0$ 的指数差商还得
$$
            \overline{\mathsf D}\xi(f)=\xi(Bf)+V(f).
$$
此处只用有界相因子乘固定二次向量的收敛。无需断言 $\mathsf D$ 本质反自伴、生成保律群或保局部子空间。特别地，t13t 的[切向伸缩](../../20261211-conformal-locality/choice/comparison/generator.md)是在正高度预测上定义的另一个算子，不能用 (4) 直接推出该算子可闭。

## 逐槽尺度判据

给定常数 $\lambda$。以下两项在所列前提下等价。

1. $V(f)=\lambda\,\xi(f)$ 对全部紧支光滑窗成立。
2. 体磁切线以维数 $\lambda$ 尺度协变。

首项给次项时，(3) 就是普通的尺度 Ward 式。作用在 $e^{u\lambda}(\phi_j)_{e^u}$ 上再沿 $u$ 积分，得到整张面律的尺度协变，单面重建将其传至体律。反向用已有尺度律的共形提升。在面法向 $n$ 上取特殊共形速度
$$
             v(z)=2(n\cdot z)z-|z|^2 n .
$$
对分离点构形，$\sum_i(v(z_i)\cdot\nabla_i+2\lambda n\cdot z_i)S=0$。先将所测槽 $0$ 的水平位置平移至原点，求该槽法向导数后才把所有点放回面上。因 $v(0)=0$、$Dv(0)=0$，所得式为
$$
             2\lambda S=\sum_{j\ne0}|z_j|^2 D_{0j}S.
$$
用 (1) 配任意面磁多项式得到首项。此论证的反向使用共形提升，未从普通尺度 Ward 式直接把各槽拆开。

## 只需很弱的局部性

在 (2) 的上盖下，若对每张圆盘 $U$ 和每枚 $f\in C_c^\infty(U)$ 有 $V(f)\in L^2(\xi_U)$，则 $V$ 必为磁场的某一正常数倍。甚至只需一枚质量一非负光滑概率窗 $\varphi$ 和一列 $h\downarrow0$，使
$$
     \inf_{Y\in L^2(\xi_{B_{Ch}})}
                \|V(\varphi_h)-Y\|_2=o(1)                           \tag{5}
$$
对某个固定 $C$ 成立。这里是绝对误差。证明可直接用 [03 单腿压缩 (5)](../../20261211-ising-c4-03-even-channel/plane/strong.md) 或[本端局部算子 (2)–(3)](../modular/local.md)。具体地，取 (5) 的条件期望作局部替身，保持翻号奇性并平移至中心 $x$。它的二次范数至多 $C'g(h)$。由单腿压缩 (5)，按任一固定光滑紧支密度 $f(x)$ 对这些平移积分，所得向量与 $a_h\xi(f)$ 相差 $o(1)$，$a_h$ 由一枚固定分离正磁窗定标，$|a_h|\le C''$。原替换误差乘 $\|f\|_1$ 后仍为 $o(1)$。另一边由 (2) 及线性连续性得该积分趋于 $V(f)$。沿 $a_h$ 的一条收敛子列便得所需结论，正常数由 (2) 及 $K'<0$ 保证。

所以在每条没有尺度律的实际切线上，对每枚上述窗和每个 $C<\infty$，(5) 左端在 $h\downarrow0$ 时下极限严格正。仅由 (2) 及单环尾部还得不到 (5)，因为 $g(h)$ 发散，且近处环带的通量可以依赖远处真面。
