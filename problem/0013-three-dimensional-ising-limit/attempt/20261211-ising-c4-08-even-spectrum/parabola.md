# 截锥在三维平均真空波上的谱支撑

采用[切线族的标准实子空间](net.md) 和 [应力平均 (1)–(2)](average.md)。候选结论，无需假定任何单个纤维有伸缩律。几何和条带比较沿用 [OpenAI 四维稿第 2 节](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/02-foundations.tex) 的方法。下文给出三维实现和低质量边界条件。与 [ising-c4-02 的截锥](../20261211-ising-c4-02-entropy/cap.md) 共用半侧模包含。这里比较平均真空谱，不用该稿的角平均式 (A)。

## 几何生成元

取未来零向量 $n,\bar n$，$n\cdot\bar n=1$，唯一的单位横向空间轴 $e$。记
$$
     x=vn+u\bar n+ye,\quad p=a n+b\bar n+ke,\quad
     p\cdot x=au+bv-ky,\quad 2ab=M^2+k^2 .
$$
令 $W=\{u<0<v\}$，$C_c$ 是在 $u<0$ 内顶点为 $(-1/(2c),0,0)$ 的未来锥部分，$c>0$。即 $-1/(2c)<u<0,\ v>cy^2/(1+2cu)$。写 $B$ 为推进生成元，使 $e^{isB}$ 实现 $v\mapsto e^s v,\ u\mapsto e^{-s}u$。$B=-\log\Delta_{H(W)}/(2\pi)$。由 $e^{isB}H(C_c)=H(C_{e^sc})\subset H(C_c)$ 于 $s\ge0$，[Longo 定理 1 与式 (8.2)–(8.5)](https://arxiv.org/pdf/2612.15727#page=2) 给一个非负自伴 $Q$ 满足
$$
   H(C_c)=e^{icQ}H(W),\qquad
   e^{isB}Qe^{-isB}=e^sQ,\qquad
   \Delta_{H(C_c)}^{-is/(2\pi)}
                   =e^{ic(1-e^s)Q} e^{isB}.                        \tag{1}
$$
取 $c=1$ 定义 $Q$，再用推进协变得到其余 $c$。沿 $v$ 的正向平移分别把两实空间送入自身，按[标准实子空间的 Borchers 定理](https://link.springer.com/article/10.1007/s00220-021-04046-6) 两模群对 $b$ 有相同伸缩，故 $Q,b$ 强对易。

在 $b>0$ 部分取横向平移及零旋转的 Weyl 表示。零旋转的无穷小坐标作用为 $u\partial_y+y\partial_v$，生成元记作 $G$，横向平移生成元 $P=-k$。采用重数版 Stone–von Neumann 分解，可写成
$$
   \widehat{\mathcal H}_{b>0}
       = L^2(\mathbb R_+\times\mathbb R,db\,dk/b)\otimes\mathcal K,
   \quad G=bY,\quad Y=i\partial_k,\quad
   (e^{isB}\psi)(b,k)=\psi(e^s b,k).
$$
这里 $G/b$ 与 $P$ 是标准 Weyl 对，推进保持两者，在 $\log b$ 变量上是平移。先按横向 Weyl 对分解，再对 $\log b$ 及推进用同一重数定理，所以不要求谱重数有限。

**公式。** 存在 $\mathcal K$ 上的非负自伴 $h$，使
$$
                             Q=b(Y^2+h).                            \tag{2}
$$
确实，设 $R=1/(2c)$。绕锥顶的零旋转由 $G+RP$ 生成，保持 $C_c$，故与 (1) 最后一个模群对易。令 $\tau=c(1-e^s)$，对相应 Weyl 酉作共轭，$e^{i\tau Q}$ 把系数对 $((1-2R\tau)\beta,R\beta)$ 送到 $(\beta,R\beta)$。固定小的 $\tau\ne0$，让 $R$ 取两个不同正值，得到整个剪切 $G\mapsto G,\ P\mapsto P+2\tau G$。相乘时中心 Weyl 相位不变，因为这个变换行列式为一且保持 $b$。由群律扩展到一切 $\tau$。$bY^2$ 实现同一剪切，故 $e^{-i\tau bY^2}e^{i\tau Q}$ 仅作用在重数上并与 $b$ 对易，是强连续酉群。按推进换元，其生成元除以 $b$ 后与 $\log b$ 的平移对易，因而为单个 $h$。取 $Y$ 靠近零的函数测试谱带给 $h\ge0$。这一论证只涉及酉群和强对易，不对两个任意无界生成元作形式相减。

由 [net (2)](net.md)，$V_r Q V_r^{-1}=Q/r$，$V_r b V_r^{-1}=rb$。外部两变量上的伸缩由 $\psi\mapsto \sqrt r\,\psi(rb,rk)$ 实现。剥去它所得 $U_r$ 与所有外部 Weyl 算子对易，只作用在 $\mathcal K$ 上。因此
$$
                         U_r h U_r^{-1}=h/r^2 .                    \tag{3}
$$

## 三类独立的质量波

在 $\widehat T\widehat\Omega$ 的时间样谱上取适配的静止系空间轴
$$
             e_z=\frac M b n-\frac pM,\qquad
             e_i=e+\frac k b n .
$$
它们都与 $p$ 正交且相互正交。故 [average (2)](average.md) 中的 $\ell,t,u$ 是适配于零方向的内部标签。此段把非对角标签 $u$ 另记为 $w$，避免与空间时间坐标混淆。这些标签的波包按 $db\,dk\,dM/b$ 计，省略共同 Fourier 常数。推进仅改变 $b$，零旋转把 $k$ 平移 $b\beta$，适配轴也被送到新适配轴。因此三个嵌入在外部两变量上均为恒等，内部给出 $L^2(dM)$ 到 $\mathcal K$ 的正交带常数嵌入 $J_\ell,J_t,J_w$。这可以先在紧含于时间样谱的光滑动量包上用静止系投影实现，再按二点等距延拓。下文取 $J_c=J_t+J_\ell/2$。若 $A=0$，省略零标签。应力随伸缩的三次量纲和 $M^{-2}$ 给
$$
                 U_r J_j f=J_j\big[\sqrt r f(r\,\cdot)\big].       \tag{4}
$$
例如体场点波被乘 $r^3$ 再换位置，静止系的 $M^2$ 占两次，留下联合 $(k,M)$ 变量上的酉伸缩因子 $r$。外部 $k$ 取走 $\sqrt r$，剩一份 $\sqrt r$。

在各标签上，以下标量参考波的局部实空间嵌入物理实空间 $H(C_c)$，同样适用于 $W$。参考点波指 $M^j e^{ip\cdot x}$，以实紧支测试积分。
$$
 \begin{array}{c|ccc}
    \text{嵌入}& J_c & i J_w & J_\ell,\ J_t\\ \hline
    j&0&1&2
 \end{array}                                                       \tag{5}
$$
理由如下。$\Theta=-M^2\ell$，$T_{nn}=b^2 c_T$，$b^2 M^2 t=M^2 T_{nn}+b^2\Theta/2$。又 $q=b e+k n$ 给 $T(n,q)=b^2 M w$。这些对应实微分算子，奇阶的一处虚相位由 $i J_w$ 支付，整体实负号不影响实空间。去掉 $b^2$ 只需沿正 $v$ 的半直线。若 $\rho$ 光滑、实、支在 $(0,1)$ 且积分一，以 $\rho_L(v)=L^{-1}\rho(v/L)$。把测试换成 $(1-\rho_L*_v)^2$ 作用后的函数，其 $v$ 零次和一次矩均为零，故两次原函数仍紧支，且只向正 $v$ 延伸，保留区域。波在 $L\to\infty$ 时按 $b>0$ 和支配收敛趋回原波。这就用[实时间从属 (2)](operator.md) 得到嵌入。此处只对波作一次除法，未构造 $M^{-2}\Theta$ 的局部算子。

## 一维质量算子

记 $\mathcal H_j$ 依 $j=0,1,2$ 分别为[余弦、正弦、三半阶核](tail.md) $\mathcal C,\mathcal S,\mathcal H$，以 $h_j=\mathcal H_j r^2\mathcal H_j^*$ 定义自伴算子，内侧 $r$ 为长度变量。其微分式是
$$
                     h_j=-\partial_M^2+j(j-1)/M^2 .
$$
核直接求二阶导即得。前两项分别取 Neumann、Dirichlet 边界。$j=2$ 时 $M^2$ 乘偶光滑衰减波的边界项也消失。具体在此类波上，将微分移到核上，所得函数仍平方可积，故变换后乘 $r^2$ 仍可积于平方范数。$j=0,1$ 的相同论证分别使用偶、奇延拓。

取 $Q_j=b(Y^2+h_j)$，它在参考标量空间上把实楔波送到截锥波，
$$
                      H_j(C_c)=e^{ic Q_j}H_j(W).                    \tag{6}
$$
验证时先取 $\Im x$ 为未来类时的管点，
$$
   Q_j(M^j e^{ip\cdot x})=
    [2u^2 a-2u k y+b y^2-2i(j+1)u]M^j e^{ip\cdot x}.
$$
这是对 $k,M$ 分别求两次导数。$b\to0$ 时因 $\Im x$ 严格类时，$k,M$ 有 $\exp[-c(k^2+M^2)/b]$ 衰减，且乘回 $b$ 后无不受控的逆幂。微分方程沿
$$
  (u,y,v)\longmapsto (\gamma u,\gamma y,v+c\gamma y^2),\qquad
                   \gamma=(1-2cu)^{-1}
$$
积分，波权为 $\gamma^{j+1}$。此曲线保持未来管，直接把虚部代入 $2\Im u\Im v-(\Im y)^2$ 即得它乘 $|\gamma|^2$。于是算子域内解的唯一性给点波等式。对紧含楔内的光滑窗取实边界，变换及其逆在相应紧集上均无奇点。边界可用对实坐标分部积分验证，变换后的相位梯度为可逆复 Jacobian 的转置乘 $p$，在紧集上一致下盖 $c|p|$，指数模不超过一，故对动量有任意次衰减的一致上盖。实映射把 $W$ 双射到 $C_c$，这证明 (6)。

$H_j(W)$ 的模群为同一推进。在标量波上可直接作半圈延拓。实楔测试向量 $\psi$ 满足 $e^{-\pi B}\psi=J\psi$，$J$ 为 $k\mapsto-k$ 后复共轭。事实上对 $0<\theta<\pi$ 作虚推进，紧支楔测试的动量积分由严格未来虚部控制；接近两边界用上一段分部积分。对有限推进谱带用全纯唯一性，再解除谱带，即得所述闭图关系。实楔测试复张成稠密，来自正能量管域唯一性。它又在实推进下不变，故用推进参数的高斯卷积并以有限和逼近，可知此复张成是 $e^{-\pi B}$ 的核。对图取反线性对合 $Je^{-\pi B}$ 的不动部分即得标准实空间和所求模群。

## 投影比较

给 (5) 的任一非零嵌入除以其范数，使其为等距 $J_*$。它交织推进，且 $J_* e^{iQ_j}H_j(W)\subset e^{iQ}H(W)$。于是
$$
         \mathbf1_{(L,\infty)}(Q)J_*\mathbf1_{[0,L]}(Q_j)=0 .
$$
这里使用 [OpenAI 第 2 节 Strip comparison](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/02-foundations.tex#L609-L698)。简证是令 $Z=e^{-iQ}J_*e^{iQ_j}$，它将参考实楔送进目标实楔。对 $e^{is B}Z e^{-is B_j}$ 作上半条带延拓。虚部 $\pi$ 处由 Tomita 图关系给两端模共轭夹着的 $Z$，也是收缩。先在两个有界推进谱带间用三线定理，再用稠密性。变量换为 $\zeta=e^s$，对 $Q,Q_j$ 的有界谱带之间，边界解析唯一性给上半平面矩阵元 $e^{-i\zeta Q}J_*e^{i\zeta Q_j}$。在 $\zeta=ir$ 处取源端不超过 $L$、目标端至少 $L+\epsilon$ 的带，以指数 $e^{r\epsilon}$ 分离两端，令 $r\to\infty$ 得零。

因 $J_*$ 在 $b,Y$ 上为恒等，用有理 $L$ 同时分解，再剥去公共的正数 $b$ 和标量 $Y^2$，得到
$$
       \boxed{\quad
       \mathbf1_{(R^2,\infty)}(h)J_j\,\mathcal H_k F=0
         \qquad\big(\operatorname{supp}F\subset[0,R]\big).\quad}    \tag{7}
$$
这里 $J_j$ 指 (5) 的任一嵌入，$k$ 为该列的指数。可先在几乎处处的一个外变量对上取全部有理门槛，以投影单调极限取得任意内部半径。相位和规范常数可去掉。

(3)、(4)、(7) 证明了[一维余项 (1)–(2)](tail.md) 的全部输入，其中 $\Lambda=\sqrt h$。这里是截锥模生成元给出的 $h$。若另构造有界光线读数的二阶矩 $\kappa\le h$ 并证明强对易，亦可将 (7) 传给 $\kappa$。这一额外步骤以及 $h$ 的三次插入表示均未在本页假定。
