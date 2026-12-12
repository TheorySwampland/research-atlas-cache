# 磁矩平方给出的位置点过程

ising-04，Lacia。固定 [题设](../../problem.md) 的最近邻三维临界 Ising 磁切线 $X$，允许任意固定正单位。竖键为辅助作用，原格仍是单位耦合、精确临界、零场、无限体积自由态。记
$$
        P(t)=P(X,X;t),\qquad E=tP'_-(t),\qquad t>0.
$$
采用 [热力学极限](gradient/layer.md)、[双层局部矩和重叠](relative/continuity.md#有界域和自由耗尽)、[相对位移谱 (1)–(7)](relative/spectrum.md) 及其中引用的同题候选输入。以下不预设单层有尺度律，也不预设 $P$ 可微。将给出一组正量控制伸缩谱，见 [结构因子](structure.md)。

## 有限体积

取有界立方 $D$。令 $S_n$ 为 $X$ 的 $n$ 点磁矩核，$S_0=1$。在 $D$ 中抽无序有限点集 $\eta$，对称函数按下式积分，
$$
 \mathbb E_{D,t} A(\eta)
   =\frac1{Z_D(t)}
      \sum_{n\ge0}\frac{t^n}{n!}\int_{D^n}
                A(x_1,\ldots,x_n)S_n(\mathbf x)^2\,d\mathbf x .
                                                                    \tag{1}
$$
对角为零测集，点数为偶数。$Z_D$ 即两层配分，由 [报告内积 (2)](gradient/layer.md) 的白噪声混沌等距得到，也等于 $\langle e^{tV_D}\rangle$。这里两份独立场记为 $X_1,X_2$，$V_J=\int_J X_1 X_2$ 是二次极限，尖括号无下标时表示独立律，带下标 $D,t$ 时表示用 $e^{tV_D}$ 归一重权。记 $N(f)=\sum_{x\in\eta}f(x)$，$N_J=N(\mathbf1_J)$。对支在 $D$ 中的有界实测试，有
$$
 \begin{aligned}
  \mathbb E_{D,t} e^{N(f)}
       &=\left\langle
             \exp\left(t\int_D(e^f-1) X_1 X_2\right)
                                                \right\rangle_{D,t},\\
  \mathbb E_{D,t}N(f)&=t\langle V(f)\rangle_{D,t},\\
  \operatorname{Cov}_{D,t}\big(N(f),N(g)\big)
       &=t\langle V(fg)\rangle_{D,t}
            +t^2\operatorname{Cov}_{D,t}^{\rm spin}(V(f),V(g)).
 \end{aligned}                                                       \tag{2}
$$
$V(f)=\int f X_1 X_2$。只须先取阶梯函数，在 (1) 中更换逐点的系数，再由单调或有界逼近。对非负权的配分有任意固定剂量的一致上盖，有限盒求导因此合法。首式没有把 $X_1 X_2$ 当作非负随机强度。

给一枚实光滑紧支向量场 $v$，支撑在盒内部，令
$$
       L_v=\sum_{j=1}^n
             (v(x_j)\cdot\nabla_j+\tfrac12\operatorname{div}v(x_j)),
       \qquad
       R_v(\eta)=\frac{L_v S_n}{S_n} .
$$
$n=0$ 时取零，奇数阶不读。互异点的偶阶磁矩由 GKS 和严格正二点下盖为正。则
$$
 \boxed{\begin{aligned}
      \mathbb E_{D,t}R_v&=0,\\
      \mathbb E_{D,t}R_v R_w&=M_{D,t}(v,w),\\
      2\mathbb E_{D,t}R_v N(f)
                          &=-\mathbb E_{D,t} N(v\cdot\nabla f).
 \end{aligned}}                                                      \tag{3}
$$
其中 $M_{D,t}$ 是 [相对位移谱稿](relative/spectrum.md) 中送 $D$ 至无穷前的二次型。最后一式取光滑紧支 $f$。

确实，压强重权报告密度正好是单层白报告密度的平方再归一。将单层密度及其沿半 Jacobian 流的导数在白噪声下配对，第 $n$ 层分别用 $S_n,L_v S_n$，即得第二式。按 [固定盒局部微分](../20261211-conformal-locality/stress/local.md#微分)，它们的混沌范数加权平方和有限。对第一式用坐标酉换元保持范数。最后一式在平方密度的一侧作微分，另一侧将 $f$ 换成逆流拉回项，负号由此得到。也可直接用 $2 S_n L_v S_n=\sum_j \operatorname{div}_j(v(x_j) S_n^2)$。为避免碰撞边界，先用酉流的强导数，不必沿每个单独的插入点分部积分。把三式乘以点数的任意固定次幂时有关配对仍可积，由稍加大剂量的混沌范数给出。

对局部光滑对称的 $A$，若 $A$ 及沿流导数均至多按点数的固定多项式增长，同一证明给
$$
           2\mathbb E_{D,t} R_v A
          =-\mathbb E_{D,t}\sum_{j} v(x_j)\cdot\nabla_j A.          \tag{4}
$$
这里局部指 $A$ 是固定紧支光滑测试的点数积分的光滑函数。此式的作用位于点坐标，和 [报告坐标的导数](relative/spectrum.md#整空间输入和对数导数) 区分使用。

## 极限和压强

在全空间上，(1) 有唯一的局部自由耗尽极限。它平稳、各向同性、反射正，强度为 $E$。各有界集上有任意固定剂量的指数矩。对有界 $J$，例如立方，以及实 $\lambda$，
$$
              \lim_{D\uparrow\mathbb R^3}\mathbb E_{D,t}e^{\lambda N_J}
                  \le \exp(C_{t,\lambda}|J|)\quad(\lambda\ge0).      \tag{5}
$$
对于 $D_L=(-L,L)^3$ 和任意实数 $\lambda$，极限点过程满足
$$
  \boxed{\qquad
   \lim_{L\to\infty}\frac1{|D_L|}
               \log\mathbb E_t e^{\lambda N_{D_L}}
                        =P(te^\lambda)-P(t).
           \qquad}                                                  \tag{6}
$$

先说明局部极限。非负测试下阶乘矩由 (2) 首式将 $e^f$ 换成 $1+\sum z_i f_i$ 后求导，恰为 $t^k\langle\prod V(f_i)\rangle_{D,t}$，对 $D$ 非减，取固定支撑和正剂量由 [配分比上盖 (8)](gradient/layer.md) 一致有界，指数矩亦同。平移、旋转及反射保持极限，因为扩大后的作用域彼此可比较。各固定有限组点数的联合律由矩决定。局部有限性与简单性也可直接从二阶矩界读出。在 $x\ne y$，二阶阶乘矩密度至多
$$
       C_t(1+|x-y|^{-4\beta}),\qquad 1/2<\beta<3/4.
$$
这是有限格胞上对四个磁点用 Wick 和 [同、异层二点上盖](gradient/layer.md#全部格宽共用的层间二点界)，再传到任意 $D$ 而得。有限盒 (1) 的阶乘矩测度因此有共同的局部可积包络。由一阶矩紧性对点过程取局部弱极限，再由指数矩传递各阶矩，给唯一性。上述一阶矩及 [竖键总量 (3)](relative/continuity.md) 给强度。相应于任意有限组非负测试的 $V$ 矩也同时收敛，因而直接使用 (2) 不要求在已耦合的两个分布样本上重新构造乘积。

反射正性可用映射 $f\mapsto e^{N(f)}$。取 $f$ 实有界，支撑在镜面一侧的固定紧集，取镜面对称的 $D$。在 (2) 中分两半，分子中一边的指数为 $t\int e^f X_1 X_2$，另一边用对应反射。两层未耦合原场的反射正性给出正半定核。严格地，可先用互为反射的非负有限分片投影，在各自一侧做乘积测量，指数矩由 [挖洞稿的二次极限](relative/continuity.md#有界域和自由耗尽) 上盖，去掉投影再过大盒。由 (5) 及阶梯函数的幂级数可将反射正性传给多项式，进而对有限联合分布作二次稠密逼近。特别适用于中心化的 $N(f)$。

对 (6)，在包含 $D_{L+3}$ 的大立方中，只将 $D_L$ 的剂量从 $t$ 改成 $te^\lambda$。在分子和分母各去掉 $D_{L+2}\setminus D_L$ 内的作用，费用至多 $C_{t,\lambda}L^2$。再以 [分块估计 (9)](gradient/layer.md#分块的面积代价) 所用的分隔面和条件交叉比，把内、外配分拆开，费用仍为 $O_{t,\lambda}(L^2)$。该面只需绕内盒，故与外盒大小无关。外配分约去。先让外盒增长，后用 [热力学面积误差 (3)](gradient/layer.md) 处理两份内配分，得到 (6)。

## 密度没有随机常数部分

即使在 $P$ 的角点，仍有
$$
    N_{D_L}/|D_L|\longrightarrow E
                  \quad\text{于每个有限次平均及几乎处处}.            \tag{7}
$$
确实，固定 $\epsilon>0$ 时，(6) 和 $E=\partial^-_\lambda P(te^\lambda)|_0$ 允许选固定小的负 $\lambda$ 使
$$
             \Pr_t\{N_{D_L}/|D_L|\le E-\epsilon\}
                        \le \exp(-c_{t,\epsilon}|D_L|)
$$
在充分大的 $L$ 成立。因平均值本来等于 $E$，即得一次平均收敛。将大盒分片后用 Jensen 和单位片的高矩界得到所有固定有限次平均收敛。几乎处处结论还可用如下直接论证。对整数 $L$，将 $[-L,L)^3$ 分成以整数点为左下端的半开单位立方，对各块的计数应用平稳 $\mathbb Z^3$ 平均的点态遍历定理。若不使用多参数定理，对三个正负轴方向的单参数平均先在各自变换不变的部分及有界差分上验证立方平均的极限，再用二次最大不等式三次迭代作稠密延拓。极限由一次平均收敛识别。一般 $L$ 用嵌套盒和体积比趋一。这里不要求整份点过程已证明遍历。
