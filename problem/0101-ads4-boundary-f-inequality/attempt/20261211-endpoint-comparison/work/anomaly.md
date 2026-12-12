# 旋量、轴异常与球面端点

[题设](../../../problem.md)中一个可能的反例来自极轻的四维 Dirac 场。记 $\eta=mL>0$。从备用到标准量子化的自由能降幅为 $2\eta/3+O(\eta^{3})$，而轴旋转能把一个有限的 Chern–Simons 响应留在边界。若规范场是动力学变量，响应会改变球振幅的模。以下给出两项不同精度的结果。

* 对弱耦合非阿贝尔体规范场，在两种竞争极限中直接算奇宇称自能、体轴 Ward 恒等式和相对球振幅。三个计算给出同一系数。存在一个参数窗口，套用自由旋量终点会得到负差，而那个终点违反体 Ward 恒等式。实际首阶角流给正差。结论只到列明的微扰阶。
* 对没有动力学规范场的高斯系统，允许多个质量、两种量子化、局域三维费米子和任意厄米质量混合。给出端点秩公式、完整谱和的渐近和一种有限圆墙核验。质量矩阵可有正、负、零三种谱。这里无须小耦合。

## 体规范场的反馈

[慢流](slow.md)给出一般条件下的梯度公式和无规范场的角度约定。以下独立算规范场贡献。相关的背景场异常见 [Copetti，式 (37)–(43) 的四维例子](https://arxiv.org/html/2507.15466v1)，AdS 中轴倾斜算符失去保护的问题见 [Ciccone 等，第 6 节](https://arxiv.org/html/2511.04752v1#S6)。后者讨论了轴异常，不预设下文的旋量角 $\beta$ 函数。

### 系统与阶数

取 $SU(N)$ 体规范场与一个矢量样 Dirac 场，选择渐近自由的表示 $R$。令 $d_{G},d_{R}$ 为群和表示的维数，$T_{R},C_{R}$ 由

\[
 \operatorname{tr}(T^{a}T^{b})=\tfrac{1}{2}\delta^{ab},\qquad
 \operatorname{tr}_{R}(T^{a}T^{b})=T_{R}\delta^{ab},\qquad
 T^{a}_{R}T^{a}_{R}=C_{R}\mathbf{1},\qquad
 d_{G}T_{R}=d_{R}C_{R}
\]

定义，$\operatorname{tr}$ 取基本表示。用厄米生成元，$D=d-iA$，$F=dA-iA\wedge A$，体作用含 $\int\operatorname{tr}(F_{\mu\nu}F^{\mu\nu})/(2g^{2})$ 和 $\bar{\Psi}(\gamma\cdot D+m)\Psi$，体积分均用不变测度。$g$ 表示在 $1/L$ 处的小耦合。固定体参数，规范场的边界值也要积分。取向为 $dx^{1}dx^{2}dx^{3}dz$，$\gamma^{5}=\gamma^{1}\gamma^{2}\gamma^{3}\gamma^{z}$。零角处取 $P_{-}\Psi=0$，$P_{\pm}=(1\pm\gamma^{z})/2$。无质量时将 $\Psi,\bar{\Psi}$ 分别从左、右乘 $e^{i\alpha\gamma^{5}/2}$ 得角 $\alpha$ 的边界条件。沿连续支记录角度，同时记录缝合与接触项。

在这一支上令 $k_{0}$ 包含零角处已有的全部奇宇称局域响应，包括固定体 $\theta$ 项在微扰真空附近的贡献。令

\[
 I_{\mathrm{CS}}=\int_{\partial M}\operatorname{tr}
          \left(A\wedge dA-\frac{2i}{3}A^{3}\right),\qquad
 K(\alpha)=k_{0}-\frac{T_{R}}{\pi}\alpha,\qquad
 t=\frac{g^{2}K(\alpha)}{4\pi}.
 \tag{1}
\]

这里 $iK I_{\mathrm{CS}}/(4\pi)$ 只表示微扰展开中的有效项。大规范变换、延拓和原有的相位仍由四维系统规定。$K$ 无须是独立三维拓扑理论的合法级。把 $\alpha$ 平移 $2\pi$ 引起的整级变化也不能在积分动力学规范场时随手删去。

具体地，在固定光滑 $A$ 下把无质量旋量旋回零角。取矢量规范协变的局域测度，保留轴 Ward 恒等式的标准流入。旋转的作用量增量中与 $A$ 有关的部分为

\[
 -\frac{i\alpha}{8\pi^{2}}\int_{M}\operatorname{tr}_{R}(F\wedge F).
 \tag{2}
\]

符号可由 $\operatorname{Tr}(\gamma^{5}e^{(\gamma\cdot D)^{2}/\Lambda^{2}})$ 的体密度 $-\operatorname{tr}_{R}(F\wedge F)/(8\pi^{2})$ 及两套 Grassmann 测度的逆 Jacobian 核对。边界局域热系数须对任意局部旋转参数逐点矢量规范不变，维三以内的曲率多项式没有含两个规范场强的项，单场强的颜色迹为零。这个论证要求调节下旋转的接触项采用这一局域 Ward 约定。关于带边界的热系数，可对照 [Ivanov 等，定理 1.2，式 (22)](https://arxiv.org/pdf/2111.11493#page=6) 的阿贝尔计算。该文的欧氏袋角约定有别，式 (23) 的谱不对称相位与式 (22) 的轴变分也应区分。由 $\operatorname{tr}_{R}(F\wedge F)=2T_{R}\operatorname{tr}(F\wedge F)$ 得 (1)。非零 $\eta$ 还要旋转质量项，不能只留下 (2)。

以下限于原微扰真空的光滑分支，零角扣除固定相位后的无质量作用在 $K=0$ 处有切向反射对称。假定端点和流的相关小参数展开存在，没有额外轻的角向耦合、扇区跳变或未计入的有限领圈响应。只取两种标度下首个可能竞争的阶，$\alpha$ 在有界区间。

* $g^{2}k_{0}/(4\pi)$ 趋于非零有限数，$\eta=O(g^{2})$，保留到 $g^{2}$ 阶。
* $k_{0}$ 有界，$\eta=O(g^{4})$，保留到 $g^{4}$ 阶。此时必须在 $K$ 中保留 $\alpha$。

这些标度比较不同的题设数据。每条轨迹内 $g,\eta,k_{0}$ 固定。下文说的高阶，在第一种标度指形式上的 $O(g^{4})$，第二种指 $O(g^{6})$。未对该理论的非微扰存在性、余项或所有可能边界条件作假定以外的断言。

### 球上规范场振幅

在四维 Maxwell 二次近似下，一种颜色在圆柱上的横向边界核是 $(|\operatorname{curl}|+it\operatorname{curl})/g^{2}$。这可由共形平直化后逐个模式取正则延拓 $e^{-n\rho}$ 看出。$S^{3}$ 上余闭一形式的 $\operatorname{curl}=*d$ 本征值为 $\pm n$，$n=2,3,\dots$，每个符号重数 $n^{2}-1$，见 [Bär，定理 5.2](https://arxiv.org/pdf/1702.02044#page=13)。纵向、鬼场及公共群体积与 $t$ 无关。每对相反符号给 $-\log|Z|$ 增加 $\log(1+t^{2})/2$。公共热调节的常数是 $\sum^{\mathrm{ren}}(n^{2}-1)=\zeta(-2)-\zeta(0)=1/2$。故规范场给 $d_{G}\log(1+t^{2})/4$，可与 [Di Pietro 等，式 (3.8)](https://arxiv.org/pdf/1902.09567#page=25) 的自由 Maxwell 项核对。圆柱可先在有限径向位置切开，正则解的法向对数导数仍为 $-n$，用墙的本征长度作热调节也给同一个常数。

质量项由[自由镜像一点函数](slow.md#旋量检验)给出。因此这两种标度下的端点球自由能，略去与角无关的项，均为下式在相应阶的截断值，

\[
 \mathcal{V}(\alpha)
 =\frac{d_{R}\eta}{3}\cos\alpha+\frac{d_{G}}{4}\log(1+t^{2}).
 \tag{3}
\]

阶数核验如下。旋回零角后，无质量时所有角依赖均进入 $K$。把 $A$ 缩放为 $g$ 乘正则变量，体和边界的三点顶角分别带 $g$ 与 $gt$。非高斯真空图从 $g^{2}$ 开始，对 $t$ 在零点附近为偶函数。第一种标度中 $\partial_{\alpha}t=O(g^{2})$，第二种标度中还多一个 $t=O(g^{2})$。这解释了为何没有略去同阶的角依赖真空图。含质量的修正从 $\eta g^{2}$ 或 $\eta^{2}$ 开始。这里未把非定点处某个任意减除的球函数等同于 (3)。

### 奇宇称自能的对数

在平直半空间计算。无质量场先旋回零角，费米子已除去 Weyl 因子。三维动量用 $e^{ip\cdot(x-y)}$，$p=|\mathbf{p}|$，$\gamma_{\hat{p}}=\gamma^{j}p_{j}/p$。规范场传播子的奇部由边界核求逆后向体内延拓，

\[
 D^{\mathrm{o}}_{ik}(\mathbf{p};z,w)
 =\frac{g^{2}t}{1+t^{2}}\frac{\epsilon_{ijk}p_{j}}{p^{2}}e^{-p(z+w)} .
\]

它纯横向，其余规范固定项不参与。费米子直接项和镜像项为

\[
 S(-\mathbf{p};z,w)
 =\frac{1}{2}\left[(\gamma^{z}\operatorname{sgn}(z-w)+i\gamma_{\hat{p}})e^{-p|z-w|}
 -(\gamma^{z}+i\gamma_{\hat{p}})\gamma^{z}e^{-p(z+w)}\right].
\]

外态满足 $\chi=P_{+}\chi$ 和 $\bar{\chi}=\bar{\chi} P_{-}$。在 $\bar{\chi}\gamma^{i}S\gamma^{k}\chi$ 中，只需保留 $S$ 的 $i\gamma_{\hat{p}}$ 部分。特别地，$\gamma^{z}\gamma^{k}\chi=-\gamma^{k}\chi$ 使镜像项在这一投影中与直接项相加。用 $\langle \hat{p}_{j}\hat{p}_{\ell}\rangle=\delta_{j\ell}/3$ 和 $\epsilon_{ijk}\gamma^{i}\gamma^{j}\gamma^{k}P_{+}=6\gamma^{5}P_{+}$，得到有效作用中的对数项

\[
\begin{aligned}
 \delta S_{\mathrm{o}}
 &=\frac{g^{2} C_{R} t}{1+t^{2}}\int d^{3}x\,i\bar{\chi}\gamma^{5}\chi
 \int\frac{d^{3}\mathbf{p}}{(2\pi)^{3}p}
 \int_{0}^{\infty} dz\,dw\,
 \left[e^{-p(z+w+|z-w|)}+e^{-2p(z+w)}\right]\\
 &\supset \frac{3g^{2} C_{R}t}{8\pi^{2}(1+t^{2})}
      \log(\Lambda/\mu)\int d^{3}x\,i\bar{\chi}\gamma^{5}\chi .
\end{aligned}
\]

第一行只写提取对数的零外动量核，径向积分分别给 $1/(2p^{2})$ 和 $1/(4p^{2})$。符号由消去内部费米子的 Schur 补 $-(-i\gamma A)S(-i\gamma A)$ 固定。对数来自 $z,w$ 与 $1/p$ 同阶的区域。墙在 $z=\epsilon$ 时取 $\mu\ll p\ll1/\epsilon$，外态梯度和墙位移只给含 $\mu/p$ 或 $p\epsilon$ 正幂的修正。这里的 $\Lambda$ 指该边界对数的上端，与先在固定墙处去掉的体短程调节不同。

旋回后质量作用含 $\eta i\sin\alpha\,\bar{\Psi}\gamma^{5}\Psi/z$，给同一双线性项系数 $\eta\sin\alpha\log(\Lambda/\mu)$。角的生成元为 $i\bar{\chi}\gamma^{5}\chi/2$。符号也可由自由传播子检验，在零角处的无穷小轴旋转给 $\partial_{\alpha}S=i\{\gamma^{5},S\}/2$，用上式的镜像核相乘可得它正等于 $-iS(\mathbf{p};z,0)\gamma^{5}S(\mathbf{p};0,w)/2$。由此得到

\[
 \boxed{\displaystyle
 \beta_{\alpha}=\mu\frac{d\alpha}{d\mu}
 =-2\eta\sin\alpha-\frac{3g^{2}C_{R}}{4\pi^{2}}\frac{t}{1+t^{2}}
 +\text{高阶}.}
 \tag{4}
\]

零质量时其余图先有一个 $g^{2}$ 的相对抑制，且角速度在 $t=0$ 反射对称点为零。这一点对 $k_{0}$ 有界时的截断至关重要。由 (1) 和 (3)，$\partial_{\alpha}\mathcal{V}=d_{R}\beta_{\alpha}/6$ 至所保留的阶。这里用的是直接算出的对数系数，未用梯度公式倒推。

### 体内的独立定点检验

在真空保持 AdS 等距群的端点，体轴矢量一点函数为零。在体内有紧支撑的轴旋转给出精确的局域约束

\[
 0= m\langle i\bar{\Psi}\gamma^{5}\Psi\rangle
   -\frac{i}{8\pi^{2}}\,
       \frac{\langle\operatorname{tr}_{R}(F\wedge F)\rangle}
            {d\operatorname{vol}_{H^{4}}}.
 \tag{5}
\]

原式按同一重整化轴 Ward 恒等式定义两个复合算符之和。精确双曲背景的引力 Pontryagin 密度为零。此处无边界插入或自由能导数假设。上式的规范项可在 $z>0$ 处求出。在平直坐标中奇部仅来自 $-\epsilon_{ijk}\langle\partial_{z}A^{a}_{i}\partial_{j}A^{a}_{k}\rangle$，故

\[
 \frac{\langle\operatorname{tr}(F\wedge F)\rangle}{d\operatorname{vol}_{H^{4}}}
 =-2i\left(\frac{z}{L}\right)^{4}
      \frac{d_{G}g^{2}t}{1+t^{2}}
      \int\frac{d^{3}\mathbf{p}}{(2\pi)^{3}}p\,e^{-2pz}
 =-\frac{3i d_{G}g^{2}t}{8\pi^{2}L^{4}(1+t^{2})}
\]

至首阶。费米子项为 $-d_{R}\eta\sin\alpha/(4\pi^{2}L^{4})$。把 (5) 的右端乘以 $4\pi^{2}L^{4}/3$ 正得到 $\partial_{\alpha}\mathcal{V}$。这项检验只要求定点处的微扰展开，足以排除某些错误的自由终点。

### 出现伪反例的窗口

取 $k_{0}=0$，记 $c=3g^{4}C_{R}T_{R}/(16\pi^{4})$。在 $\eta$ 与 $g^{4}$ 同阶时，(4) 的首项为 $-2\eta\sin\alpha+c\alpha$。把自由流的起终点 $0,\pi$ 直接放入 (3) 会给

\[
 \frac{\mathcal{V}(0)-\mathcal{V}(\pi)}{d_{R}}=\frac{2\eta}{3}-\frac{c\pi^{2}}{12}
 \quad\text{至首阶}.
\]

当 $4/\pi^{2}<c/(2\eta)<1$，该数为负，而且 UV 角扰动确为严格相关。可是 $\pi$ 处 (5) 的首阶不为零。沿正角方向的首个 IR 定点是 $0<a<\pi$，满足 $\sin a/a=c/(2\eta)$。对固定在上述开区间的比例，两根均为简单根。于是

\[
 \frac{\Delta F}{d_{R}}=
 \frac{\eta}{3}\left(1-\cos a-\frac{a\sin a}{2}\right)+o(\eta)>0 ,
\]

其中正性来自 $\tan(a/2)>a/2$。若 $c/(2\eta)>1$，零角的这一扰动已失去相关性。一般的首阶简单根之间，沿 IR 的时间 $s=\log(\mu_{0}/\mu)$ 有 $d\mathcal{V}/ds=-d_{R}\beta_{\alpha}^{2}/6$ 至相应首阶，沿首阶轨线比较两端即可。近并根且首阶差与余项相当的情形不由此判断。

多个按味守恒的对角角度可按同样方法处理，$K=k_{0}-\sum_{j}T_{R_{j}}\alpha_{j}/\pi$，质量项求和，每一个 $\partial_{\alpha_{j}}\mathcal{V}$ 都给 $d_{R_{j}}\beta_{j}/6$。真正参与混合的局域三维带荷场可能另外贡献极化、质量流和拓扑序，以上计算没有将其替换为任意可调的纯 CS 因子。无动力学背景时，奇宇称相位本身不改变零源振幅的模。如果只在三维引入规范场，体带荷算符的局域规范变换还须有一致的体内实现。不能仅把一个非局域边界二点核改作三维协变导数的函数并由此认定题设给出了该联合局域系统。

### 只在真定点上积分的比较

有一个附加光滑条件下的改进，可处理相邻根趋于并合的情形。只看第二种标度，固定有界的 $\eta/g^{4}$。把 $h=k_{0}$ 的连续部分通过体参数 $ih\int\operatorname{tr}(F\wedge F)/(4\pi)$ 改变。允许在不同理论间取这条参数曲线，每条被比较的边界流内仍固定 $h=h_{*}$。须在同一连续支上工作，不沿途重选整数级。

以下列出精确比较需要的输入。

* 在相邻根 $\alpha_{0},\alpha_{1}$ 间只有一个有效角速度，其他耦合已在同一不变曲面上确定。对每个中间角，在相邻理论中都能找到真正的定点 $h=s(\alpha)$，光滑地连接两个根，$s(\alpha_{0})=s(\alpha_{1})=h_{*}$。并且在 $s(\alpha)$ 和 $h_{*}$ 之间 $\partial_{h}\beta_{\alpha}<0$。由 (4) 可见，若 $\beta_{\alpha}/g^{4}$ 的渐近在有关紧集上连同一阶导数成立，其 $h$ 导数趋于 $-3 C_{R}/(16\pi^{3})$，局部图条件也由隐函数定理给出。
* 沿这条真定点曲线，端点球自由能 $\mathcal{F}(\alpha)$ 的变分满足 $\mathcal{F}'=\Gamma(\alpha)s'(\alpha)$，$\Gamma$ 是上述体参数的积分插入实部，允许加只依赖 $s$ 的量。一个充分条件是同一调节下的参数变分成立，边界变分只含非恒等初级场、后裔和已减局域项，故其球上一点贡献为零。此输入与[慢流](slow.md)的变分条件类似，题面没有逐族保证它。
* 在该定点图上，(5) 后的规范一点函数渐近连同一次角导数一致成立。于是，略去只依赖 $s$ 的量，
  \[
    \Gamma(\alpha)=
    \frac{d_{G}g^{4}}{32\pi^{2}}
      \left(s(\alpha)-\frac{T_{R}}{\pi}\alpha\right)+o_{C^{1}}(g^{4}).
  \]
  这里用的只有体内一点函数与重整化体积。

在积分中从 $\Gamma$ 减去任意 $s$ 的函数不改变结果，因为两端 $s$ 相同。特别可减掉显式的 $d_{G}g^{4}s/(32\pi^{2})$，所得 $\widetilde\Gamma$ 满足 $\widetilde\Gamma'<0$，只要 $g$ 一致充分小且 $T_{R}>0$。分部积分给出精确等式

\[
 \Delta F=-\int_{\alpha_{0}}^{\alpha_{1}}\widetilde\Gamma\,s'\,d\alpha
 =\int_{\alpha_{0}}^{\alpha_{1}}
      (s(\alpha)-h_{*})\widetilde\Gamma'(\alpha)\,d\alpha .
\]

沿 IR 的方向若为角度增加，$\beta_{\alpha}(\alpha,h_{*})<0$，故 $s(\alpha)<h_{*}$，积分严格正。角度减少时两处符号一起反转。这个判断不以根间距为参数展开，不需要把两端的高阶误差直接相减。相应的额外代价在于需要邻近理论的定点和导数控制。

## 无动力学规范场的任意厄米二次混合

本节独立于上节。沿用[标量矩阵](matrix.md)的球半径 $R$ 记号。取 $r$ 个复二分量边界旋量，$n=\ell+3/2$，$\ell=0,1,\ldots$，球 Dirac 算子每个符号的重数 $d_{n}=n^{2}-1/4$。记

\[
 k_{q}(n)=\frac{\Gamma(n+(1+q)/2)}{\Gamma(n+(1-q)/2)},
 \qquad 0\leq q\leq1,\qquad k_{0}=1,\quad k_{1}=n .
\]

谱与重数可查 [Aros–Díaz，式 (15)–(17)](https://arxiv.org/pdf/1111.1463#page=5)。两种符号的核在共同 Grassmann 积分约定下取为

\[
 H\pm iD_{n}(R),\qquad
 D_{n}(R)=B_{0}+\sum_{q>0}R^{-q}k_{q}(n)B_{q},\qquad
 B_{q}=V_{q}^{\dagger}V_{q}\succeq0,\qquad H=H^{\dagger}.
 \tag{6}
\]

幂次集合有限，$\sum_{q\geq0} B_{q}\succ0$。两符号合并后的对数模为 $2\log|\det(D_{n}+iH)|$。$H$ 无同时对角化或定号要求。

* $0<q=2mL<1$ 的一行代表一个体 Dirac 场的领先边界值。固定领先值的体内涨落在相对振幅中消去。积分变量可取为备用量子化的领先值，也可把另一标准量子化场的领先值设为已有变量的线性组合，对应的行按 $V_{q}$ 加入 (6)。$q=0$ 允许无质量体场，$q=1$ 表示局域三维 Dirac 动能。具体圆墙核见末节。
* UV 变量的动能幂为 $q_{i}$ 时，维数为 $(3-q_{i})/2$。它与标准场的 $(3+q)/2$ 算符的无导数线性混合严格相关当且仅当 $q_{i}>q$。两个积分变量的无导数质量项严格相关当且仅当 $q_{i}+q_{j}>0$。无质量方向内的固定角度属于原有边界数据。
* 限于上述二次作用和固定测度。零源且没有动力学规范场时，质量变号可能带来的可逆奇宇称响应只给相位。若有规范求和或额外拓扑振幅，须单独计算。

### 两个秩过滤

把所有 $q>0$ 的行组成矩阵 $V$，单行记作 $v_{j}$，权重为 $q_{j}$。在变量空间中记

\[
 A=B_{0}+iH,\qquad K=\ker A=\ker B_{0}\cap\ker H,\qquad N=\ker V .
\]

$K$ 也等于 $\ker A^{\dagger}$。对幂次子集 $I$，写 $r(I)$ 为对应行的秩，$r_{K}(I)$ 为它们限制到 $K$ 的秩。取

\[
 m_{q}^{+}=r([q,1])-r((q,1]),\qquad
 m_{q}^{-}=r_{K}((0,q])-r_{K}((0,q)).
\]

两列重数之和分别是 $\operatorname{rank} V$ 与 $\dim K$。定义单个复 Dirac 变量的贡献

\[
 \mathcal{A}(q)=\frac{2}{3}\int_{0}^{q/2}\pi u(1-u^{2})\cot(\pi u)\,du .
\]

则 (6) 的共同谱有限部给出

\[
 \boxed{\displaystyle
 \Delta F=\sum_{q>0}(m_{q}^{+}-m_{q}^{-})\mathcal{A}(q)\ \geq\ 0.}
 \tag{7}
\]

例如一个局域 Dirac 变量与质量幂 $p\in(0,1)$ 的标准体场线性混合，若 $H=B_{0}=0$，则 $\Delta F=\mathcal{A}(1)-\mathcal{A}(p)$。再开任意非零实局域质量，$\Delta F=\mathcal{A}(1)$。质量的正负不影响此无规范求和的比较。

若一组 Lorentzian Majorana 场在共同实基中给出同样的实对称 $B_{q},H$，并且欧氏反对称核是 (6) 的全旋量算子乘固定的电荷共轭矩阵，则 (7) 的右边整体乘 $1/2$。在共同有限模积分中，取两份相同的 Pfaffian，其平方是整个反对称核的行列式，固定共轭矩阵在相对振幅中消去。对数模因而逐模减半，下面的两次有限部均保持这一因子。这个推论也覆盖能写成上述实基的配对质量项。

令 $y_{j}=R^{-q_{j}}k_{q_{j}}(n)$。按秩一行展开有

\[
 \det\left(A+\sum_{j} y_{j}v_{j}^{\dagger}v_{j}\right)
 =\sum_{J} c_{J}\prod_{j\in J}y_{j},\qquad
 c_{J}=\det(V_{J}V_{J}^{\dagger})\,
       \det(P_{E_{J}} A|_{E_{J}}),\quad E_{J}=\ker V_{J}.
 \tag{8}
\]

$V_{J}$ 是选中的行。若行相关，该项为零。对独立行，取 $E_{J}^{\perp}\oplus E_{J}$ 的正交基，在第一块取所有选中行的最高次项即得系数。各个 $c_{J}$ 可以是复数。若 $c_{J}\ne0$，则 $J$ 独立，而且 $K\cap E_{J}=0$，即限制行在 $K$ 上张成对偶空间。中间项的逆命题可以失败，因为不定的 $H$ 压缩后可能退化。

* 每组独立行都能增补为全体行的一组基底。所有这样的基底有 $E_{J}=N$。由于 $B_{0}$ 在 $N$ 上严格正，压缩 $P_{N}A|_{N}$ 可逆。因此这些基底的系数具有同一非零复相位，降序选择的最大权重数 $m_{q}^{+}$ 给出 UV 主项。
* 每个非零项都包含 $K$ 上的一组限制行基底。任一限制行基底 $J$ 的系数恰为
  \[
   c_{J}=\det(A|_{K^{\perp}})\,|\det(V_{J}|_{K})|^{2}\ne0.
  \]
  因为按 $K\oplus K^{\perp}$ 展开时，$A$ 的第一行块和第一列块均为零，总次数 $\dim K$ 的项只能由第一对角块选出全部行贡献。因此升序选择的最小权重数 $m_{q}^{-}$ 给出 IR 主项，且系数也同相。

权重并列时的计数与[标量极端基底](matrix.md#极端基底)相同，截尾秩同时达到极值。任一限制行基底的行在原空间中仍然独立，故对每个 $p>0$ 有 $\sum_{q\geq p} m_{q}^{-}\leq r([p,1])=\sum_{q\geq p}m_{q}^{+}$。$\mathcal{A}(0)=0$ 且严格递增，得到 (7) 的符号。

### 局域费米子的最低代价

设 $q_{*}$ 是 $1$ 以下的最大幂，若无则取零。用 $V_{1}$ 表示所有局域三维动能行。有

\[
 m_{1}^{+}=\operatorname{rank}V_{1},\qquad
 m_{1}^{-}=\dim P,\qquad
 P=K\cap\bigcap_{0<q<1}\ker V_{q}.
\]

$V_{1}$ 在 $P$ 上单射。若两重数相等，则 $\mathbb{C}^{r}=P\oplus\ker V_{1}$。在这个直和基中，$H,B_{0}$ 和所有 $q<1$ 的动能都消灭 $P$，而局域动能消灭第二块，故全部局域费米子可由一次固定的可逆变量替换分离为自由旁观场。若存在不可如此分离的混合，便有 $m_{1}^{+}-m_{1}^{-}\geq1$，从截尾计数得

\[
 \Delta F\ \geq\
 (m_{1}^{+}-m_{1}^{-})[\mathcal{A}(1)-\mathcal{A}(q_{*})]
 \ \geq\ \mathcal{A}(1)-\mathcal{A}(q_{*}).
\]

因此只用很小体质量和局域费米子的真实二次混合，不能再把高斯差压到 $O(mL)$。若体幂改为靠近 $1$，则 $\mathcal{A}(1)-\mathcal{A}(1-\varepsilon)=\pi^{2}\varepsilon^{2}/32+O(\varepsilon^{3})$，上述界也明确暴露出另一处可能竞争的极限。这个界对在弱规范耦合下具有连续相对振幅极限且 $q_{*}$ 固定的分支给出正的零阶余量。它不保证这种极限对所有带荷系统都存在。

### 谱和与端点交换

记 $Q_{J}=\sum_{j\in J}q_{j}$，$Q_{\pm}=\sum_{q}q m_{q}^{\pm}$，$D_{\pm}=\sum_{Q_{J}=Q_{\pm}}c_{J}$。只保留非零系数。若两个极端总权相同，全部项含同一个 $k_{q}$ 乘积，结论直接成立。否则令 $\delta_{\pm}$ 为相应极端总权与下一个不同总权之差的绝对值。用 Dirac 算子平方的公共谱权重定义

\[
 L_{n}(R)=\log\left|\frac{\det(D_{n}+iH)}
  {D_{+}R^{-Q_{+}}\prod_{q}k_{q}(n)^{m_{q}^{+}}}\right|,\qquad
 W(R)=-2\operatorname{FP}_{s=0}(\mu R)^{s}
          \sum_{n=3/2,5/2,\ldots}d_{n}n^{-s}L_{n}(R).
\]

这里 $W$ 是流减 UV 的 $-\log|Z|$。任意 $0<\delta<\min(1,\delta_{-})$ 时，

\[
 W(R)=C_{3}R^{3}+C_{1}R-\Delta F+O(R^{-\delta}),\qquad R\to\infty .
 \tag{9}
\]

证明需处理复系数的抵消。置 $x=n/R$，

\[
 Z(x)=\sum_{J}c_{J}x^{Q_{J}}
 =\det\left(B_{0}+iH+\sum_{q>0}x^{q}B_{q}\right),\qquad
 w_{J}(x)=c_{J}x^{Q_{J}}/Z(x).
\]

取二次型的实部即知 $Z(x)\ne0$ 对所有 $x>0$ 成立。两个极端系数 $D_{\pm}$ 均非零，所以 $w_{J}$ 在两端有有限极限，全区间一致有界，任意固定阶对数导数也有界。写 $\psi_{q}(n)=\log k_{q}(n)-q\log n=b_{q}/n^{2}+O(n^{-4})$，其中 $b_{q}=q(1-q^{2})/24$。记 $b_{J}=\sum_{j\in J} b_{q_{j}}$，$b_{\pm}=\sum_{q}m_{q}^{\pm}b_{q}$。有

\[
\begin{aligned}
 L_{n}(R)&=H_{2}(x)+n^{-2}G(x)+E_{n}(x),\\
 H_{2}(x)&=\log|Z(x)/(D_{+}x^{Q_{+}})|,\qquad
 G(x)=\operatorname{Re}\sum_{J}w_{J}(x)b_{J}-b_{+},\\
 |E_{n}(x)|&\leq C n^{-4},\qquad
 |E_{n}(x)-E_{n}(0)|\leq C n^{-4}\min(1,x^{\delta_{-}}),\\
 E_{n}(0)&=\sum_{q}(m_{q}^{-}-m_{q}^{+})(\psi_{q}(n)-b_{q}/n^{2}).
\end{aligned}
\]

对大 $n$，$\sum w_{J}\exp(\sum_{j\in J}\psi_{q_{j}})$ 在 $1$ 的一致小邻域内，可对实对数模作二阶有界余项展开。对有限多个小 $n$，由正参数下的可逆性和两端同相性，仍可在紧化后的 $x$ 区间上放大常数。$x\downarrow0$ 时 $w_{J}$ 以 $O(x^{\delta_{-}})$ 趋于极限，给出第二个界。固定次对数导数同理。

在 $d_{n}L_{n}$ 中提出 $n^{2}H_{2}(x)+G(x)-H_{2}(x)/4$，余下 $d_{n}E_{n}(x)-G(x)/(4n^{2})$ 绝对可和，并以 $O(R^{-\delta})$ 趋于原点值之和。对前两阶用[标量的 Mellin 移线](matrix.md#两项-mellin-求和)，将 $\zeta(s)$ 换成 $\zeta(s,3/2)$。正实移动极点的留数仍为一，乘 $(\mu R)^{s}$ 后仅给 $R^{3}$ 和 $R$，即使有局域对数共振也一样。原点处 $H_{2}=(Q_{-}-Q_{+})\log x+\log|D_{-}/D_{+}|+O(x^{\delta_{-}})$，$G=b_{-}-b_{+}+O(x^{\delta_{-}})$。利用

\[
 \zeta(-2,3/2)-\tfrac{1}{4}\zeta(0,3/2)=0
\]

消去常数归一化和 $\log R$ 后，(9) 中每个 $m_{q}^{-}-m_{q}^{+}$ 的系数正是 $-2\operatorname{FP}_{s=0}\sum d_{n}n^{-s}\log k_{q}(n)$。类似地，$R\to0$ 时提出 UV 主项后逐模对数由 $R^{\delta_{+}}n^{-\delta_{+}}$ 控制，展开至余项绝对可和，有限项只含严格正幂及其乘 $\log(\mu R)$ 的项，故 $W\to0$。

### 半整数谱的单场归一化

在同一谱权重下核对系数。令 $u=q/2$，$n=j+1/2$。对 $u$ 求导，去掉外面的 $-2$，所需有限部为

\[
 \operatorname{FP}_{T\to\infty}\sum_{j=1}^{T-1}
 j(j+1)[\Psi(j+1+u)+\Psi(j+1-u)] ,
\]

$\Psi$ 为 digamma 函数。这里 $T$ 是最后一个 $n$ 之后的半步截点。两种有限部相同，因为大 $n$ 只有 $2(n^{2}-1/4)\log n$、常数和可和余项，中点 Euler–Maclaurin 的非恒定幂均不产生零次幂。用 $\sum_{i=1}^{j}i(i+1)=j(j+1)(j+2)/3$ 分部求和，恰得

\[
 \frac{T^{3}-T}{3}[\Psi(T+1+u)+\Psi(T+1-u)]
 -\frac{2}{3}\sum_{l=1}^{T}\left[l^{2}+u^{2}-1+
                       \frac{u^{2}(u^{2}-1)}{l^{2}-u^{2}}\right].
\]

第一项的常数是 $(u^{2}-1)/3$。多项式求和的常数为零，最后一项用 $\sum_{l\geq1}(l^{2}-u^{2})^{-1}=(1-\pi u\cot(\pi u))/(2u^{2})$。恢复 $-2$ 后导数即 $\frac{2}{3}\pi u(1-u^{2})\cot(\pi u)$。在 $u=0$ 原行列式对数为零，故积分就是 (7) 的 $\mathcal{A}$，与 [Giombi–Helfenberger–Khanchandani，式 (2.23)](https://arxiv.org/pdf/2110.04268#page=12) 一致。

## 旋量的有限圆墙

为核对 (7) 使用的谱权重，给出一套固定极化的有限墙实现。只计算共同体振幅相消后的相对迹。取 $L=1$，沿用[标量圆墙](matrix.md#有限径向墙与球面谱的比较)坐标

\[
 ds^{2}=\frac{(d\rho')^{2}+d\Omega_{3}^{2}}{\sinh^{2}\rho'},\qquad
 z=2R\tanh(\rho'/2),\qquad \rho=2\operatorname{arctanh}(\epsilon/(2R)).
\]

先在固定 $\rho$ 用墙 Dirac 算子平方的热调节 $\exp(-a^{2}n^{2}\sinh^{2}\rho)$ 取局域重整化，再送 $\rho\downarrow0$。最后才做 (9) 的大球极限。以下计算针对这一调节和边界核，不自动赋予任意抽象矩阵流一个满足题设的场论实现。

### 径向解与归一化

取 $0<q=2\eta<1$。提出 $\Psi=(\sinh\rho')^{3/2}\psi$ 后，径向方程为

\[
 (\gamma^{\rho'}\partial_{\rho'}+\not{D}_{S^{3}}+\eta/\sinh\rho')\psi=0 .
\]

在 $\gamma^{\rho'}$ 本征基中，取球算子两非对角块为 $i\sigma n$，$\sigma=\pm1$。写 $\psi=(u,-i\sigma w)^{T}$，$M=\eta/\sinh\rho'$。则正则支满足

\[
 u'=-Mu-nw,\qquad w'=Mw-nu,\qquad
 u,w\sim e^{-n\rho'}\quad(\rho'\to\infty).
\]

固定 $\psi_{+},\bar{\psi}_{-}$ 的极化，在未对称化的一阶体作用上加 $-\int\bar{\psi}_{-}\psi_{-}$，恰好消去自由变分 $\delta\psi_{-}$ 的边界项。壳上二次型遂为 $i\sigma w/u$。用相对半径 $R$ 的源归一化 $\psi_{+}(\rho)=R^{3/2}(R\sinh\rho)^{-\eta}X/\sqrt{a_{q}}$，共轭极化同样缩放，得到 $i\sigma R^{-q}k^{\rho}_{q}(n)$，其中

\[
 a_{q}=2^{-q}\frac{\Gamma(1/2-\eta)}{\Gamma(1/2+\eta)},\qquad
 k^{\rho}_{q}(n)=\frac{(\sinh\rho)^{-q}}{a_{q}}\frac{w(\rho)}{u(\rho)}.
 \tag{10}
\]

这里 $R^{3/2}$ 与积分测度从单位球到半径 $R$ 的缩放配对。$X$ 可为 (6) 中某行的线性组合。局域耦合也在相同的重标度变量中给定。$q=0$ 直接有 $w=u$，局域 $q=1$ 取 $k^{\rho}_{1}=n$。

由 $u''=[n^{2}+(\eta^{2}+\eta\cosh\rho')/\sinh^{2}\rho']u$，令 $x=\operatorname{sech}^{2}(\rho'/2)$，代入可验正则解正比于

\[
 x^{n}(1-x)^{-\eta/2}
 {}_{2}F_{1}(n,n+1/2-\eta;2n+1;x).
\]

在 $x=1$ 用[连接公式](https://dlmf.nist.gov/15.8.E4)，$(\rho')^{1+\eta}$ 支系数除以 $(\rho')^{-\eta}$ 支系数为

\[
 2^{-1-2\eta}
 \frac{\Gamma(-1/2-\eta)\Gamma(n+1)\Gamma(n+1/2+\eta)}
      {\Gamma(1/2+\eta)\Gamma(n)\Gamma(n+1/2-\eta)}
 =-\frac{n a_{q}}{1+2\eta}k_{q}(n).
\]

代入 $w=-(u'+Mu)/n$，得到 $k^{\rho}_{q}(n)\to k_{q}(n)$。

### 两个频区的一致控制

令 $t=n\rho,\ \xi=\rho^{2}$。所需的两种展开为

\[
 \frac{k^{\rho}_{q}(n)}{n^{q}}=F_{q}(t)+n^{-2}G_{q}(t)+O(n^{-4})
 \quad(t\leq1),\qquad
 \rho^{q}k^{\rho}_{q}(n)=\mathcal{K}_{q}(t,\xi)\quad(t\geq1).
 \tag{11}
\]

第一式中 $F_{q}>0$，$F_{q}(0)=1$，$G_{q}(0)=b_{q}$，两函数按正幂趋于零点值。第二式中 $\mathcal{K}_{q}$ 对 $\xi$ 从右光滑，是关于 $t$ 的零阶正符号，有从常数开始的整数逆幂渐近。局域 $q=1$ 例外，$\mathcal{K}_{1}=t$ 为一阶。

对低频，设 $v=n\rho'$，$h=n^{-2}$。二阶方程的势去掉 $\eta(1+\eta)/v^{2}$ 后在原点对 $v^{2},h$ 解析。给正则解选定归一化后可写作

\[
 v^{-\eta}\left[f_{-}(v^{2},h)
 -\frac{a_{q}}{1+2\eta}\frac{k_{q}(n)}{n^{q}}\,v^{1+2\eta} f_{+}(v^{2},h)\right],
 \qquad f_{\pm}(0,h)=1 .
\]

两组偶级数递推分母为 $2j(2j\pm(1+2\eta))$，$j\geq1$，故在 $0<2\eta<1$ 均非零。$h=0,k_{q}(n)/n^{q}=1$ 时 $u,w$ 正比于 $\sqrt{v} K_{1/2+\eta}(v),\sqrt{v} K_{1/2-\eta}(v)$。由原点级数及其余紧区间上的参数连续依赖，(10) 除 $n^{q}$ 后对 $h$ 和 $k_{q}(n)/n^{q}$ 在极限附近一致光滑。具体地，$u'+Mu$ 消去 $v^{-\eta}$ 领先项的导数，第一支余项在归一化比中始于 $v^{1-2\eta}$，第二支给出 $v=0$ 处的 $k_{q}(n)/n^{q}$。用 $k_{q}(n)/n^{q}=1+b_{q}n^{-2}+O(n^{-4})$ 即得第一式，且

\[
 F_{q}(t)=\frac{t^{-q}K_{1/2-\eta}(t)}
                    {a_{q}K_{1/2+\eta}(t)} .
\]

同一论证对任意固定的 $t$ 上界成立。

对高频，取 $y=\rho'/\rho\geq1$，$f=(u-w)/(u+w)$，$M_{\xi}(y)=\eta\sqrt{\xi}/\sinh(\sqrt{\xi}\,y)$。由一阶方程得到

\[
 f(y)=\int_{0}^{\infty}e^{-2tr}M_{\xi}(y+r)(1-f(y+r)^{2})\,dr,\qquad
 \mathcal{K}_{q}(t,\xi)
 =\frac{1}{a_{q}}\left(\frac{\sqrt{\xi}}{\sinh\sqrt{\xi}}\right)^{q}
       \frac{1-f(1)}{1+f(1)} .
\]

因 $\|M_{\xi}\|_{\infty}\leq\eta<1/2$，第一式在 $\|f\|_{\infty}\leq1/2$ 的球内为压缩，压缩常数至多 $\eta/(2t)$，故 $\mathcal{K}_{q}$ 一致正。任意固定阶 $\partial_{\xi}^{j}$ 和任意有限次 $y$ 导数作用于 $M_{\xi}$ 后，绝对值由 $C_{j}(1+y)^{2j}$ 控制。与[标量式 (24)](matrix.md#两个一致展开)的加权压缩相同，取 $(H+y)^{2j}$，$H$ 足够大时线性化的带权范数至多 $\eta/(2t-2j/H)<1$。低阶乘积的权重次数相加，差商极限可将目标权重再增大两次幂控制大 $y$ 尾部。对核微分及逐次迭代遂给 $\partial_{t}^{k}\partial_{\xi}^{j}f(1)=O(t^{-1-k})$，每次迭代误差再改善一阶。对有限次迭代在 $r=0$ 作 Taylor 展开即得任意阶的符号估计。比较两个频区可取 $F_{q}=t^{-q}\mathcal{K}_{q}(t,0)$，$G_{q}=t^{2-q}\partial_{\xi}\mathcal{K}_{q}(t,0)$。

### 墙迹有限部

把 (8) 提出 UV 主项，余下每个单项都带 $\Delta=Q_{+}-Q_{J}>0$，以及因子

\[
 R^{\Delta}n^{-\Delta}U_{n}^{\rho},\qquad
 U_{n}^{\rho}=\frac{\prod_{j\in J}(k_{q_{j}}^{\rho}/n^{q_{j}})}
                         {\prod_{q}(k_{q}^{\rho}/n^{q})^{m_{q}^{+}}}.
\]

在 $t\geq1$，$U_{n}^{\rho}$ 是 $t^{\Delta}$ 乘至多零阶符号。因为高频阶数只取 $0,1$，任何非零项中 $q=1$ 行数不超过 UV 基底的该行数。同一性质对单项乘积成立，$\Delta$ 改为总差。故 (11) 恰给[标量圆墙单项估计](matrix.md#带墙的单项求和)所需的低频 $O(n^{-4})$ 与高频 $t^{\Delta}\rho^{4}$ 乘零阶符号的余项。

具体地，对 $d_{n}=n^{2}-1/4$ 分别取标量式 (25) 的 $j=2,0$，对 $n^{-2}G$ 还需 $j=-2$，后者在低频绝对可和。把其中 $\zeta(s+\Delta-j)$ 换为 $\zeta(s+\Delta-j,3/2)$。半整数格的远端 Euler–Maclaurin 估计不变，因远端分割函数在原点的所有导数为零。于是与无墙谱值相比，非衰减差只来自 $R^{\Delta}\rho^{\Delta-j-1}$ 乘 $\rho$ 的偶幂级数及 $\Delta=j+1$ 的局域对数，均对应 $R^{3}$ 或 $R$。复系数只在对数展开后取实部。对固定 $R$ 去掉有限个低模后，对数内部偏离一的量为 $O_{R}(n^{-\delta_{+}})$ 或高频的 $O_{R}(\rho^{\delta_{+}})$ 零阶符号，故展开到 $(k+1)\delta_{+}>3$ 后尾项可传到无墙结果。单独一个固定点行用 $\log(k_{q}^{\rho}/n^{q})$，其高频在 $q<1$ 时允许 $-q\log t$，同一估计仍成立。逐模常数乘 $\zeta(-2,3/2)-\zeta(0,3/2)/4=0$。

这就把 (9) 的共同谱约定同这一有限墙相对积分联系起来。结论覆盖任意有限个幂和任意厄米质量混合的 (6)。它没有处理非高斯带荷混合，也没有把 (4) 的角流公式外推到强耦合。
