# 物理 Casimir 的精确频率与两点测度

对[有界模型](equation.md)的实际色共轭作用，令 $J_{ab}$ 为 $E_{ab}$ 对应的复化总生成元，$T_{ij}=J_{ji}/n$。令 $\mathcal C=\sum J_{ab}J_{ba}$，$d$ 为完整复费米种类数。设
$$
 H=H_0+\kappa\mathcal C/n,\qquad H_0=n^2 h,
$$
其中 $h$ 是任一固定自伴的色不变偶多迹。$\kappa$ 可任意大。以下公式对含相互作用的完整 CAR 热迹成立。$T$ 的矩阵范数由[配对式 (3)](../compact/pair.md)与有界占据数按秩一致控制。

## 频率恒等式

复模 $c_b$ 约定为湮灭矩阵除以 $\sqrt n$，$x_i$ 为由它们得到的 Hermitian Majorana 矩阵。则
$$
 T=\sum_{b=1}^d(I-c_b c_b^*-c_b^*c_b)=d I-\sum_{i=1}^{2d}x_i^2.
\tag{1}
$$
这是左右色生成元之差按 CAR 正规排序。对任何共轭协变的算符矩阵 $A$，即
$[J_{ab},A_{ij}]=-\delta_{ai}A_{bj}+\delta_{bj}A_{ia}$，
有精确等式
$$
  [\mathcal C/n,A]=2(A T-T A),\qquad
  \operatorname{tr}_n T A=\operatorname{tr}_n A T .
\tag{2}
$$
事实上将第一个交换子在矩阵元上展开，按 $J$ 所在的一侧分别得到
$$
 -n(TA)_{ij}+\sum_b J_{jb}A_{ib}
    -\sum_b A_{bj}J_{bi}+n(AT)_{ij}
$$
（暂未除 $n$）。把中间两项重新排序，附加项
$-\delta_{ij}\operatorname{Tr}A+n A_{ij}$ 与其负相消。第二式直接求和，或取第一式的色迹并用色迹算符的群不变性。对 $T$ 的任意函数也可在色迹内从首端移到末端，只需中间的整个字协变。

因为 $H_0,\mathcal C$ 都与 $T$ 的矩阵元对易，(2) 给出
$$
 e^{u\operatorname{ad}_H} A
     = e^{-2\kappa u T}(e^{u\operatorname{ad}_{H_0}}A)e^{2\kappa u T}.
\tag{3}
$$
固定秩外代数有限，所有 $u\in\mathbb C$ 均可。大系数只出现在两个边界谱因子，内部字的动力学按 $h$ 自身演化。

## 热跃迁的正测度

令 $\rho=e^{-\beta H}/Z$，$\tau(B)=\operatorname{Tr}(\rho\operatorname{tr}_n B)$。$H_0,\mathcal C,T$ 可在色空间乘外代数上同时对角化，$\rho$ 与三者都对易。记 $P$ 为 $T$ 的谱测度，定义
$$
 K(dx,dy)=\sum_i \tau(P(dx) x_i P(dy) x_i).
$$
这是正测度，因为在同时对角基上各项为热概率乘矩阵元模方。令 $\mu(dx)=\tau(P(dx))$。第一边缘和总质量恰为
$$
 K_1(dx)=(d-x)\mu(dx),\qquad K(\mathbb R^2)=d ,
\tag{4}
$$
使用 $\operatorname{tr}_n T=0$。对每个不为零的跃迁矩阵元，从 $x$ 态到 $y$ 态，Casimir 除以 $n$ 的能差是 $2(x-y)$，由 (2) 得到。因此有以下单侧估计
$$
 K\{y\ge x+\epsilon\}\le C_h e^{-c_h\kappa\epsilon}
                              +d e^{-\beta\kappa\epsilon}
 \qquad(\kappa,\epsilon>0).
\tag{5}
$$
证明时在该事件上，若内部 $H_0$ 的能差绝对值小于 $\kappa\epsilon$，则完整能差至多 $-\kappa\epsilon$，初始热权至多反向热权乘 $e^{-\beta\kappa\epsilon}$。按反向总质量给第二项。其余跃迁用[开链解析向量界](equation.md#实时间演化)，$\|\operatorname{ad}_{H_0}^r x_i\|\le C_h^{r+1}r!$，故质量至多 $2d C_h^2(C_h^r r!/(\kappa\epsilon)^r)^2$。取 $r=\lfloor\kappa\epsilon/(2C_h)\rfloor$ 或零即得。无需假设 $H_0$ 与各色矩阵元对易。

更一般地对任何固定协变多项式 $A$，用 $A,A^*$ 定义相应测度，右边常数允许依赖 $A$。若 $\kappa_n\to\infty$、$\beta$ 固定正，任一极限测度支撑于 $y\le x$。这是关于跃迁频率方向的结论。对于 Gibbs 密度本身，正罚项和有界的 $h$ 已由变分法给 $\langle\mathcal C\rangle/n^3=O(\kappa^{-1})$。

## 剪环关系

给出独立的约束，可供研究有限正 $\kappa$。本节额外假设所取状态序列的固定多迹矩分解，并沿其子列记极限为同一 $\tau,K,\mu$。例如可在具体的小参数区间以[全秩收缩](small.md)保证。对标量多项式设
$$
 (\mathcal U_\mu F)(y)=F(y)+\int\frac{F(y)-F(z)}{y-z}\,d\mu(z),
$$
相等点处取导数。以 $K(F,G)$ 表示 $\int F(x)G(y)\,K(dx,dy)$，不取共轭。有
$$
 K(F,\mathcal U_\mu G)+K(G,\mathcal U_\mu F)=2d\!\int F\,d\mu\!\int G\,d\mu .
\tag{6}
$$

取 $F(T),G(T)$，对 $(x_i)_{ab}$ 与 $(G(T)x_i F(T))_{ba}$ 的反对易子求和除 $n$。左边由 (2) 的色迹公式为 $K(F,G)+K(G,F)$，指所有 $i$ 合计。命中中间同种 $x_i$ 时，给 $\operatorname{tr}_n G(T)\operatorname{tr}_n F(T)$，因为两端的自由指标分别闭环。这里需注意 $F,G$ 各自有非零长度时，两环一般不能写成一个环。再计算 $G(T)=T^l$ 中某个 $T$ 的对易子，由
$$
 [(x_i)_{ab},T_{uv}]=
    (\delta_{va}(x_i)_{ub}-\delta_{ub}(x_i)_{av})/n .
$$
在总迹中第一项使两个奇环分开，取极限为零。第二项给
$-\sum_{r=0}^{l-1}\tau(T^r)\tau(F(T)x_i T^{l-1-r}x_i)$。同理 $F(T)$ 的命中项在移过中间奇字母后给交换 $F,G$ 的对应式。所有分开的环可在极限中分解。整理即得 (6)。

## 一个秩一谱移

令 $M$ 表示在 $L^2(\mu)$ 上乘以坐标的算符，$e=1$，$M_-=M-|e\rangle\langle e|$。记 $\mu_-$ 为 $M_-$ 在 $e$ 的谱测度。则
$$
 K_2(dy)=(d+1+y)\,\mu_-(dy).
\tag{7}
$$
先由 (6) 令 $G=1$，得
$K(1,\mathcal U_\mu F)=\int(d+x)F(x)d\mu(x)$。多项式满足
$$
 F(M)e=(\mathcal U_\mu F)(M_-)e .
$$
对常数成立，对乘 $x$ 的归纳步使用
$\mathcal U_\mu(xF)(y)=y\mathcal U_\mu F(y)+\int F\,d\mu$。故左式的积分变量变换把 $d+x$ 变成 $d+1+y$。$\mathcal U_\mu$ 在各固定次数的多项式上三角可逆，紧支矩确定性给 (7)。其 Cauchy 变换即 $G_{\mu_-}=G_\mu/(1+G_\mu)$。

由 (6) 取 $F=G=x$，得 $K(x,1+y)=0$。若 $v=\int x^2 d\mu(x)$，还有
$$
 \int (y+1-x)\,dK=2v,\qquad
 \int (y+1-x)^2\,dK=(2d+1)v .
\tag{8}
$$
确实 $\int x\,d\mu=0$，$(M_-+I)e=Me$ 给 $\int(y+1)^2 d\mu_-=v$，同样
$\int(y+1)^3 d\mu_-=\int x^3d\mu+v$。由 (7) 计算 $\int(y+1)^2 dK=dv+\int x^3d\mu+v$，再与第一边缘相加即可核定第二式。

## 不用一般多迹分解的版本

(6)–(8) 还可逐个最高权使用。取任一确定最高权列 $\lambda_n$，在各等型分量上取任意色不变的密度。只对 $\mu_n,K_n$ 作子列极限。因 $\operatorname{tr}_n F(T)$ 在该等型分量是标量，(6) 证明中每个切开的项若不含两个奇环，就至少含一个纯 $T$ 环。纯 $T$ 环的标量性足以把该因子取出，跨环重排误差仍按固定次数的 CAR 估计消失。这证明相同关系，并不需要全部迹矩分解。对未分块的 Gibbs 态可将有限秩测度看作这些等型测度的概率混合，沿任一弱极限的联合分布积分。特别地 (8) 的三个非平凡矩关系和 (5) 都对混合保留，(7) 中的秩一谱移则须先在每个分量计算，不能直接施于其平均测度。

(3) 还说明，若 $H_0=0$，有限逆温时有 $K(dy,dx)=e^{2\beta\kappa(y-x)}K(dx,dy)$。一般 $H_0$ 必须保留两个能量之间的额外权。在 $\kappa\to\infty$ 极限，Gibbs 原理给 $v=\lim\langle\mathcal C\rangle/n^3=0$，(4)、(8) 给 $K=d\,\delta_{(0,-1)}$。这只确定单个基本矩阵所见的规范频率，不决定 $H_0$ 在这次跃迁中的能差或完整压力。
