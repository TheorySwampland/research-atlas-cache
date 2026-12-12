# 以异常检验无穿孔小圆的边界条件

**新归约。** 在下述四维局域低能假设内，平直小圆端点的两项连续异常已足以选择主嵌入，并排除任意附加的幺正四维 $\mathcal N=2$ 超共形局域扇区。证明不使用 W 代数中心荷或原题的指标。关键限定为几何 $SU(2)_R$ 的辨认和端点极限的类型。文末区分这些限定与代数计算。

## 文献实际使用的输入

* [Witten §5.1.5、§5.2.4 (5.21)–(5.23)](https://arxiv.org/html/1101.3216#S5.SS2.SSS4) 将单帽与 D4 终止在单 D6 上联系，得平直主 Nahm 极点。半 BPS 方程本身容许别的嵌入。A 型有直接的膜图像。[Gaiotto–Witten](https://arxiv.org/pdf/0807.3720#page=151) 的正交群对偶边界说明了 $D_n$ 的 $(2n-1,1)$。一般群 Neumann 对偶的讨论见 [0804.2902 §3.8](https://arxiv.org/pdf/0804.2902#page=67)。
* [Chacaltana–Distler–Tachikawa §1、§3](https://arxiv.org/html/1203.2930#S3) 在未扭 ADE 字典中明确把主极点与无穿孔等同。§1 的讨论涉及对纯极点边界的限定和逆向提升的假设。这里不引用其借助 W 代数的计算。[Assel–Schäfer-Nameki–Wong §3.2–§3.4](https://arxiv.org/pdf/1604.03606#page=21) 给出 A 型两帽、变半径 Nahm 方程、坐标变换及细圆柱极限；其主嵌入选择援引了先前物理字典。故[变半径方程](layer.md)本身有先例。
* 这些来源直接支持常用的无缺陷边界处方。仅由“无连续风味”推断主嵌入不成立，非主 distinguished 轨道也可能没有连续中心化子。以下给出更强的约束。

## 端点模型的范围

采用平直四个切向方向和径向小圆柱，中间尺度为 $a_{\rm flat}\ll y\ll L$，$L$ 是切向变化长度。所检验的边界模型允许下列数据。

1. 五维低能为极大杨–米尔斯，$g_5^2$ 与 $a_{\rm flat}$ 成正比。正规化前中性三重态允许半 BPS 齐次留数 $X_a=t_a/y$，包括零留数。由 $X'+B(X)=0$ 得 $[t_a,t_b]=\varepsilon_{abc}t_c$。由此得嵌入 $\rho$ 或零同态。几何 $SU(2)$ 在极点上以 $\rho$ 补偿规范转动。
2. 在有极点的分支取常规有限范数费米子域。零自旋方向允许 Dirichlet 或 Neumann 分解。在 $y\gg a_{\rm flat}$ 处，动量 $1/y$ 上的无量纲耦合为 $O(a_{\rm flat}/y)$。若端点还有局域无质量自由度，允许独立四维幺正 $\mathcal N=2$ SCFT，含自由极限或若干因子。几何 $SU(2)$ 在其上须是超共形 $SU(2)$，$U(1)$ 允许混入风味。后面另给不混入 $SU(2)$ 风味的检验。
3. 连续异常按局域场论匹配。两相同光滑帽可拼成光滑二球，测试时不开圆动量背景。需要计入所有匹配连续异常的自由度，尤其不能遗漏有异常的界面理论或自发破缺的 Wess–Zumino 项。拓扑因子另议。

## 六维一侧

用 $r_4=2r$ 使四维超荷有单位荷，$I$ 为 $SU(2)$ Cartan，双重态权为 $\pm1/2$。记
$$
A=\operatorname{Tr}r_4,\qquad B=\operatorname{Tr}r_4 I^2,\qquad
\mathcal C=\tfrac12 B-\tfrac1{24} A .
$$
这些是四维左 Weyl 费米子约定的异常，$A$ 与[指标荷](edge.md)中的 $A$ 无关。以下取每帽一半的总异常。六维 ADE 异常多项式见 [Ohmori–Shimizu–Tachikawa–Yonekura (2.11)–(2.16)](https://arxiv.org/pdf/1408.5572#page=11)、[Córdova–Dumitrescu–Yin (1.2)](https://arxiv.org/html/1505.03850#S1)。置 $l=\operatorname{rank}\mathfrak g,\ d=\dim\mathfrak g,\ h=h^\vee$，
$$
I_8=\frac{l}{48}\left[p_2(N)-p_2(T)+\tfrac14(p_1(T)-p_1(N))^2\right]
+\frac{hd}{24}p_2(N).
$$
取 $x=c_1(r_4)$，$u$ 为单位 $I$ 权的曲率根，$e=e(TS^2)$。行列式扭转及上述手征约定给
$$
p_1(N)=u^2+(2x-e)^2,\qquad p_2(N)=u^2(2x-e)^2.
$$
$\int_{S^2}e=2$，$p(T)$ 没有 $e$ 的一次项。取 $I_8$ 中 $e$ 的系数得每帽
$$
I_{6,*}=\frac l{24} x p_1(T_4)-\frac l6 x^3
-\left(\frac l8+\frac{hd}6\right)xu^2 .
$$
比较 $-A x p_1(T_4)/24+B xu^2/2$，有
$$
A_*=-l,\qquad B_*=-hd/3-l/4 .
\tag{1}
$$
这里未对带边流形单独指定局域异常的正则化。相同双帽测试直接固定总量，反向分配两个端点的五维局域反项不改变总量。在中间平直圆柱未开 KK 背景时，完整未破缺的 $\operatorname{Spin}(5)_R$ 没有线性或三次对称不变式，不能单独写出以指定 $r_4$ 为线性因子的体 Chern–Simons 接触项。在保留完整轻规范多重态时，不能再加一次在整段穿过 $X=0$ 都不光滑的张量支 Wess–Zumino 表达式来计算同一费米子异常。

## 五维一侧

设 $\mathfrak g_\mathbb C=\bigoplus_j m_j V_j$，$j$ 可半整。取 $x_\rho=\rho(t_3)$ 为实权规范的优势元，$[x_\rho,e_\rho]=e_\rho$。先计算 $j>0$。把相同两帽置于区间两端，在保留对角 $SU(2)$ 与 $r_4$ 的测试构型上取 $X_a=f(y)t_a$，$f\sim1/y$ 和 $f\sim-1/(L-y)$。测试异常无需这个插值是一个 BPS 真空。

五维 gaugino 的两个四维左手分量有 $r_4=\mp1$。一维算子互为形式伴随，取负荷分量为 $\partial_y-f\,\sigma\cdot L_j$。符号由 $X_a$ 的平直 Nahm 投影固定。具体取欧氏 Clifford 归一化 $\{\Gamma_i,\Gamma_j\}=2\delta_{ij}$，$C_0=\Gamma_{y123}$，循环指标有 $\Gamma_{yi}\Gamma_{yj}=C_0\Gamma_{yk}$。以此定向，$X_i'+[X_j,X_k]=0$ 给 $C_0\varepsilon=-\varepsilon$。$\Gamma_{\mu\nu}\varepsilon$ 在负支，$\Gamma_{\mu i}\varepsilon$ 在正支。令 $L_i=i\,\mathrm{ad}(t_i)$，$S_i=i C_0\Gamma_{yi}/2$，则径向 Dirac 算子为 $\partial_y-2C_0 f S\cdot L$，正支左手超费米子荷为 $-1$，与上述选择一致。在 $V_j\otimes V_{1/2}$ 上，$\sigma\cdot L_j$ 对 $V_{j+1/2}$ 取 $j$，对 $V_{j-1/2}$ 取 $-j-1$。等价的符号校验是 $X$ 的 $J=j+1$ 正规支为 $y^j$，由负 $r_4$ 的左手超荷配入 $V_{j+1/2}$。零模指数函数 $\exp(\lambda\int f\,dy)$ 在两端都是距离的 $\lambda$ 次幂。故在两端同时正规者恰有一份负荷 $V_{j+1/2}$ 和一份正荷 $V_{j-1/2}$。$j=1/2$ 时被排除的 $y^{-1/2}$ 仍对数不积。非零本征值成矢量对。$j=0$ 的 Dirichlet 选择只保留负荷双重态，Neumann 改为正荷双重态。这也可由后者的四维矢量多重态中 gaugino 为正荷校准。

按两个帽平均，每份 $V_j$ 的 Dirichlet 基准为
$$
A_j=-1,\qquad B_j=
\tfrac12\left(\operatorname{tr}_{j-1/2}I^2-\operatorname{tr}_{j+1/2}I^2\right)
=-(j+1/2)^2.
$$
用 $\operatorname{tr}_{J}I^2=J(J+1)(2J+1)/3$，空表示贡献为零。每个改成 Neumann 的零自旋方向增加 $(2,1/2)$，故增加 $\mathcal C$ 恰 $1/6$。更一般地，在零自旋等维的两手征间作保持对称性的正交分解不降低这个基准。

记 $n=\sum m_j$，$\mathfrak g_0$ 为 $x_\rho$ 的零权空间，$\varrho$ 为 Weyl 向量。整数 $j$ 时 $\sum_{m=-j}^j|m|=j(j+1)$，半奇数时此和为 $(j+1/2)^2$。所以
$$
A_\rho=-n,\qquad B_\rho=-4(\varrho,x_\rho)-\tfrac14\dim\mathfrak g_0 .
$$
主嵌入有 $x_\rho=\varrho^\vee=\varrho$，$n=\dim\mathfrak g_0=l$，由 Freudenthal–de Vries 公式 $12(\varrho,\varrho)=hd$ 恰得 (1)。一般 $n=\dim\mathfrak g^{e_\rho}\ge l$。若 $\Phi^+_0=\{\alpha>0:\alpha(x_\rho)=0\}$，则
$$
B_\rho-B_*=
2\sum_{\alpha>0}\big(\operatorname{ht}\alpha-\alpha(x_\rho)\big)
-\tfrac12|\Phi_0^+|.
$$
加权 Dynkin 图使简单根上的 $x_\rho$ 取值为 $0,1/2,1$，各差非负。每个零根至少给 $2-1/2$，任一标号不是一时已严格。故
$$
\mathcal C_\rho-\mathcal C_*
=\tfrac12(B_\rho-B_*)+(n-l)/24\ge0
$$
且等号只可能为主嵌入。无需逐型分类 distinguished 轨道。

## 额外四维局域扇区

标准四维 $\mathcal N=2$ 超共形归一化给
$$
A_{\rm sc}=48(a-c),\qquad B_{\rm sc}=4a-2c,\qquad
\mathcal C_{\rm sc}=c .
$$
见 [Shapere–Tachikawa (2.12)](https://arxiv.org/pdf/0804.1957#page=6)。若 $r_4$ 混入保超荷的普通风味，$\operatorname{Tr}F_{\rm flavor}=\operatorname{Tr}F_{\rm flavor} I_{\rm sc}^2=0$，参见 [Kuzenko–Theisen §3.3 (3.34)](https://arxiv.org/pdf/hep-th/9907107#page=18) 的两个超流多重态与一个风味流多重态的消失。任何非平凡幺正局域 SCFT 有 $c>0$，因为应力张量两点函数非退化。在上述端点模型下异常匹配变成
$$
0=(\mathcal C_\rho-\mathcal C_*)+\tfrac16\dim H+\sum_b c_b,
\tag{2}
$$
$H$ 为取 Neumann 的残余规范群。各项非负，故只能是纯主极点、无连续残余规范群且无额外四维局域 SCFT。两帽取相同局部物理即可，不需假设有限长区间真空仍保有全部对称性。

## 几何 R 的限制

若 $I=I_{\rm sc}+T$ 还混入一个风味 $SU(2)$，直接使用 (2) 会出错。例如四维 $\mathcal N=4$ 看作 $\mathcal N=2$ 时把两个 $SU(2)$ 取对角，就可出现净异常为零。需要另一条信息。在[锥背景](cone.md)上同时保存按几何 $SU(2)$ 变换的两个超荷 $q^a$ 及其径向伴随。反对易子 $\{q^1,(q^2)^\dagger\}$ 没有切向等距项，含非零的几何 R 升算符。此处有两项有用的控制。

* 对极点的规范补偿，超代数闭合中来自标量的规范参数形如 $v^a(y)X_a$。在平直半 BPS 端面，三重态双线性 $v^a$ 在边界消失，第一项为 $O(y/L)$，$L$ 是切向曲率半径。与 $1/y$ 的留数相乘给出 $\rho$ 的转动，正则项没有有限残余转动。对在中心化子内另给的非平凡转动，必须解释其独立来源，不能当成由极点产生。
* 对额外解耦的四维 SCFT，若完整双重态代数与伴随传到其低能极限，且其源由通常四维刚性超引力与风味背景提供，$SU(2)$ 的混入可排除。几何 $SU(2)$ 是纯内禀对称，故风味背景的曲率、标量及其协变导数在 $T$ 的中心化子中。辅助场 $Y_{ij}$ 能以 $3\otimes3$ 锁定两个 $SU(2)$，但 [四维向量多重态变分 (D.3)](https://arxiv.org/pdf/1010.2150#page=22) 投影到非平凡 $T$ 表示后只剩 $Y_{ij}\varepsilon^j$，双重态全保要求它为零。中心化子背景不能产生风味升算符。于是超荷交叉项只能依照超共形 R 闭合，必须 $T=0$。

局域的一阶版本如下。假设额外因子在 $a_{\rm flat}\ll \ell\ll L$ 有平滑的 $1/L$ 展开。风味生成元若出现在交叉项，首项须为 $O(1/L)$。将此阶的 Noether 关系投影至相应的 $\widehat{\mathcal B}_1$ 风味多重态。平直超荷保持超共形多重态，Killing 旋量导数乘超流在应力多重态。由 [Córdova–Dumitrescu–Intriligator (5.91)](https://arxiv.org/pdf/1612.00809#page=125)，在该风味多重态中维三的初级只有 R 单态的流和两个标量，不容许非平凡 $T$ 分量作对角单态源。矩映射的导数可以锁定，但此阶局部系数恒定，故是全导数。剩下的超荷修正若非零，须在平直理论单独守恒。维数要求它是维 $5/2$ 的流多重态旋量的空间积分。反射正性下这种积分的两点函数每单位空间体积正比于 $\int d^3x\,t/(t^2+|x|^2)^3\propto t^{-2}$，不守恒。由此排除同一阶的风味交叉项。这个论证用到局部展开和超荷的连续极限，不能脱离这些条件。

## 还要核实什么

(2) 是一个带物理适用范围的排除论证。平直小圆柱中可能的端点动力学为何可分解成所列模型，必须由低能物理保证。五维边界规范场取规范归一化后维 $3/2$，耦合四维守恒流给维 $9/2$，故普通边界规范耦合在红外消失。正则 Maxwell 数据 $F_{y\mu},F_{\mu\nu}$ 维 $5/2$，在独立四维幺正 CFT 中没有同维的守恒向量或闭二形式可充当源。这个检查支持上述分解，尚不能单凭异常排除非标准非局域极限、额外无穷喉、超荷极限失效或特殊强耦合边界条件。

普通有限幺正四维拓扑因子在 $S^3$ 上的态由局域拓扑算符给出。有限维交换正星代数分解为 $\mathbb C^m$，奇自反对易为零的算符由正性消失，连通对称只能平凡作用。若只额外乘上这样的独立因子，最低层级数首系数为 $m$，由[最低层判据的证明](edge.md)和物理真空唯一性得 $m=1$。本题无须据此断言其它流形上的整个拓扑理论可逆。

## 圆荷的独立检验

[固定形状族](fixed-ball.md)上，真实光滑端面处的法丛连接和 $r$ 连接沿 Hopf 方向均为 $-(k-1)\eta$。因此若有额外四维端点因子带 $F=h_3+r$，它可能感受到强的切向磁背景。不能以 $F$ 是角动量为由忽略这种情形。下列异常测试不依赖几何 $SU(2)$ 是否混入风味。

对前述两帽二球打开旋转等变曲率根 $f$。仍用 $e$ 表示等变竖直 Euler 根，它在两极取 $\pm f$。取 $P=p_1(T_4)$，则 $p_1(T)=P+e^2$，$p_2(T)=p_2(T_4)+P e^2$。法丛根仍取 $(u,2x-e)$，即旋转包含抵消超荷自旋的提升。直接展开得到
$$
I_8(e)=I_8(0)+e I_{6,*}
+e^2\left(\frac l{48}(u^2+4x^2-P)+\frac{hd}{24}u^2\right).
$$
四次与三次均消失。对闭二球的等变积分是 $(I_8(f)-I_8(-f))/f=2I_{6,*}$，故 $\operatorname{Tr}r_4 F^2=0$。此处仅做闭合背景的特征类积分，未使用场论指标的因子分解。

中段轻伴随场不带 $F$，且 $\operatorname{Spin}(5)_R$ 没有一次不变式可给 $r_4F^2$ 的体接触项。额外四维 $\mathcal N=2$ SCFT 中若 $F$ 是未破的普通风味对称，$k_F=-2\operatorname{Tr}r_{\rm sc}F^2$ 由反射正性严格为正，见 [Shapere–Tachikawa (2.15)](https://arxiv.org/pdf/0804.1957#page=7)。混入 $r_4$ 的其它风味不影响此式，因为对称三风味异常为零，见 [Kuzenko–Theisen §3.3.2](https://arxiv.org/pdf/hep-th/9907107#page=18)。两端方向相反不改变平方项符号。因此在通常的连续异常匹配中，任一这种独立因子都须为 $F$ 中性。该计算不能排除中性扇区；也没有把单帽奇次 $f$ 项从双帽积分中倒推出来。
