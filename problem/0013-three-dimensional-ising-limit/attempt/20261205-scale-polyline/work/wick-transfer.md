# 从两次真实调节取回原模型的四点

记 \(\mu\) 为有限图上的零场铁磁 Ising，四个原始正磁窗为 \(M_i\)。取 \(V=\frac14\sum_i\langle M_i^2\rangle_\mu\)，\(X_i=M_i/\sqrt V\)。以同一原格二点为协方差构造零均值高斯 \(\Gamma\)。令 \(W=\sum_{ij\mid k\ell}\langle X_iX_j\rangle_\mu\langle X_kX_\ell\rangle_\mu\)，则待证的归一化缺口为 \(K_X=W-\langle X_1X_2X_3X_4\rangle_\mu\)。对任意偶数个原格自旋带重标签的乘积，原矩非负且由同协方差高斯的 Wick 配对和上盖。此处只用有限图铁磁换源的矩不等式。[Aizenman–Duminil-Copin，式 (6.44)](https://arxiv.org/html/1912.07973v4#S6.SS3)

## 同一条路径的两个强度

每层在实际有效模型上选一个二次作用，拉回到原格后，其总和记作 \(B\)。先设 \(B\) 的微观单项式系数非负。取 \(Q_\epsilon=B+\tfrac12(\sum_i\epsilon_iX_i)^2\)，\(\epsilon_i=\pm1\)，定义 \(Z_\nu(g,\epsilon)=\langle e^{gQ_\epsilon}\rangle_\nu\)。这些是真正修改相互作用后的配分函数比。沿一个二次作用 \(Q\) 调节时，\(\partial_g\log Z_\mu=\langle Q\rangle_{\mu_g}\)，故也可以逐段积分修改模型的普通二点得到这些比值。有限样本试验直接估同一比值。

把 \(Z_\Gamma-Z_\mu\) 乘 \(\prod_i\epsilon_i\)，再对 16 种号取均值，记为 \(\Delta_B(g)\)。在正号高斯主控量收敛时，逐项展开。只有每个窗的标记号都出现奇数次的项保留。四个窗有非负系数，保留项的每个微观 Wick 缺口非负。二阶项的三组配对各给一份 \(K_X\)，故

\[
 \Delta_B(g)=3g^2K_X+\sum_{n\ge3}d_n(B)g^n,\qquad d_n(B)\ge0.
\]

给定 \(0<g_1<g_2\)，\(a=g_1/g_2\)，得到

\[
 L_B=\frac{\Delta_B(g_1)-a^3\Delta_B(g_2)}{3g_1^2(1-a)}
 \ \le K_X\ \le \frac{\Delta_B(g_1)}{3g_1^2}.
\]

三阶项消失。若 \(B\) 逐系数非负，每个 \(d_n(B)\) 至少为零背景的 \(d_n(0)\)，而 \(n\ge4\) 在 \(L_B\) 中的系数均为负。**在相同的两个物理强度下，加这种正背景只会把下界压低。** 它对证明的价值取决于调后的配分函数是否容易估计。数值试验把强度各自按训练极点定标，两组的物理强度稍有差别。[路径、数值、零背景对照](wick-path-note.md)

若 \(B\) 的微观二次系数有两种符号，可取二次式 \(B^\#\) 逐系数支配其绝对值，保留原二点。逐单项式取绝对值得 \(|d_n(B)|\le d_n(B^\#)\)，故用 \(\Delta_B(g_1)-a^3\Delta_{B^\#}(g_2)\) 作同一分子仍有下界。两强度及不同标记号须重放同一份冻结的选择。若要直接保留每个父块中正负的调键并控制总误差，另有[有符号逐尺度回传界](signed-scale.md)。

## 全部辅助模型都用铁磁二体键的版本

也可以在两对窗之间分别开闭 \(A=X_1X_2\) 和 \(C=X_3X_4\) 两组铁磁键，为每组取耦合 \(g\)。令 \(\Delta^{\rm pair}_B(g)\) 为高斯与原格的下列差

\[
 \big\langle e^{gB}(e^{gA}-1)(e^{gC}-1)\big\rangle_\Gamma-
 \big\langle e^{gB}(e^{gA}-1)(e^{gC}-1)\big\rangle_\mu .
\]

这只用分别打开两组、任一组或空组的四个配分函数比。若 \(B\) 是逐系数非负的二次式，它们全在零场铁磁模型内。展开后每项仍是非负系数乘 Wick 缺口，这次二阶首项恰为 \(g^2K_X\)。上式的双强度界把分母的 3 换成 1 即成立。高斯积分可在全正绝对主控式收敛的强度内使用。这一写法给出了可直接应用铁磁二点比较的四种真实模型。

## 自由小盒的整数证书

取开边界 \(4^3\)，四个既定光滑磁窗此时各支撑一个格点，故 \(V=1\)。令 \(\beta_0=\operatorname{atanh}(1/5)=\tfrac12\log(3/2)\)，一致边和不一致边可分别取整数权 3、2。按 \(4\times4\) 切片将全部 16 个四窗夹持配分函数算成整数。用两项带符号的正因子 \(1+u(X_1+\epsilon X_2)^2/2\) 与 \(1+u(X_3+\delta X_4)^2/2\)，再乘两个实际改变这四个标记自旋权重的正背景 \(1+uB_1,1+uB_2\)。其中 \(B_1=(\sum_i X_i)^2/32,\ B_2=((X_1+X_2)^2+(X_3+X_4)^2)/16\)。这是标记上的有限算术校准。全格逐层调节的测量另见上文。

将高斯与 Ising 的配分函数比之差按 \(\epsilon\delta\) 投影，再除以 \(u^2\)，得到 \(H(u)=K_X+c_1u+c_2u^2\)，其中 \(c_i\ge0\)。对 \(u_1=1/1000,u_2=1/500\)，所有量均可用有理数求。两次调节给出的原模型下界满足

\[
 K_X\ \ge\ \frac{u_2H(u_1)-u_1H(u_2)}{u_2-u_1}
 \ >\ \frac{17401}{100000000}.
\]

独立带符号切片转移得 \(K_X\simeq0.0001740354904\)。\(\tanh\beta<1/5\) 时，从固定点出发长 \(n\) 的自避路至多 \(6\cdot5^{n-1}\) 条，高温路展开给有限磁化率，故 \(\beta_0\le\beta_c(\mathbb Z^3)\)。零场负连通四点随任意铁磁边增大而单调，故同四个固定格点的上述有理下界也在精确临界温度的自由 \(4^3\) 盒及无限原格成立。这里的四个位置固定。随尺度分开的四窗需要新的估计。[整数权重和有理数](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/exact-free-wick.json) · [可复算的整数转移](../script/exact-free-wick.py) · [Camia–Jiang–Newman 修正证明，定理 1](https://arxiv.org/html/2611.09151v1)
