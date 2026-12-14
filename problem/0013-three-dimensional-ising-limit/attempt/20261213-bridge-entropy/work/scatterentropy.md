# 后验转移正是积分相对熵对分频报告率的曲率

## 1　有限维的非线性不等式

设 $Z$ 为中心有界实向量，坐标方差 $u_i$。对独立标准 Gaussian $N_i$ 和 $a_i>0$，令 $Y_i=\sqrt{ta_i}Z_i+N_i$，$C_{ij}$ 为给定全部 $Y$ 后的随机协方差。用自然对数，定义
$$
 \mathcal E(a)=\int_0^\infty
      D\left(\mathcal L(Y)\,\middle\|\,\bigotimes_i
           N(0,1+t a_i u_i)\right)\frac{dt}{t^2},
 \qquad w_{ij}(a)=\int_0^\infty E C_{ij}^2\,dt .
$$
参照是独立的匹配方差 Gaussian，未用联合协方差去白。下面的有限维恒等式不需要任何 Ising 输入。
$$
 \begin{split}
   &\mathcal E\ge0,\qquad \mathcal E(ca)=c\mathcal E(a),\qquad
                              \sum_j w_{ij}(a)a_j=u_i,\\
   &\boxed{\quad
      -D^2\mathcal E(a)[v,v]=
       \frac14\sum_{i,j} w_{ij}(a)a_i a_j
           \left(\frac{v_i}{a_i}-\frac{v_j}{a_j}\right)^2 .
           \quad}                                                   \tag{1}
 \end{split}
$$
故积分熵是凹的。特别地增加两组独立报告的精度率给出超可加性 $\mathcal E(a+b)\ge\mathcal E(a)+\mathcal E(b)$。若 $w_{ij}>0$ 的图连通，零曲率方向恰为整体变时。

证明。密度中的相对熵等于
$\frac12\sum_i\log(1+t a_i u_i)-I(Z;Y)$。在第 $j$ 槽再开精度 $\epsilon$ 的独立报告等同于精度相加，因两报告正交旋转后多出一维独立纯噪声。给定原报告，新增信息为 $\epsilon C_{jj}/2+o(\epsilon)$，新增第 $i$ 个后验均值的均方改变量为 $\epsilon C_{ij}^2+o(\epsilon)$。直接展开标准白坐标 $z$ 的似然 $\exp(\sqrt\epsilon z Z_j-\epsilon Z_j^2/2)$，一次均值增量为 $\sqrt\epsilon z C_{ij}$。信息由相对于白噪声的条件 KL 减混合 KL，前者为 $\epsilon E[Z_j^2\mid Y]/2$，后者首项为 $\epsilon E[Z_j\mid Y]^2/2$。有界性给带 Gaussian 权的统一 Taylor 余项。故
$$
     \partial_{a_i}I=\tfrac t2 E C_{ii},\qquad
     \partial_{a_i}\partial_{a_j}I=-\tfrac{t^2}2 E C_{ij}^2,\qquad
       -\partial_t E C_{ii}=\sum_j a_j E C_{ij}^2 .
$$
最后一式积分，使用 $E C_{ii}\le 1/(ta_i)$，得行和及精度无穷端一致尾。零端被积 KL 为 $O(t^2)$，其一阶导亦然。无穷端 KL 至多对数，导数有界。二阶积分在两端由上面行和尾及有界性局部一致收敛。独立 Gaussian 项的负二阶积分为 $\frac12\sum u_i v_i^2/a_i$。减去 $\frac12\sum w_{ij}v_i v_j$，对称化即 (1)。零方差项自然为零。

## 2　原格上的任意实 Fourier 方向

取[随机核](scatterkernel.md)至[方向定理](scatterwalk.md)的全部候选。$X$ 任一实际切线，以 $R\to\infty$ 的原格列实现，空间盒 $D_L$ 边长 $L\to\infty$，只取整格片，二者可同时趋于无穷。自旋取题定无限体积自由态。将 $D_L$ 中的 $\sigma_i/(R^{3/2}g_R)$ 按正交格片基放进 $L^2$。记 $\Pi$ 为这些基张成的投影。取实偶光滑紧支乘子 $f(p)$，令 $T=\Pi f(D)\Pi$，$D=-i\nabla$。用 $T$ 的任意实正交特征基作为第 1 节的坐标，$v_i$ 等于相应特征值。均匀报告 $a=\mathbf1$ 的真实后验与直接报告格点等价。

**定理。** 在上述输入下有纸面候选
$$
 \boxed{\quad
    \lim\frac{-D^2\mathcal E(\mathbf1)[v,v]}{|D_L|}
       =\frac12\langle f,(I-P_X) f\rangle_{\mu_X}
       \ \in\ \left[\frac\epsilon2,\frac12\right]
                       \int W_X(p) f(p)^2d\pi(p) .
       \quad}                                                       \tag{2}
$$
这里 $P_X$ 是[方向定理的动量算子 (1)](scatterwalk.md)，非[轨道稿](scatterorbit.md)作用在紧空间上的平均。特别是**任意**局域频率扰动在连续无限体积都有统一严格下盖。无须预设一个小的乘子支撑，也允许原点。全频常数不属于这个二次空间。只断言曲率的极限，无须未减的熵本身有有限体积密度极限。

## 3　边界处不丢失平方质量

记格片坐标的后验算子为 $C$，先验为 $G$。在任意基下 (1) 给
$$
 \begin{aligned}
   -D^2\mathcal E(\mathbf1)[v,v]
       &=\tfrac14\int_0^\infty E\|CT-TC\|_{\rm HS}^2\,dt,\\
   \int_0^\infty E\|CT\|_{\rm HS}^2dt
       &=\operatorname{Tr}(GT^2).
 \end{aligned}                                                      \tag{3}
$$
第二式在特征基中用行和。设 $b$ 为 $f$ 的逆 Fourier 变换。按体积除，右端趋于
$$
     \int b(x)b(y)G_X(x-y)\,dx\,dy=\int W_X f^2 d\pi .
$$
确实格片核 $T$ 是 $b(x-y)$ 的两格平均，任意快衰减，$G$ 的核由格距截断的 $C(1+|x-y|^{-2\beta})$ 控制，去对角有切线极限。三重积分中以中点变量平均，固定相对坐标的边界比例趋零，再支配收敛。

对任意正 $t$，内区有
$$
 \liminf \frac{ E\|CT\pm TC\|_{\rm HS}^2}{|D_L|}
 \ \ge\
      \int_{\mathbb R^3} E\left|
       (C_t f(D)\pm f(D) C_t)(0,z)\right|^2 dz
 = \iint |f(p)\pm f(q)|^2 M_{t,p}(dq)d\pi(p).                     \tag{4}
$$
第一步先限制 $z$ 有界，卷积的远端由 $b$ 及[核稿 (3)](scatterkernel.md)删去，近碰撞可积。对其余相对位置用该稿第 2 节和 (5) 的全空间极限。取内区深度趋无穷而占比趋一，再放大 $z$。第二步对第二槽作 Plancherel。$CT$ 的输出为 $f(p)C_t e_p$，$TC$ 的输出为用 $b$ 卷积 $C_t e_p$。在后者的平稳二次矩谱上就是乘 $f(q)$。交换次序由该稿 (6) 和 $b\in L^1\cap L^2$ 合法，亦可先截断核再取平方极限。

对两号分别用 Fatou 积分 $t$。两个左侧极限前之和由 (3) 是 $4\operatorname{Tr}(GT^2)/|D_L|$。右侧之和由可逆和[双侧尾 (1)](scattertail.md)正好为 $4\int W_X f^2d\pi$。因而两边都无损，获得 (2)。此论证允许有限格盒边缘的后验与整空间后验相差很大，未向盒外补报额外资料。

## 4　哪一种变形已经有符号

在同一先验上，本页凹性控制改变不同频率所花的报告率。对全频一起变时只有一次齐次项。真正伸缩还改变先验和模式的空间密度。单将 $v$ 换成某个谱函数的伸缩导数仍是对报告率求导，不能据此对先验导数定号。对原位置上的非均匀报告率，(1) 还有[非线性双侧估计](scatterspace.md)。
