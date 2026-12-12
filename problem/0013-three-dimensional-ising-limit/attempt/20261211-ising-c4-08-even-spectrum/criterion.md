# 截锥的单一系数为零当且仅当不变平均中的切线各自伸缩协变

本端 `ising-c4-08`。这是沿用上游候选输入的数学推导，未作独立全文复核。依赖[应力算子](operator.md)、[不变平均](average.md)、[标准实空间](net.md)、[三维截锥](parabola.md)、[单一余项](tail.md)、[实空间投影](screen.md) 与 [齐次波消去](defect.md)。

## 结论

任取实际切线族的伸缩不变概率 $\pi$。令 $A=\pi_{\rm c}\int b_X(1)d\pi(X)/6$，其中 $\pi_{\rm c}$ 是圆周率。$\Lambda=\sqrt h$ 取 [截锥 (2)](parabola.md) 的内部算子平方根，$q$ 取 [单一余项 (3)](tail.md)。则
$$
 \boxed{\quad q=0\quad\Longleftrightarrow\quad A=0
       \quad\Longleftrightarrow\quad
       \text{$\operatorname{supp}\pi$ 中每条实际切线各自有伸缩律}.\quad}       \tag{1}
$$
这里仅有单条切线内部的结论。不同支撑点的场律相等仍须另证。$A=0$ 时约定零标签对应 $q=0$。以下证 $q=0\Rightarrow A=0$。

## 将实波从楔送入截锥

反设 $A>0$。令 $L(f)\widehat\Omega$ 是平均真空谱中 $\ell=-\Theta_M/M^2$ 的质量波，$\Theta_M$ 为实时间应力迹，$f$ 为三维时空测试。它满足 $\Box L(f)\widehat\Omega=\widehat\Theta_M(f)\widehat\Omega$ 的分布式。这里没有定义 $L$ 在其他向量上的作用。它是 Lorentz 标量，真空谱测度为
$$
               A\,dM\,\frac{d^2\mathbf p}{(2\pi_{\rm c})^2 2p^0},
        \qquad p^0=\sqrt{M^2+|\mathbf p|^2}.                       \tag{2}
$$
令 $J$ 为对应归一等距嵌入。按[截锥稿](parabola.md)，它交织推进、$b,Y$ 与楔的模共轭。最后一项也可直接从 t13v 的楔反射公式读出，零时面复共轭加纵向反射给实标量的反射，$\Theta_M=-\operatorname{tr}T^E$ 在零时是实型，除以 $M^2$ 与楔反射对易。

$q=0$ 及[单一余项 (3)](tail.md) 给每个 $R>0$
$$
          \mathbf1_{(R^2,\infty)}(h) J
                       \mathbf1_{[0,R^2]}(h_0)=0 ,                 \tag{3}
$$
$h_0$ 为参考余弦变换的 Neumann 算子。下面用 [OpenAI 第 5 节 Localization transport](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/05-charges-cones.tex#L26-L110) 的分步投影。实际楔和参考楔的模共轭分别与 $h,h_0$ 的谱投影相容。前者由半侧模平移的反射关系 $J_W Q J_W=Q$ 和几何反射对 $b,Y$ 的作用得出。将两份谱变量截在同一点，在有界段分别向下和向上取阶梯值。在
$$
                e^{-ic b h}J e^{ic b h_0}
$$
的阶梯版本中，由 (3) 所有非零项都是 $E_i J P_j$ 后接 $e^{ic b(\lambda_j-\lambda_i)}$，其中 $\lambda_j\ge\lambda_i$。每个 $E_i J P_j$ 交织推进和楔模共轭，故把参考楔实空间送入实际楔实空间。非负的零向平移保持后者。先令阶梯趋细，再解除截断，两份酉分别强收敛。恢复共同的 $bY^2$ 项后，用截锥稿 (1)、(6)，得到
$$
            L(f)\widehat\Omega\in H(C_c)
                       \quad (\operatorname{supp} f\Subset C_c,\ f\ \text{实}). \tag{4}
$$
这用的是真实截锥，无需有界光线剖面的二阶矩识别。平移、空间旋转和时间反射给所有朝向及反向截锥。实时间反射在单面上是复共轭，保持实楔网及实标量波的几何变换，亦可直接对反向截锥重复论证。

## 极端配对有局部交换性

对有序的磁场乘积 $P=\prod_i\widehat\phi(f_i)$，只考虑两个配对
$$
        \langle L(\bar f)\widehat\Omega,P\widehat\Omega\rangle,\qquad
        \langle P^*\widehat\Omega,L(f)\widehat\Omega\rangle .
$$
可额外乘任意有界实中心权 $a(X)$。磁场能量界与 (2) 保证它们为温和分布，且有通常的有序谱条件。确实在相邻差变量处插入平移，$L$ 在极端只需平移其真空向量。波动方程作用在 $L$ 插槽上即得到 $\Theta_M$ 的相应配对。

若 $x$ 与所有 $y_i$ 类空且某个未来零方向有 $n\cdot x<\min_i n\cdot y_i$，放一张相应的零超平面在两者之间。在 $x$ 刚过去处选一锥顶，使所有 $y_i$ 仍与锥顶类空。取该顶点的未来锥在此平面之前的截锥，$x$ 在其内部。任一 $y_i$ 不可能在截锥点的未来，否则就在顶点未来，也不可能在其过去，由零坐标的严格次序。故所有 $y_i$ 在截锥的类空补内。以上选择可在每点的小邻域内共同使用。另一种严格次序用反向截锥。

由 (4)，上述两个配对相等。对有界磁场局域算子乘积，这是对 $H(C_c)$ 的生成向量逐个应用局域性，或用标准实空间的虚内积正交。应力真空波的局部有界逼近见 [operator (2)](operator.md)。对于非有界乘积，下一节说明如何同时在两端取闭包。于是 [齐次波引理](defect.md) 适用于配对差，给出只要 $x$ 与所有 $y_i$ 都类空，两者即相等，不再需要同一零超平面。每个有界实中心权均可独立放入这一推导。该量词用于下文拆回单纤维。

## 从磁多项式到有界算子

给出上一段两次转换的共同说明。在 t13v [实时间能量 (2)](../20261211-ising-kac-fold/modular/energy.md) 取 $\beta<\nu<1$，再取 $1<\sigma<1/\nu$。取时间上 Gevrey 阶 $\sigma$ 的实光滑紧支时空测试 $f$，即时间 $k$ 阶导数的所需空间半范数至多 $C^{k+1}(k!)^\sigma$。这样的测试在任一开集的紧支光滑测试中稠密，可用支在小球的 Gevrey 近似单位卷积，并留支撑余量。

用 $D$ 的单位能带 $P_i$，由单面乘法的能量估计，在实时间积分中提出 $e^{it(i-j)}$ 后分部积分 $k$ 次并优化 $k$，得
$$
       \|P_i\phi(f)P_j\|
               \le C(1+j)^\nu \exp[-c|i-j|^{1/\sigma}] .          \tag{5}
$$
对有限组固定窗，任意 $m$ 个相应因子作用在真空上的范数至多 $C^m(m!)^{\sigma\nu}$，还允许在末端加任意固定阶图范数而改变 $C$。确实，从真空带开始沿中间带求和，令 $L$ 为各步带差绝对值的和，所有多项式权至多 $(1+L)^{m\nu+k_0}$。用一半指数衰减的乘积上盖 $\exp(-c L^{1/\sigma}/2)$ 支付这些权，剩余一半对每一步的带差独立求和即得估计。常数在纤维上一致。

因此任意有限个指数酉及其逆序伴随乘积在真空上可同时按所有参数作绝对收敛的整级数展开。先对最右因子用解析向量幂级数，再逐项从右到左，绝对收敛保证换序。全系数的和由 $\sum_m C^m(\sum|z_i|)^m/(m!)^{1-\sigma\nu}$ 控制。于是有界算子配对等式可逐参数取导回到磁多项式，反向也能由各系数的等式得到全部指数酉乘积。普通光滑窗用分布连续性，指数酉可用共同核上的近似和强预解收敛，参见 t13v 的磁场生成式 (5)。

## 只用对楔的并得到圆盘实向量

令 $Q_s=\{(t,\mathbf x): |t|+|\mathbf x|<s\}$，$f$ 实且支在 $Q_{s/2}$。取
$$
       \mathcal B_X=\bigvee_{\bar Q_s\subset W}
                                  \mathcal W_X(W^{\rm opp}) .
$$
上式只需可数个楔。可先取 $Q_s$ 类空补的可数紧盒基，每枚紧含于所用某个对楔，再对有界生成元取可数逼近。具体地，任一对楔内的紧支窗可由其中的小盒分片，任一小盒若与闭菱形留出严格分隔线，可把该线及楔参数取有理近似。由磁场生成式得到对全部楔并的同一代数。

任意上述不同对楔内的指数酉乘积都可用上一段的极端等式，包括共用不同楔的任意有限个因子。取中心权后，逐纤维得
$$
              \Im\langle B\Omega_X,L_X(f)\Omega_X\rangle=0
                          \qquad (B=B^*\in\mathcal B_X)
$$
几乎处处成立。这里 $L_X(f)\Omega_X$ 是直积分向量的截面。先对共同可数表取满测集，再用有界强星逼近。$\Omega_X$ 对 $\mathcal B_X$ 循环分离，因它含小菱形，且与 $Q_{s/2}$ 的小菱形代数对易。由 Tomita 实空间对偶，即 $\overline{\mathcal B_{\rm sa}\Omega}^{\,\mathbb R}$ 的虚内积正交补为 $\overline{\mathcal B'_{\rm sa}\Omega}^{\,\mathbb R}$，以及楔对偶，
$$
          \mathcal B_X'=\bigcap_{\bar Q_s\subset W}\mathcal W_X(W)
                         \ \subset\ \mathcal A_X(Q_{2s}).
$$
故 $L_X(f)\Omega_X$ 落在 $Q_{2s}$ 的局域实空间。此处没有假定实空间的交等于代数交的实空间。极端等式须能同时对不同对楔中的因子作乘积，单独的楔定位并不够。

## 排除非零质量波

取实光滑概率窗 $f$ 支在 $Q_{1/2}$，$f_s(x)=s^{-3}f(x/s)$。令 $s$ 沿二幂下行。$L_X(f_s)\Omega_X$ 在几乎每个纤维均翻号偶，且与常数正交，因为谱只在 $M>0$，可先在远离零质量的谱带上用 $\Theta_M$ 的波包，再取极限。用[实空间投影 (5)](screen.md) 取内片半宽 $r=4s$，时间 $R=1$，按纤维平方积分，得某个 $p'>1$ 使
$$
          \|e^{-\widehat D} L(f_s)\widehat\Omega\|
             \le C s^{p'} \|L(f_s)\widehat\Omega\|
             = C s^{p'-1}\|L(f)\widehat\Omega\|\longrightarrow0 .
$$
末等号由 (2) 的齐次量纲。另一方面由 (2)，左边平方趋于
$$
       A\int_0^\infty\int_{\mathbb R^2}e^{-2\sqrt{M^2+|\mathbf p|^2}}
                    \frac{d^2\mathbf p\,dM}{(2\pi_{\rm c})^2\,2\sqrt{M^2+|\mathbf p|^2}}>0 .
$$
支配收敛用 $|\widehat f_s|\le1$；分母在三个变量的原点可积。矛盾，得 (1)。

**剩余问题。** 已将一枚不变平均的全支撑尺度律归约为 (3)，也即[一维稿 (4)](tail.md) 的次对数上盖。尚未证明该上盖。即使对每枚不变平均都成立，还须处理无不变概率质量的轨道部分和不同伸缩协变切线的选择。
