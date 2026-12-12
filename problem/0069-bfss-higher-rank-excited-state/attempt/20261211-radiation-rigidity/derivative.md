# 物理本征场的慢方向动量

[入口](ATTEMPT.md) · 2026-12-11 · atlas-69

在原题的物理空间上直接证明以下三个结论，毋需通道完备性、子谱信息或本征向量矩估计。

* 在一个固定分离锥内，正交的簇中心方向同时满足下式。$q$ 是物理能量形式，$u$ 支撑于 $|X|\asymp R\ge1$，$p_a$ 是下文的对称动量。

    $$
    \tfrac12\sum_a\|p_a u\|^2
    \le q[u]+C R^{-1}\|u\|\sqrt{q[u]}+C R^{-1/2}\|u\|^2.
    \tag{1}
    $$

* 令 $H\Psi=E\Psi$，$0\le E\le M$，固定有限秩。沿慢方向 $D_a$ 的每个固定阶导数连同其局部 $H$ 图范数由稍大环带的同一本征场 $L^2$ 范数控制，常数对 $R$ 一致。混合导数只按剩下的普通 Cartesian 导数阶数支付每阶 $R^{1/2}$。这也适用于正规法向坐标中保持标架分量不变的中心导数。
* 对真正的径向坐标及由大谱隙定义的平直中心坐标，局部动量超过 $\sqrt{2E}+\delta$ 的 $L^2$ 尾有 $C_\delta e^{-c_\delta\sqrt R}$ 界，$\delta>0$ 固定。这里用随 $R$ 选阶的光滑空间截断，下文给出截断要求。该界相对于较大环带的质量，不能推出环带质量本身指数下降。

## 约定

将色代数写成带实括号 $[A,B]=(AB-BA)/i$ 的无迹 Hermitian 矩阵，内积为 $\operatorname{Tr}(AB)$。记 $\mathcal B(X)=([X_i,X_j])_{i<j}$，$U=|\mathcal B|^2/2$ 以及 $H=-\Delta/2+U+F$，其中 $F$ 是题面 Yukawa 线性乘子。取实正交基 $v_\alpha$，缩记 $\theta(w)\cdot Z=\sum_{\beta,c}w_\beta Z^c\psi_\beta^c$。写

$$
Q_\alpha=\sum_i\theta(\Gamma^i v_\alpha)\cdot(-i\partial_i)
-\sum_{i<j}\theta(\Gamma^{ij}v_\alpha)\cdot[X_i,X_j].
$$

用到的代数输入是物理核心上 $Q_\alpha^2=H$，以及自伴闭包后该等式保持。这是 [OpenAI 原稿第 2 节](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/build/manuscript/sections/02-algebra.tex) 的 `prop:square`、`lem:domains` 在 $h=1,m=0$ 的情形。这里也可仅用核心平方、对称性及原题的本质自伴性。确实，$Q_\alpha$ 保持物理核心，$(Q_\alpha\pm i)$ 的像包含 $(H+1)$ 的核心像，后者稠密。因此 $Q_\alpha$ 本质自伴，闭包的平方是原题闭包的自伴延拓，二者相等。下文对紧支撑场有

$$
q[u]=\|Q_\alpha u\|^2,\qquad
\|\nabla u\|+\|\sqrt U u\|\le C(\sqrt{q[u]}+\sqrt R\|u\|).
\tag{2}
$$

后一式只用 $\|F(X)\|\le C|X|$。本征场在环境空间上满足分布本征方程，因为测试可先作规范平均，故由局部椭圆正则性光滑。$Q_\alpha\Psi$ 若非零，仍是同能本征场。

取规范不变的固定开环带片 $\Omega$，闭包处 $0<c<|X|<C$，取 $\Omega_0\Subset\Omega$。以下在 $R\Omega$ 上工作，略缩小的中间环带片均取规范不变。$D_a=A_a\cdot\nabla$，向量场光滑实、规范协变，在锥内为零次齐次。记 $p_a=-i(D_a+\operatorname{div}A_a/2)$。先假设每个 $A_a$ 满足

$$
|D_a\mathcal B|\le C|\mathcal B|/R.
\tag{3}
$$

在全阶结论中加强为每个长度 $s\ge1$ 的有序词 $w$ 满足

$$
|D_w\mathcal B|\le C_s R^{-s}|\mathcal B|.
\tag{4}
$$

这里 $D_w$ 保留次序，未假定向量场对易。

## 物理形式

置 $\eta_{\alpha a}=\sum_i\theta(\Gamma^i v_\alpha)\cdot A_{a,i}$。由 CAR 和 $v_\alpha$ 的完备性，

$$
\{\eta_{\alpha a},\eta_{\alpha b}\}=\langle A_a,A_b\rangle I,\qquad
\frac1{16}\sum_\alpha\{Q_\alpha,\eta_{\alpha a}\}=p_a+O(R^{-1}).
\tag{5}
$$

第一式只用同一个 $v_\alpha$，因为 $\langle\Gamma^i v_\alpha,\Gamma^j v_\alpha\rangle=\delta_{ij}$。第二式中的势乘子精确消失，所需迹为 $\operatorname{tr}\Gamma^i\Gamma^{jk}=0$。一阶项由 $\operatorname{tr}\Gamma^i\Gamma^j=16\delta_{ij}$ 给出，剩下的是系数导数。由 (3) 和齐次性，

$$
\|[p_a,Q_\alpha]u\|\le C R^{-1}(\|\nabla u\|+\|\sqrt U u\|+R^{-1}\|u\|).
\tag{6}
$$

对点态正交归一的一组 $A_a$ 令 $L_\alpha=\sum_a\eta_{\alpha a}p_a$。展开 $\|L_\alpha u\|^2$ 时，对角项为 $\sum_a\|p_a u\|^2/2$。对 $a\ne b$ 将 $p_a,p_b$ 移到右侧并将两种次序相加，二阶项抵消。其余用 $[p_a,\eta_{\alpha b}]=O(R^{-1})$ 与 $[p_a,p_b]=O(R^{-1})\nabla+O(R^{-2})$ 控制。交叉项用恒等式

$$
Q_\alpha\eta_{\alpha a}p_a+p_a\eta_{\alpha a}Q_\alpha
=\{Q_\alpha,\eta_{\alpha a}\}p_a+[p_a,\eta_{\alpha a}]Q_\alpha+
\eta_{\alpha a}[p_a,Q_\alpha].
$$

于是由 (2)、(5)、(6) 得精确余量估计

$$
\left|q[u]-\tfrac12\sum_a\|p_a u\|^2-
\tfrac1{16}\sum_\alpha\|(Q_\alpha-L_\alpha)u\|^2\right|
\le C R^{-1}\|u\|(\sqrt{q[u]}+\sqrt R\|u\|).
\tag{7}
$$

这证明 (1)。先在紧支撑物理光滑场上作运算即可，带内截断的形式域场由逼近得到同一不等式。对于单个单位方向，

$$
\|D u\|\le\sqrt2\|Q_1u\|+C R^{-1/4}\|u\|.
\tag{8}
$$

这是将 (1) 的右侧用完全平方控制后再计 $p-D/i$。若 $A$ 有上下正界而未单位化，先以 $A/|A|$ 应用 (8)，得到允许常数倍的版本。此时 (3) 仍成立。

## 局部强图与混合导数

对任意非退化的有限组慢方向满足 (4)，任意词 $w$、多指标 $\beta$，在 $R\Omega_0$ 有

$$
\begin{aligned}
&R^{-|\beta|/2}\left(\|\partial^\beta D_w\Psi\|+
\|\partial^\beta H D_w\Psi\|\right)
+R^{-1-|\beta|/2}\|U\partial^\beta D_w\Psi\|\\
&\hspace{32mm}\le C_{\beta,w,M}\|\Psi\|_{R\Omega}.
\end{aligned}
\tag{9}
$$

$H D_w$ 指局部微分式。乘保留内外缓冲的缩放光滑截断后得到真实物理图向量。这里“非退化”只要求各 $|A_a|$ 有正下界，不要求不同向量之间的 Gram 无退化。

给出局部估计细节。记 $\delta=R^{-1/2}\partial$，$W=U/R$。只需先有 $f$ 的 $L^2$ 界及 $Hf/R$ 的所有固定阶 $\delta$ 导数界，就能在内环带片推出 $\delta^\beta f$ 和 $W\delta^\beta f$ 的所有固定阶界。事实上正阶 $\delta^\gamma W$ 点态由 $C_\gamma(1+\sqrt W)$ 控制，因为 $\mathcal B/\sqrt R$ 的正阶缩放导数有界。$F/R$ 及其缩放导数也有界。测试 $\chi^2 f$ 先给内域 $\delta f,\sqrt W f$ 界。对更小截断 $v=\chi_1 f$ 有

$$
\|(-\delta^2/2+W)v\|^2
=\tfrac14\|\delta^2v\|^2+\|Wv\|^2+
\int W|\delta v|^2-\tfrac12\int(\delta^2 W)|v|^2.
\tag{10}
$$

此处 $\delta^2=R^{-1}\Delta$。最后一项由 $|\Delta U|\le C R^2$ 控制，截断交换项用刚取得的一阶界控制，Plancherel 给出全部二阶导数。逐次微分方程时，每一个正阶势导数只需较低阶的 $(1+W)\delta^\nu f$，故以有限层嵌套截断归纳成立。

现在对词长作归纳。空词用 $H\Psi=E\Psi$ 和上述图估计。若短词满足 (9)，将 (8) 应用于短词加截断，由 $\|Q_1 v\|^2=\langle v,Hv\rangle$ 得下一词的 $L^2$ 界。将 $H$ 移过这个词，除 $E D_w\Psi$ 外都是

$$
(\operatorname{ad}_{D_{a_1}}\cdots\operatorname{ad}_{D_{a_s}}H)D_{w'}\Psi,
\quad s\ge1,\quad |w'|=|w|-s
$$

的带符号有限和。二阶系数为 $O(R^{-s})$，一阶为 $O(R^{-s-1})$，$F$ 项为 $O(R^{1-s})$，系数的缩放导数也满足同样上界。对 $U$ 项，(4) 和齐次性给出

$$
|\delta^\gamma D_{a_1}\cdots D_{a_s}U|\le C_{\gamma,s}R^{1-s}(1+W).
$$

事实上 $D_w\mathcal B/\sqrt R$ 本身为 $O(R^{-s}\sqrt W)$，其正阶缩放导数由 $O(R^{-s})$ 控制。因而所有交换项连同任意固定阶缩放导数都由短词估计控制。对 $(H-E)D_w\Psi$ 用 (10) 的局部推论，得 (9)。每次只用指定的有限多阶，可先选好有限个中间开集。

## 适用坐标

**实际半径。** $D=\partial_r$，$r=|X|$，$A=X/r$。$\mathcal B$ 沿径向流只乘 $(1+t/r)^2$。可在完整环带取该方向，不限制形状和轨道标签。

**谱投影给出的分离簇。** 固定 $\mathbb R^9$ 单位向量 $e$。在 $Z=e\cdot X$ 的若干谱簇间隙至少 $cR$ 的开片上，令 $P_b(Z)$ 为各簇投影，允许簇内简并。用它们的固定实线性组合取迹零正交归一的块标量基 $T_j$，$1\le j\le k-1$。对每个 $i,j$ 取 $A_{ij}$，其第 $i$ 个矩阵为 $T_j$，余者为零。沿这些方向 $Z$ 只平移各簇，投影不变，因此所有 $D_{ij}$ 对易。又有

$$
\|[T_j,X_i]\|\le C R^{-1}\|[Z,X_i]\|.
$$

在 $Z$ 的本征基中逐项比较即可。$\mathcal B$ 在任意这类平移下是仿射函数，故 (4) 及 (1) 同时适用所有 $9(k-1)$ 个方向。选取各块中心、各块内部变量、非对角变量以及旗流形上的局部标架，中心动量用这些正交坐标定义。坐标沿中心平移保持其它变量不动。无须假定每个簇自身已处于基态。

**正规法向图。** 在一个 $2+1$ 分裂图上可写

$$
X=g\big(C T+B+L(C,B)y\big)g^{-1}.
\tag{11}
$$

其中 $T$ 是迹零单位块标量，$B$ 是内部无迹块变量，$L$ 为由固定模型法空间到当前非对角法空间的光滑零次齐次等距标架。这里取 $|B|+|y|\le c|C|$，$c$ 足够小，$|C|\asymp R$。说明为何可在该图上使用 (9)。

* 在 $B=0$ 时，非对角微扰 $Y$ 的交换子线性化在除去规范方向后正比于 $C\wedge Y$，其最小奇异值为正的常数乘 $|C|$。改变 $B$ 只导致 $O(|B|)$ 的算子误差，法向投影亦平滑变化。将交换子取非对角部分可得 $|\mathcal B|\ge c_0 R|y|$，因为零阶项纯块对角，二次项 $O(|y|^2)$ 可吸收。
* 法空间是非对角规范轨道切向映射的正交余空间，投影由满秩矩阵 $K$ 的 $1-K(K^*K)^{-1}K^*$ 给出。选参考点 $(C_0,0)$，从参考法空间作正交投影后乘 Gram 逆平方根，便得到局部 $L$，在余规范群下等变。局部坐标的可逆性来自切向和法向的正交直和以及逆函数定理，缩小角片和管宽即可。因 $g$ 的改变只涉及余规范变换，固定 $g,B,y$ 的推前 $D_i=\partial_{C_i}$ 是规范协变向量场，作用于物理场仍为物理场。所有系数在缩放的紧子图上光滑。图外以缓冲截断延伸。
* 此时 $A_i=g(e_iT+O(|y|/R))g^{-1}$。不含 $y$ 的 $\mathcal B$ 项为 $[B_i,B_j]$，与 $C$ 无关。含 $y$ 的项在 $s\ge1$ 次中心导数后由 $C_sR^{1-s}|y|$ 控制。这给出 (4)。半密度或改变法标架时须相应换算导数。固定上述标架，原 $X$ 体积的正平方根只产生 $O(R^{-1})$ 的对数导数及更高齐次导数。

## 随阶数增长的界

设 $D$ 为上述径向或谱投影中心的任意单位常系数组合方向。在稍大环带上，存在与 $j,R$ 无关的 $C_0$ 使

$$
\|\operatorname{ad}_D^j Q_1 f\|
\le j!(C_0/R)^j(\|\nabla f\|+\|\sqrt U f\|),
\qquad j\ge1.
\tag{12}
$$

该式局部成立，所有范数在同一开集取。沿流 $\Phi_t$ 共轭一阶算子，主部变为原常 Clifford 系数乘 $(d\Phi_t)^{-1}$，乘子变为在 $\Phi_t X$ 处求值。两类流均为 $\Phi_t X=X+tA(X)$，$(d\Phi_t)^{-1}=(1+t\,dA)^{-1}$。用 $\|dA\|\le C/R$、上文的二次或仿射交换子公式及 $j$ 阶导数即得 (12)。

这里还可去掉能量上限。对任意整数 $m\ge1$ 置 $t_m=m/\sqrt R$，$A_*=\sqrt R+\sqrt E+m/R$，

$$
b_m=R^{-1/4}+m/R+\frac{t_m}{\sqrt E+\sqrt{t_m}}.
$$

存在只依赖固定环带片及秩的常数 $C_1,C_2$，使

$$
\boxed{\quad
\|D^m\Psi\|_{R\Omega_0}\le C_1
\left(\sqrt{2E}+C_2 b_m\right)^m
\|\Psi\|_{R\Omega}.\quad}
\tag{13}
$$

证明同时使用二元组 $u=(\Psi,Q_1\Psi/\lambda_R)$，其中 $\lambda_R=\sqrt{E+R^{-2}}$。$Q_1 u$ 由常矩阵作用，矩阵范数不超过 $\lambda_R$。在第一层略小开集，$\|u\|\le C_1\|\Psi\|_{R\Omega}$，这是因为对实截断 $\chi$ 有

$$
q[\chi\Psi]=E\|\chi\Psi\|^2+\tfrac12\||\nabla\chi|\Psi\|^2,\qquad
\|[Q_1,\chi]\|\le C\|\nabla\chi\|_\infty.
$$

这里先用过渡宽度 $\asymp R$ 的截断，故零能端也一致。以下右侧归一为一。令 $B_*=\sqrt{2E}+C_2 b_m$，在逐层缩小的开集上证明

$$
N_j=\|D^j u\|\le B_*^j,\qquad
Z_j=A_*^{-1}(\|\nabla D^j u\|+\|\sqrt U D^j u\|)\le C_3 B_*^j.
\tag{14}
$$

在 $N_j$ 和 $N_{j+1}$ 之间安排两层，先同时估计 $Z_j$ 与 $N_{j+1}$，留出的每层截断梯度不超过 $Cm/R$。小开集总能选成所有较低阶估计成立的区域。对截断 $\zeta$，在 $N_j$ 和较低阶 $Z$ 界成立时，

$$
\begin{aligned}
\|Q_1\zeta D^j u\|
&\le(\lambda_R+Cm/R)B_*^j
+C_3 A_*\sum_{s=1}^j(C_0m/R)^s B_*^{j-s}\\
&\le(\lambda_R+Cm/R)B_*^j+C_4 C_3(A_*m/R) B_*^{j-1}.
\end{aligned}
\tag{15}
$$

求和来自逐次交换的 $\binom js$ 及 (12)。关键是 $C_2\ge1$ 时 $B_*\gtrsim\sqrt E+\sqrt{t_m}$，故

$$
\frac{A_*m}{R B_*}\le C b_m,\qquad
\frac{m}{R}\le b_m,\qquad
\frac{m}{R B_*}\le C_2^{-1}.
\tag{16}
$$

第一式将 $A_*$ 的 $\sqrt R$ 项单独估计，余下两项用 $B_*\gtrsim\sqrt E+m/R$。最后一式使 (15) 的公比至多 $1/2$。用 (2) 除以 $A_*$ 后先固定足够大的 $C_3$，再取足够大的 $C_2$ 吸收含 $C_3$ 的几何级数，得到 $Z_j$。用 (8)、(15) 及 (16) 前两式得 $N_{j+1}$。这里 $\lambda_R-\sqrt E\le R^{-1}$，每步主系数保持为 $\sqrt{2E}$。这完成归纳。

## 动量推论

在上述两类流坐标中令 $z$ 为径向或全体正交中心坐标，$b$ 为其它变量，$J$ 为体积密度。局部 $J^{1/2}$ 对单位 $z$ 方向的 $j$ 阶相对导数至多 $C^{j+1}j! R^{-j}$，因为流的相对 Jacobian 为 $\det(1+t\,dA)$，其平方根在 $|t|<cR$ 解析且一致有界。取支撑在稍小片、在指定内片为一的截断 $\chi_m$，$0\le\chi_m\le1$，在 $z$ 中至 $m$ 阶的方向导数不超过 $(Cm/R)^j$。例如用宽缓冲的示性函数在 $z$ 中依次卷积 $m$ 个半径 $cR/m$ 的单位光滑核，每阶导数放在不同的核上，另在 $b$ 中保留光滑外截断。乘积法则将 (13) 的括号增加 $Cm/R$，前常数有界。沿 $z$ 作 Fourier 变换，取固定有限方向网，使 $|p_z|>\sqrt{2E}+\delta$ 时某方向分量超过 $\sqrt{2E}+\delta/2$，此网可对 $0\le E\le M$ 通用。选 $m=\lfloor c_\delta\sqrt R\rfloor$，用 (16) 使括号小于 $\sqrt{2E}+\delta/4$。逐方向 Plancherel 得

$$
\left\|\mathbf1_{|p_z|>\sqrt{2E}+\delta}
\mathcal F_z(\chi_m J^{1/2}\Psi)\right\|_2
\le C_\delta e^{-c'_\delta\sqrt R}\|\Psi\|_{R\Omega}.
\tag{17}
$$

对任意固定 $\delta>0$ 还可统一全部高能。记 $L=\sqrt E+1$，取 $m=\lfloor c_\delta\min(RL,\sqrt R L^2)\rfloor$。这给出 $m/R\le c_\delta L$，$\sqrt{t_m}\le\sqrt{c_\delta}L$。对 $\sqrt R L^2$ 和 $RL$ 充分大，$R^{-1/4}/L$ 足够小，故以固定相对精度的方向网和同一证明得到

$$
\left\|\mathbf1_{|p_z|>\sqrt{2E}+\delta L}
\mathcal F_z(\chi_m J^{1/2}\Psi)\right\|_2
\le C_\delta \exp\!\left[-c'_\delta\min(RL,\sqrt R L^2)\right]\|\Psi\|_{R\Omega}.
\tag{18}
$$

有界范围用一次任意固定截断并增大前常数。在 $E\asymp R\to\infty$ 的旋转井尺度，指数为 $R^{3/2}$ 阶，未计算可与实际隧穿作用量比较的下界常数。

该傅里叶变换在局部流坐标中将紧支撑场作零延伸后取得。该结论保持全部纤维。它没有把 $p_z$ 与任意非局部通道映射后的动量等同，也没有在未指定截断的情况下声称指数尾。
