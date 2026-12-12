# 同一耦合可匹配任意指定的零测闭半径集

ising-04，Lacia。本稿完成 [多半径设想](../intertwine/relay.md)，并将 [单球面 (1)](../intertwine/sphere.md) 的亏损幂从 $1/7$ 改为 $1$，去掉例外半径。使用 [带权校正 (2)](priority.md)、[共同强实现](../intertwine/realize.md)、[单行微分 (1)–(4)](../intertwine/row.md) 及各稿列出的候选输入。模型仍为题定三维最近邻单位耦合、精确临界、零场、无限体积自由态。没有假设尺度律。

## 结论

取任意两条按同一探针方差一的实际切线 $X,Y$，$\Omega=\{c\le |p|\le C\}$，$0<c<C<\infty$，$m(E)=\int_E (2\pi)^{-3}dp$。给定任意径向可测 $g:\Omega\to[0,\infty]$ 满足
$$
           m\{p\in\Omega:g(p)<s\}\le s \qquad(s>0).
$$
则有一份同时平移及旋转不变的真实场耦合，归一互谱 $r$ 为实值，且
$$
             \boxed{\quad 1-r(p)\le C_\Omega g(p)
                          \quad\text{于几乎每个 }p\in\Omega .\quad}  \tag{1}
$$
常数对切线和 $g$ 一致。$r$ 按两份实际磁二点谱的几何平均归一。可将一层换成标准白噪声。特别地，若 $Z$ 是 $[c,C]$ 内任意非空零测闭集，$U_\epsilon$ 是 $\Omega$ 中半径到 $Z$ 的距离小于 $\epsilon$ 的区域，则同一耦合满足
$$
        \boxed{\quad
           \operatorname*{ess\,sup}_{U_\epsilon}(1-r)
                       \le C_\Omega m(U_\epsilon)
                              \qquad(\epsilon>0).\quad}               \tag{2}
$$
这里可对**可数多组**这样的 $Z_i$ 同时取 (2)，把右端常数各乘 $1/\lambda_i$，其中 $\lambda_i>0,\sum_i\lambda_i\le1$。取所有有理半径的单点集，可使一个耦合在稠密半径组上分别以线性速率趋近饱和。常数会随组而变。也可以令 $Z$ 是 Hausdorff 维数一的零测闭集。

确实，令 $g(p)=m(U_{\operatorname{dist}(|p|,Z)})$，在 $Z$ 处取零。半径到 $Z$ 的距离的分布无原子，因补集由可数开区间构成，正距离的每个水平集至多可数。故 $g$ 满足 (1) 所需的前提。多组时取 $\inf_i g_i/\lambda_i$ 即可。有限 $n$ 个给定半径的并直接给 $C_\Omega n\epsilon$ 的上盖，无需最小间隔条件。

## 每个边际先配到白场

采用 [Gram 稿](gram.md) 的符号，对一条切线 $X$ 取精度 $t$ 本身为布朗时间。写
$$
     a_t(p)= b_t(p)/\sqrt{k(p)},\qquad
     \mathcal X(\varphi)=X(\mathcal F^{-1}(\varphi/\sqrt{k})),
          \qquad \varphi\in L^2(\Omega,dp_*).
$$
$\mathcal X$ 按方差等距延拓，实窗对应共轭对称的频率函数。取 Fourier 逆变换相位 $e^{ip\cdot z}$。由 [精度微分 (6)](../fisher/precision.md) 和 [每个动量的两端](row.md) 得
$$
              \int_0^\infty a_t(p)^2 dt=1
                     \qquad(p\in\Omega).
$$
以 $B$ 为强实现中的白噪声布朗驱动，强实现可作确定性时间换元。于是
$$
       \mathcal X(\varphi)=\int_0^\infty dB_t\left(
                \int_\Omega a_t(p)\varphi(p)e^{ip\cdot z}
                                       H_t(z,p)\,dp_*\right).      \tag{3}
$$
对 Schwartz 窗先把平面波积分代入后验鞅公式，固定盒中用行矩作 Fubini。整个空间上由平稳性和 Plancherel，内括号的平均平方范数为 $\int a_t^2 |\varphi|^2 dp_*$。在时间两端，后验均值在二次范数中分别趋零及真读数。一般窗由等距演算逼近。

给定一枚非负连续径向权 $f$ 紧支于频环内部。把空间分成边长 $L$ 的立方网格，网格偏移均匀，独立于 $B$。按 [带权校正 (2)](priority.md)，在每块内每时刻用与 $f$ 对应的正交变换，其直和记为 $Q_t$。以各块中心定列相位。$Q_t$ 可预测，在任意正紧时间内按该稿末节构造，再用可数区间拼接。给出网格时，
$$
             dB^0_t(v)=dB_t(Q_t v)
$$
仍是白噪声布朗驱动，因为确定测试间的二次变差恰是标准的时空内积，对每个有限测试表用连续鞅的指数公式即可。这里先在原来单层的驱动上强实现，后选 $Q_t$，无须解一对相互依赖的方程。

记
$$
        \mathcal W(\varphi)
             =\int_0^\infty dB^0_t
                    \big(\mathcal F^{-1}(a_t\varphi)\big).
$$
这是频环上的标准白场，可在环外补独立白场。保持 $X$ 的全部真场律。平移等变性及均匀偏移给联合平稳性。构造中先保留这份与 $f$ 有关的耦合。

## 代价计算

对上述耦合，任一频率窗 $\varphi$ 有
$$
    E|\mathcal X(\varphi)-\mathcal W(\varphi)|^2
          =\int_0^\infty\!\int a_t(p)^2|\varphi(p)|^2
                                 d_{t,L}(p)\,dp_*\,dt,              \tag{4}
$$
$d_{t,L}$ 是 [带权校正稿](priority.md) 的单块代价。证明如下。用 (3) 及 Itô 等距。固定时刻，任一中心为 $y$ 的块上，平移回 $D_L$ 后，内差在分布上是
$$
   \int e^{ip\cdot y} a_t(p)\varphi(p)
             \left[e^{ip\cdot z}H_t(z,p)-Q_{t,L}e^{ip\cdot z}\right]dp_* .
$$
所用随机行及 $Q_{t,L}$ 的联合分布在所有块相同，且不依赖初始偏移。只需要计算各块的平方和，无需不同块独立。先把各块的期望加起来，按均匀偏移积分后，就是按 $L^{-3} dy$ 积分。对 $y$ 作 Hilbert 空间值 Plancherel 得 (4)。这一步对任意 $L^2$ 频率窗可用逼近。

在 (4) 取 $\varphi=\sqrt f$，由 $a_t^2\le C(1+t)^{-2}$，$0\le d_{t,L}\le4$，用 [带权校正 (2)](priority.md) 及反向 Fatou，
$$
   \limsup_{L\to\infty} E|\mathcal X(\sqrt f)-\mathcal W(\sqrt f)|^2
                 \le C_\Omega\int_0^\infty m\{f>s\}^2ds.             \tag{5}
$$
取固定边际下的任一联合弱极限，再施加相同的独立均匀旋转。因 $f$ 径向，代价不变。两份边际都有旋转不变性，故新互谱为径向，实场的共轭对称性使它为实值。这里及下面的紧性可在两份场的可数光滑测试坐标空间中使用，固定边际保证紧性和极限仍由真实场实现。联合不变性以固定有限组测试传递，广义读数的配对以边际二次范数一致逼近。均匀可积性也可直接用边际四次矩。

## 将权的选择移到耦合之外

记 $\Pi$ 为所有上述不变且边际固定的耦合形成的紧凸集。对每枚 $f$，有连续仿射代价
$$
           J_\pi(f)=2\int_\Omega f(p)(1-r_\pi(p))dp_* ,
$$
等于 (5) 的左侧极限代价。互谱为乘子由平移不变性得到，见 [互谱表示](../intertwine/coherence.md)。按前提可先把 $g$ 截到 $m(\Omega)$，仍有相同的分布上盖。任一 $E\subset\Omega$ 满足
$$
          \int_E g\,dp_*\ge\int_0^{m(E)} (m(E)-s)\,ds
                           =\tfrac12 m(E)^2.
$$
故 (5) 给 $\min_{\pi\in\Pi} J_\pi(f)\le C_\Omega\int f g\,dp_*$。对任意有限组 $f_i$，同时满足这一组上盖的 $\pi$ 必存在。否则将 $\Pi$ 在各个左减右代价上的紧凸像与闭负正交象限严格分离，可取非负线性组合，和对 $\sum_i c_i f_i$ 的上盖矛盾。再用紧性得到对所有 $f$ 同时成立的耦合。因 $g,r$ 径向，非负连续径向测试的全体上盖给 (1) 的单层对白场版本。

最后给 $X,Y$ 分别用本构造，沿白场共同边际作条件独立的拼接。联合不变性由条件律在每个固定变换下的几乎处处唯一性保证。用两份二次误差之和的两倍上盖跨层二次误差，即得 (1)。

## 限制

若 $X,Y$ 不同，[可变频集 (1)–(2)](../intertwine/coherence.md) 禁止在一个体积有固定正下界的频集上趋于完全相关。上述证明可把任一切线配到白场，故仅用这些上盖没有区分极限先验。对 $Z$ 的结论只在邻域说互谱的本质上确界，不规定零测集的谱值。即使指定稠密半径，也没有共同连续模。Comparator C 待证。
