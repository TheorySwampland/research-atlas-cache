# 可积的真实临界耦合构成热轴上的单值图

## 1　同一局部作用空间

取实际固定律 $Q$，磁维 $d$。用[低场压力](tracebalanceconvex.md)的磁偶、空间反演偶标量表，$1<k_a<3/2$，$p_a=3-k_a$。仅考虑[有限信息](entropyjumpdensity.md)和[精确作用](entropyjumpaction.md)的非固定实际切线，短距端和磁单位都取同一个 $Q$，并把 $Q$ 本身加入。称一条作用向量 $v$ 为实际的，如果它来自这样的切线 $X$，即在给定球面后的内球中作用为
$$
                   \sum_a v_a \mathcal O_a(\mathbf1_B),
              \qquad v_a=c_a/p_a .
$$
$Q$ 对应 $v=0$。由[重建 (2)](tracebalancegibbs.md)，$v$ 已决定 $X$。该表只需有一条非固定实际切线，最低热能量 $e=\lambda_1$ 就严格低于 $3/2$，由[短端选择](selection.md)的 $e+\gamma\le h<3/2$。其单重及基准磁平方投影用[径向稿固定端部分](radial.md)所引候选。取正向，以 t1 的热场 $\mathcal E_Q$ 为第一基元，未必为单位长度，相应改写第一坐标。$e_1$ 表这条耦合轴。

另用[热荷 (1)–(4)][charge]、t1 [单位和分离插入][in]、[短距平方 (1)–(3)][square]、[局部能量 (2)][density]、[整空间升温 (2)][hot]与[真实质量 (1)][mass]的全部候选前提。以下均为纸面候选。

**定理。** 对于任一上述 $X$，在共同磁样本上有常数 $a_X>0$，
$$
 \boxed{\quad
       \mathcal E_Q(f)-E_X\mathcal E_Q(f)=a_X\mathcal E_X(f),
       \qquad
       K_X(r e_1)\sim a_X^{-2} K_Q(r e_1)\quad(r\downarrow0).
       \quad}                                                       \tag{1}
$$
这里在位置公式中 $e_1$ 表第一坐标方向。特别 $K_X$ 在短距可积；这是推出的。于是
$$
    \boxed{\quad v,w\ \text{均实际},\quad v-w\in\mathbb R e_1
                                  \quad\Longrightarrow\quad v=w.\quad}    \tag{2}
$$
不仅仅从同一固定端出发的第一阶方向必须消热。在整个有限耦合空间，固定全部其余坐标后，至多一种热系数能给出本类实际临界模型。

## 2　从共同的局部随机变量识别热轴

写 $A_X(r)=\Lambda_X(X(\phi_{r,0})^2)$，$\phi$ 取同一个光滑正概率窗。$\Lambda_X$ 在固定局部一次范数上连续。远端比值定义与空间换元给
$$
       \frac{A_X(rs)}{A_X(r)}= A_{X_r}(s),
$$
这里右侧使用 $X_r(y)=r^d X(ry)$ 本身作为磁单位，热荷按该场的单位窗平方取一。若磁幅度再变，分子分母同时改变，右侧不变。可直接从同一原格热荷求比，先取固定的 $r,s$ 再送格距。$A$ 对磁律的连续性由[热荷 (2)][charge]的格列传递及对角化，或由有限远端比值的一致秩一余项得到。

固定律有 $K_Q(x)=k|x|^{-2e}$，$A_Q(r)=r^{e-2d}$。说明热场与上述基元的辨认。在 $Q$ 上将小磁平方先投出至固定分离球面，径向传递先减常数再除去磁平方和最低热传递系数，余项由谱隙趋零。基准平方取径向窗，最低态单重且投影非零，故分离预测就是该态的非零倍数。t1 的局部能量极限把同一预测积分成真实场。与[初级积分](entropyjumpaction.md)相等可以直接在二次范数验证。两场的分离二点及交叉二点由该球面预测相同，小立方边长 $l$ 时积分二次范数各至多 $C l^{3-e}$。按网格分开，近邻块的交叉贡献至多 $C l^{3-2e}\to0$，故没有额外接触场。

由 $X_r\to Q$，每个固定倍率的 $A_X$ 比趋于 $A_Q$ 的相应比。特别 $A_X(r)/A_Q(r)$ 和其倒数增长慢于任意负幂，由二倍迭代及紧倍率比较。对热二点也有
$$
           K_X(sr e_1)/K_X(r e_1)\longrightarrow s^{-2e}.
$$
这是[尺度关系第 1 节](scatterchange.md)中同一分离核的比，亦可直接用 t1 的分离插入。因 $2e<3$ 得 $K_X$ 局部可积，故可在 $X$ 上用 t1 局部能量定理。

对有界紧支 $f$，在共同磁坐标 $\varphi$ 上令
$$
      J_r(f)=\int f(z)
           \frac{\varphi(\phi_{r,z})^2-E_Q\varphi(\phi_{r,z})^2}{A_Q(r)}dz .
$$
按[短距平方 (3)][square]，$\|J_r(f)-\mathcal E_Q(f)\|_{2,Q}=O_f(r^\eta)$，某 $\eta>0$。确实中心距小于 $C r$ 的双积分用 $C r^{3-2e}$，其余用 $C r^\gamma |x-y|^{-2e-\gamma}$，缩小 $\gamma$ 即可。由[有限信息 (2)](entropyjumpdensity.md)的局部二次密度上盖，同一逼近在 $X$ 下的一次范数仍有幂速。因此取 $\int f=1$，由 $\Lambda_X$ 的局部一次连续性，
$$
          A_X(r)/A_Q(r)=\Lambda_X(J_r(f))
                 =\Lambda_X(\mathcal E_Q(f))+O_f(r^\eta).
$$
左侧严格正且不可能按正幂趋零，故极限 $a_X>0$。这一步同时排除了慢变的热单位漂移。现在在 $X$ 下重新中心化 $J_r$，由其精确表达式和 t1 两边的局部能量收敛，得 (1) 的场恒等式。

最后在半径 $r$ 的坐标下对两张互离非负小窗计算协方差。左边 $\mathcal E_Q$ 按 $r^{-e}$ 换元，$X_r$ 在固定球上密度趋一且有高阶矩，上述两窗极限为 $Q$ 的协方差。右边是 $a_X^2$ 乘 $r^{2e}K_X(r(x-y))$ 的相同窗积分。除以 $r^{2e}K_X(r e_1)$ 后，核在分离区趋于 $|x-y|^{-2e}$，由径向性和固定倍率比较可支配收敛。故 $r^{2e}K_X(r e_1)\to k/a_X^2$。

## 3　从较冷的耦合退回去

若 $w=v-t e_1$，$t>0$，相应两实际律为 $Y,X$（$Y$ 对应 $w$）。在 $X$ 上乘以
$\exp[-t\mathcal E_Q(\mathbf1_{B_L})]$ 再归一化。由 (1) 和 t1 [局部能量 (2)][density]，恰是 $X$ 的真实紧支体温度形变，合计热表 $-t a_X\mathbf1_{B_L}$。由[整空间升温][hot]，在 $L\to\infty$ 时局部趋于真实均匀升温律。该稿用方盒截断，球也成立，因为内接方盒趋于无穷且该稿 (3) 的误差只用共同内盒。由[真实质量 (1)][mass]，新律两枚固定大小磁窗的平移二点随间距指数衰减。

另一方面在每个球上，上述倾斜后的内核正是 $w$ 的内核。球面边际与 $Q$ 等价，由[重建 (2)](tracebalancegibbs.md)，任意固定内球的边际趋于 $Y$。但 $Y$ 是实际临界切线，非负非零磁窗二点有幂律下盖。矛盾。这只需从较冷一侧作一次真实减键，故 (2) 不用降温相的选相结论。

若把实际集合在非热坐标的投影记作 $D$，其热坐标为函数 $j$。由[作用 (5)](entropyjumpaction.md)还得
$$
        j((s^{3-k_a}v_a)_{a>1})=s^{3-e}j((v_a)_{a>1}).
$$
**未得出 $D=\{0\}$**。临界点的温度只能调一次并不排除剩余参数上存在整条临界轨道。[定量加强](scattertangent.md)在额外的长距热条件下给出所有割线的限制。

[charge]: ../../20261211-tangent-uniqueness/thermal/charge.md
[in]: ../../20261212-ising-cft-independent/input.md
[square]: ../../20261212-ising-cft-independent/square.md
[density]: ../../20261212-ising-cft-independent/density.md
[hot]: ../../20261212-ising-cft-independent/hot.md
[mass]: ../../20261212-ising-cft-independent/mass.md
