# 全正硬钉的相对方差及各阶误差

ising-max-04（t180），Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。以下为候选条件推导，未全链复核或形式化。独立选钉和加权选钉的关系见 09 端 [pin (1)–(4)](../../20261211-ising-c4-09/polar/pin.md)（`53cdd9c194c5`）。本稿计算相对方差各投影的首项、统一尾界和两个方向的熵，另在[次序稿](order.md)给出原格比较。格胞单位和原题求和的传递用 t16v 的 [mesh](../../20261211-tangent-uniqueness/transport/mesh.md)、[滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)、[逐点磁矩](../../20261211-tangent-uniqueness/field/point-zero.md#从场律到逐点磁矩) 和这些稿所列的上游，三稿均见 `176765b935e6`。

## 原格读数

$R\to\infty$ 取正实数，$B_i=R^{-1}(i+[0,1)^3)$。取确定正单位 $u=u_R\asymp G(0,\lfloor R\rfloor e_1)^{-1/2}$，$G$ 为原格二点，$X_R(x)=u\sigma_i$ 于 $B_i$。固定有界盒 $D$ 和 $b>0$，以下对所有支撑在 $D$ 且 $0\le f\le b$ 的可测函数一致，允许逐格换窗。记
$$
 H_i=u\int_{B_i} f,\qquad p_i=\tanh H_i,\qquad
 B=(B_i^*)_i\sim\mathbb P=\bigotimes_i\operatorname{Bernoulli}(p_i).
$$
只保留可能入选的有限个格胞。给定 $A=\{i:B_i^*=1\}$，在原零场态下计
$$
 L(A)=2^{|A|}\Pr_0(\sigma_i=+1\ (i\in A)),\qquad
 Z=\frac{L}{E_{\mathbb P} L},\qquad
 \widehat{\mathbb P}=Z\mathbb P .
$$
$L$ 也等于零场自由 FK 配置下 $2^{|A|-N(A)}$ 的均值，$N(A)$ 计与 $A$ 相交的不同簇。可先在有限自由盒对每个碰到的簇独立选一次正号，再取自由耗尽。下文只需自旋定义。以 $E_H$ 表对原格按 $\exp X_R(f)$ 倾斜后的均值，记
$$
 S_{n,R}^f(x_1,\ldots,x_n)=E_H\prod_{l=1}^n X_R(x_l),
 \qquad m_R^f=S_{1,R}^f,\qquad
 T_R(f)=u\operatorname{Var}_{\mathbb P}Z .
$$

将 $Z$ 正交展开为不同格胞的中心化入选指标的乘积。第 $n$ 阶投影的平方范数记 $V_n$，故 $V_0=1$。存在 $C=C(D,b)$ 也可依赖上列单位比较常数，使充分大 $R$ 上同时有
$$
 \begin{aligned}
      V_n &\le (C/u)^n,\\
 \left|u^n V_n-\frac{1}{n!}\int_{D^n}
                   (S_{n,R}^f)^2\prod_{l=1}^n f(x_l)\,dx_l\right|
       &\le C^n\begin{cases}
                   u^2/R^3,&n=1,\\
                   u^4/R^3,&n\ge2 .
               \end{cases}
 \end{aligned}                                                     \tag{1}
$$
滑动幂给 $u\to\infty$、$u^4/R^3\to0$。特别地，写 $\mathcal E_R(f)=\int_D f(m_R^f)^2$，便有
$$
 \begin{aligned}
 T_R(f)&=\mathcal E_R(f)+\frac{1}{2u}
            \iint f(x) f(y) S_{2,R}^f(x,y)^2\,dx\,dy
                     +O(u^{-2}+u^3/R^3),\\
 2u\,D_{\rm KL}(\mathbb P\Vert\widehat{\mathbb P})
       &=\mathcal E_R(f)+O(1/u),\qquad
 2u\,D_{\rm KL}(\widehat{\mathbb P}\Vert\mathbb P)
          =\mathcal E_R(f)+O(1/u).
 \end{aligned}                                                     \tag{2}
$$
二阶项用倾斜后的**原二点矩**，并没有减掉磁化的乘积。若只需首项，(1) 中所有高于一次的投影对 $T_R$ 共花 $O(1/u)$。

## 逐阶原格等式

按格站展开即可得
$$
 \begin{aligned}
 Z&=E_H\prod_i\left(1+(B_i^*-p_i)
                            \frac{\sigma_i-p_i}{1-p_i^2}\right),\\
 V_n&=\sum_{|S|=n}
       \left(E_H\prod_{i\in S}(\sigma_i-p_i)\right)^2
                    \prod_{i\in S}\frac{p_i(1-p_i)}{(1-p_i^2)^2}.
 \end{aligned}                                                     \tag{3}
$$
事实上 $L=E_0\prod(1+B_i^*\sigma_i)$，平均后的每一因子是 $1+p_i\sigma_i=e^{H_i\sigma_i}/\cosh H_i$。用前者除以后者，各非空子集之间正交。写 $K_R(x,y)=u^2G(i,j)$，$x\in B_i,y\in B_j$，并令 $d_R(x)=up_i$、$w_R(x)=p_i(1-p_i)/[(1-p_i^2)^2 H_i]$，$H_i=0$ 时令 $w_R(x)=1$。于是
$$
 u^n V_n=\frac{1}{n!}\int_{\rm distinct}
  \left(E_H\prod_{l=1}^n(X_R(x_l)-d_R(x_l))\right)^2
                 \prod_{l=1}^n w_R(x_l) f(x_l)\,dx_l .              \tag{4}
$$
积分域是各 $x_l$ 所属格胞两两不同的 $D^n$ 部分。这里 $\|d_R\|_\infty=O(u^2/R^3)$，$\|w_R-1\|_\infty=O(u/R^3)$。

## 不同阶共用的上盖

有 $K_R\le C_D |x-y|^{-2\beta}$，其中 $\beta<3/4$，这包括同格胞，故 $\sup_x\int_D(1+K_R(x,y)^2)dy\le C_D$。以 $L^2(\prod f(x_i)dx_i)$ 计算各项。零场的 Wick 上盖给
$$
 |S_{n,R}^f|\le e^{K_R[f,f]/2}
       \sum_{\pi}\prod_{ij\in\pi}K_R(x_i,x_j)
                    \prod_{k\text{ 单}} (K_R f)(x_k),
$$
其中 $\pi$ 遍历部分配对。将倾斜权展开，已配对的内腿保留，未配对的内腿各接一枚外场，其余外场互配，即得该式，倾斜分母至少一。带 $d_R$ 的期望只需把单腿因子加 $|d_R|$，两期望的差只留下至少一枚这样的替换。每一配对项的范数至多 $C^n$，差项多一因子 $\|d_R\|_\infty$，额外至多 $2^n$ 次选择可收入常数。部分配对数至多 $C_0^n\sqrt{n!}$，在 $e^{t+t^2/2}$ 的生成级数取 $t=\sqrt n$ 即得。故 (4) 有第一条上盖，去掉 $w_R,d_R$ 共花 $C^n u^2/R^3$。

补回两枚指定腿同格胞的误差时，若它们在一项内配为一对，平方后该对代价至多 $C u^4/R^3$。若它们没有互配，先积分它们各自的伙伴，由上面的逐行界得到 $C/R^3$。在该碰撞域上对全部部分配对使用二次范数三角不等式，再除以 $n!$，最后对碰撞腿选择求和，代价至多 $C^n u^4/R^3$。这证明 (1)，也给出 (2) 首式。

## 两个方向的熵

$L\ge1$ 由零场 GKS 与展开式，$E_{\mathbb P}L\le e^{K_R[f,f]/2}$ 由 Wick。因此 $Z\ge c(D,b)>0$。写 $Z=1+A_1+A_*$，其中 $A_1$ 是一次投影。两项均中心化且正交，$E A_*^2=O(u^{-2})$。从 (3) 及单腿界，$A_1$ 是独立中心化变量之和，每项绝对值至多 $C/u$，总方差 $V_1=O(1/u)$。故
$$
        |E A_1^3|\le C/u^2,\qquad E A_1^4\le C/u^2 .
$$
取 $F(v)=-\log v+v-1$ 或 $F(v)=v\log v-v+1$，在 $v<c$ 用 $c$ 点的四次 Taylor 多项式平滑截断延拓，使二至四阶导数在全轴有界。可取 $c<1$。由 $F(1)=F'(1)=0$、$F''(1)=1$ 得 $EF(1+A_1)=V_1/2+O(u^{-2})$。再从 $1+A_1$ 加 $A_*$，一阶交叉项 $E A_1 A_*=0$，其余由 $E |A_1|^2|A_*|+E A_*^2=O(u^{-2})$ 支付。得到 (2) 后两式。

## 传到切线

固定 $D,b$。若 $X_R$ 沿一列趋实际切线 $X$，$0\le f_R\le b$ 在 $D$ 上弱星趋于 $f$，对每个固定 $n$ 有
$$
     S_{n,R}^{f_R}\longrightarrow S_{n,X}^f\quad \text{于 }L^2(D^n),
 \qquad
     u^n V_n\longrightarrow \frac1{n!}\int (S_{n,X}^f)^2
                                      \prod_{l=1}^n f(x_l)\,dx_l .   \tag{5}
$$
$S_{n,X}^f$ 取 $X$ 在 $e^{X(f)}$ 归一改权下的原矩密度。逐点磁矩稿的分离核收敛适用于所取单位。对倾斜矩展开每个固定阶的外场因子，外变量的乘积权在乘积空间上同样弱星收敛，由有限矩形张成的稠密性。零场分离核在几乎处处趋于目标核，Wick 各配对给可积支配，故固定内变量两两互异时逐项通过。尾部正项可用把 $b$ 换成 $2b$ 后的和乘二的负幂控制，整个和由上一节部分配对的上盖控制。该上盖对内变量平方可积，故有首式。二式用 (1) 与同一弱星传递。一阶极限为 $\mathcal E_X(f)=\int f(m_X^f)^2$。

这说明不同格宽上的相对方差若有 $1/u$ 量级的主项差，高阶同抽不能独自造成它。此处不控制两张格上的一次投影先后次序。
