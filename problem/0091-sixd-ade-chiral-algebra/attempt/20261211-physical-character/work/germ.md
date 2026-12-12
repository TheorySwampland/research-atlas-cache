# 根墙上的形式等距定理

**结论。** [最高 jet 归纳](compare.md)所需的全部无导数多项式一致性，可以由每个根超平面**自身**的一致性推出。无需假定[有限法向真空检验 (2)](tangent.md)。以下是一个关于 Heisenberg 代数非负模的代数论证。使用独立给出的全 ADE 中心荷，见[局域曲率检验](central.md)。不得反过来调用以所有墙的共同符号为前提的定标。

## 假设

令 $E$ 为实 Cartan，$\ell=\dim E$，$\mathcal H=\mathcal H(E)$ 为复化的真空 Heisenberg 代数，正交电流有二阶极点 $\delta_{ij}$。$p(a)$ 记将 Wick 表达式中含任意导数的项置零，$J$ 替为变量 $x$ 后的多项式。权 $h$ 上这正是长度 $h$ 的部分。取保权、保真空、保所有非负模的映射
$$
M:V\to\mathcal H,\qquad
N_\alpha:V\to\mathcal H(\alpha^\perp)\otimes U_{\alpha}\subset\mathcal H .
$$
取**每一个**正根 $\alpha$，或将简单墙映射正交共轭到其它墙。$U_\alpha$ 是法向 $J_n$ 的 Vir 真空子代数，$n=n_\alpha=\alpha/\sqrt2$，
$$
T_b=\tfrac12:J_n^2:+b\partial J_n,\qquad b^2=-2.
$$
不同墙可以取不同符号。只用以下数据。

* $pM(a)$ 对所有 $a$ 为 $W$ 不变量。对物理 Casimir $w_i$，$pM(w_i)=f_i$ 是齐次基本不变量。归一化 $w_2=T$ 为应力张量，写下标 $2$ 仅指次数二那个特定生成元。其中心荷为 $\ell+4h^\vee\dim\mathfrak g$。
* 对所有 $a$，有 $pM(a)|_{\alpha^\perp}=pN_\alpha(a)|_{\alpha^\perp}$。不要求任何法向变化的值。
* $pM((w_i)_{(2)}w_j)=0$。在物理问题中，能进入此多项式的只有半 BPS 标量。其 R 秩为 $d_i+d_j-3$，而三个对称无迹 R 张量的不变量只能两两缩并，秩和必须偶。五指标反对称张量不可能由三个对称张量填满，故确实为零。这个选择只用指定 Casimir 是半 BPS 标量。

则 $pM(a)=pN_\alpha(a)$ 对任意 $a$ 和任一 $\alpha$ 成立。这里不主张 $M=N_\alpha$。秩一已由[单独的秩一计算](wall.md)处理，以下可取 $\ell\ge2$。

## 1　在墙上平移电流

对固定 $\alpha$ 取一般 $y\in\alpha^\perp$，不在其它墙上，写 $N=N_\alpha$。$J\mapsto J+y1$ 给 Heisenberg 的不保权顶点自同构，记 $s_y$。它保电流奇异乘积和 Heisenberg 真空关系，逆为 $s_{-y}$。在直积 $\mathcal H\times\mathcal H$ 中考虑由
$$
(s_y M(a),s_y N(a)),\qquad a\in V
$$
生成的顶点子代数 $A$。用整个直积中各自的普通振子权。记 $A_{\ge j}$ 为两个分量的 $j$ 以下各级都为零的元素。下标 $[j]$ 取第 $j$ 级。

生成字母对非负模封闭。因此 $A$ 由它们的负模词作用于真空张成。将非负模依次向右交换，交换子为
$$
[X_{(m)},Y_{(n)}]=\sum_{j\ge0}\binom mj(X_{(j)}Y)_{(m+n-j)}
$$
且括号内仍为字母。按词长和逆序数归纳即可。由于 $p(X_{(-1)}Y)=p(X)p(Y)$，而更负的模的无导数部分为零，$A$ 中任一对的无导数多项式均在 $x\in\alpha^\perp$ 上一致，两者都对法向反射为偶。上述投影公式可直接由 Wick 收缩看出，任何收缩要对正规项有贡献便须再展开出导数。

于是两分量的零级和一级自动相同，一级均为切向电流。对 Casimir 字母减去共同常数，其一级为 $(df_i)_y\cdot J$，张满切向空间。此处用单墙一般点的商坐标为切向变量和法向平方，因稳定子恰是二元群，或直接用 Chevalley Jacobian 的简单零点。

## 2　临界二级和两种可能性

令 $t=(n,x)$。取依 $y$ 选定的常数 $\gamma_i$，使 $f=\sum_i\gamma_i f_i$ 满足
$$
df(y)=0,\qquad \partial_n^2 f(y)=1 .
$$
单墙商坐标保证存在唯一这样的行向量。求导时 $\gamma_i$ 固定不变。取相应字母线性组合减常数，得到 $C\in A_{\ge2}$。两个二级中的切向二次型相同，切向与法向的交叉项由反射消失。用上一节一级切向探针的正规乘积减去切向二次型。

还须排除二级中的切向 $\partial J$。在相减前，任一 Casimir 字母对 $C$ 取 $(2)$ 模并投到零级，其值为零，理由是第三项假设与切向一致性。输入权和必须为三，$C$ 无一级，而常数没有奇异乘积。故只能是 Casimir 一级对 $C$ 二级。此模恰提取切向 $\partial J$ 的系数，乘二倍梯度。梯度张满切向，故该部分为零。切向二次型的减法不改变这个结论。

仍记修正后的对为 $C$，则
$$
C_{[2]}=\left(T_\beta,\lambda T_b\right),\qquad
T_\beta=\tfrac12:J_n^2:+\beta\partial J_n .
\tag{1}
$$
其中 $\lambda$ 尚可为零。取 $C_{(3)}C$ 的共同零级，得到 $1-12\beta^2=25\lambda^2$。再取 $C_{(1)}C-2C$。它属于 $A_{\ge2}$，二级为 $(0,2\lambda(\lambda-1)T_b)$。与 $C$ 取 $(3)$ 模到零级，迫使 $\lambda^2(\lambda-1)=0$。因此
$$
(\lambda,\beta^2)\in\{(1,-2),(0,1/12)\}. \tag{2}
$$
仅用非退化性不够排除第二个可能，因为它在第一分量给中心荷零的向量。

## 3　用全部正根排除零荷可能

在全局未平移的 $M(w_i)$ 中，将次长的一导项记为 $G_i(x)\cdot\partial J$，$G_i$ 为 $d_i-2$ 次多项式行向量。令
$$
P_{ia}(x)=\partial_a f_i(x),\qquad \mathcal A(x)=P(x)^{-1}G(x).
$$
$\mathcal A$ 齐次次数 $-1$。Chevalley 行列式为全部正根线性式的非零常数倍，故只有各墙的至多一阶极点。$t=0$ 处 $P$ 的右核由 $n$ 张成。由上一节归一化 $\gamma^{\mathsf T}(\partial_n P)(y)n=1$，逆矩阵的极点系数为 $n\gamma^{\mathsf T}$。所以
$$
\operatorname*{Res}_{t=0}\mathcal A
=n\gamma^{\mathsf T}G(y)=\beta\,n n^{\mathsf T}.
$$
等号只用 $C$ 的一导项纯法向。$\beta$ 是墙上有理函数，又由 (2) 只取有限多个值，因此在每面墙上为常数 $\beta_\alpha$。同时减掉所有极点后得到负次数多项式，只能为零。故
$$
\mathcal A(x)=\sum_{\alpha>0}\frac{\beta_\alpha\,n_\alpha n_\alpha^{\mathsf T}}{(n_\alpha,x)}.
\tag{3}
$$

应力张量行的 $f_2$ 是非零不变二次型，由 $T_{(1)}T=2T$ 归一化为 $(x,x)/2$。写 $M(T)=:J\cdot J:/2+B\cdot\partial J$。由 $G=P\mathcal A$ 及 (3)，
$$
B=\sum_{\alpha>0}\beta_\alpha n_\alpha .
$$
令 $\varrho$ 为半正根和。由中心荷与 $12\|\varrho\|^2=h^\vee\dim\mathfrak g$，
$$
-\operatorname{Re}(B,B)=4\|\varrho\|^2
\le\|\operatorname{Im}B\|^2 .
$$
另一方面，取实单位向量 $e$ 沿 $\operatorname{Im}B$，用 (2) 得
$$
\|\operatorname{Im}B\|
\le\sum_{\alpha>0}|(\alpha,e)|
=2(\varrho,we)\le2\|\varrho\|,
$$
$w$ 把 $e$ 送到闭优势室。因此每一步均取等号。$we$ 平行于 $\varrho$，从而 $e$ 正则。每条根与 $e$ 的配对非零，故每个 $|\operatorname{Im}\beta_\alpha|=\sqrt2$。于是没有 $\lambda=0$ 的墙。对每面墙将 $N$ 的法向电流必要时反号，$pN$ 不变，(1) 就成为相同的 $T_\beta$。

## 4　逐个振子权比较

现在 $A$ 中有共同首项为所有切向 $J$ 的一级对，及共同首项为 $T_\beta$ 的二级对。归纳证明任意 $a\in A_{\ge p}$ 的 $p$ 级都相同。$p=0,1$ 已证。取任一上述探针对 $b$，首级 $q=1$ 或 $2$。$b_{(k)}a$ 的最低可能权为 $p+q-k-1$。若 $k\ge q$，它小于 $p$，且在这一权只有两个首项的模贡献。若该数负，相应模本来为零；否则用归纳。因此 $a$ 的两分量的 $p$ 级差被所有切向正 Heisenberg 模及所有法向正 Vir 模杀掉。

切向正模的共同核是纯法向 Fock 空间。法向 $c=25$ 的 Vir 真空子模不可约，商为权一简单 Verma 模，见[秩一引理](wall.md)。所以正权的共同最高向量若存在，在商中只能映到权一最高线；但权一唯一可能的提升为 $J_n$ 的倍数，$L_1J_n=-2\beta1\ne0$。故差为零。归纳完成。

共同首项空间恰是 $\mathcal H(\alpha^\perp)\otimes U_\alpha$。一边由第二分量的包含得到，另一边用一级、二级探针的负模词取首项。这一性质允许对 $A$ 的任一元素逐权减去探针的正规导数词。每一级只需有限次相减，得到**同一个**形式展开。我们不把权完成空间中的任意乘法都当作已定义的顶点运算，只在每步用有限词，并在下一节取无导数形式幂级数。

## 5　无导数部分的形式等距

以 $z$ 记 $x$ 的切向坐标。选一组上述一级探针，使共同首项为各 $z_j$；二级探针的共同无导数首项为 $t^2/2$。它们在两分量中的无导数部分各为 $\mathbb C[[z,s]]$ 的形式坐标，$s=t^2$。确切地，一级探针可以含 $s$ 一次项，但切向 Jacobian 是单位阵，二级探针没有切向一次项且 $s$ 系数为 $1/2$。由逐级正规词展开，任一对的两个无导数部分由同一个坐标变换 $\phi$ 联系。含导数的正规词投影为零，其余只作普通乘法。两分量沿 $s=0$ 一致，故 $\phi$ 在该面上是恒等，$\phi(s)=s U(z,s)$，$U(0,0)=1$。

对于任意两个 Heisenberg 态有恒等式
$$
p(X_{(1)}Y)=\nabla p(X)\cdot\nabla p(Y).
\tag{4}
$$
因为模掉所有导数后只有一次无导收缩能贡献二阶极点。$A$ 对该模封闭，故 $\phi$ 保持这个梯度配对。只需对选出的形式坐标两两检验，Leibniz 和连续性即给所有形式函数。将 $\phi$ 提升到 $t\mapsto t\sqrt{U(z,t^2)}$，根号取常数一。由 (4) 在 $t\ne0$ 的形式分式域内，提升的 Jacobian 正交，作为形式幂级数也正交。其在原点的线性项为单位阵。

任何这种形式欧氏等距都为恒等。设 $C_{ijk}=(\partial_i\partial_j\phi,\partial_k\phi)$，前两个指标对称，微分正交关系给后两个反对称。轮换即得 $C_{ijk}=0$。Jacobian 可逆，故全部二阶导为零，取原点值和一阶导即得结论。

这证明两分量的无导数多项式在 $y$ 的形式邻域一致，因此全局一致。对所有墙应用，得到[最高符号比较](compare.md)的条件 2，所用真空数据从未离开相应的墙。
