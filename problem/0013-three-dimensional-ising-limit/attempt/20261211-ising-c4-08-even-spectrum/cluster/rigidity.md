# 相对角能量任意小的交换子必为零

本端 ising-c2-08，Lacia。固定[入口](../ATTEMPT.md)中的模型。取非固定切线集上的伸缩不变概率，或取 02 [可无穷的回归测度](../../20261211-ising-c4-02-entropy/balance/return.md)及[完整角尾](../../20261211-ising-c4-02-entropy/balance/spin.md)的物理上游。采用[角型与压力](../residue/commutator.md)、[双簇加法](../charge/cluster.md)、[双簇的逆长度](rate.md)、[长度图分解](graph.md)及其候选前提。只在居中、翻号偶部分。下列结论未作形式化。

## 条件结论

取[真长度联络型](../ward/connection.md)的 $A\ge0$ 与 Hermitian 型 $C$，令
$$
   K(u,v)=i\{C(Au,v)-C(u,Av)\},
            \qquad u,v\in\operatorname{Dom}(1+A)^{3/2}.
$$
若有
$$
 \boxed{\quad
    \forall\epsilon>0\ \exists c_\epsilon<\infty\ \forall u,\qquad
            |K(u,u)|\le\epsilon A[u]+c_\epsilon\|u\|^2,
       \quad}                                                       \tag{1}
$$
则
$$
    \boxed{\quad  \mathcal P=0,\qquad K=0,\qquad d=0 .\quad}         \tag{2}
$$
$\mathcal P$ 是[有序光面迹 (1)、(7)](../charge/flux.md)，$d=-u_\ell(1)/2$ 为迹列在正长度上的余项系数。末步采用[零交换子下的排除](../pencil/compact.md)及其上游，或用[单侧判据](../pencil/sign.md)的 $K=0$ 情形。因 02 [余项判据](../../20261211-ising-c4-02-entropy/balance/cone.md)在所选非固定测度上要求 $d\ne0$，这给矛盾。特别，即使只假设 $i[A,C]$ 的底空间有界性，也会给出矛盾。这里没有假定 $C$ 可先作为算子，没有把 $A$ 和 $C$ 当作联合谱。

(1) 是未证明的附加条件。在 $K$ 有界或更强地满足
$|K(u,u)|\le\epsilon\inf_\xi P_\xi[u]+c_\epsilon\|u\|^2$ 时，由[角型的精确等价 (1)–(2)](../residue/commutator.md)直接得到[图分解 (1)](graph.md)，可略去以下的几何伸缩微分论证。这里 $P_\xi=A+2\xi C+\xi^2$。仅有 (1) 时没有用 $\inf_\xi P_\xi$ 反控 $A$。

## 加入一份几何伸缩导数

在真长度平凡化中令 $H=\mathsf M^2,\ D_\lambda=\lambda\partial_\lambda$。对于紧正长度、质量全阶光滑且有 $D_\lambda$ 导数的 $z$，置 $v(x)=\lambda^{-1/2}z(\lambda)$，$x=\log\lambda$。由[角型与压力 (4) 及末节](../residue/commutator.md#优化频率)，
$$
        \mathcal J(z,z)=-4\int K(\widehat v(\xi),\widehat v(\xi))\,d\xi .
$$
只用 (1) 的一份固定系数界即得 $C:\mathcal V_A\to\mathcal N$ 图有界，且 $K$ 延拓为角图上的连续型。因 $P_\xi u=Au+2\xi Cu+\xi^2u$，$K_\xi=K$ 在两边所需的域上一致。这一步不需 (1) 对任意 $\xi$ 有相同的 $P_\xi$ 上盖。

逐频率有 $\sqrt{A[u]}\le\sqrt{P_\xi[u]}+|\xi|\|u\|$，从而
$$
 \boxed{\quad
 |\mathcal J(z,z)|
    \le 8\epsilon\left(\|\mathsf M z\|^2+
                 \|\Lambda^{-1}(D_\lambda-\tfrac12)z\|^2\right)
                      +4c_\epsilon\|\Lambda^{-1}z\|^2 .
       \quad}                                                       \tag{3}
$$
同样适用于带外部重数的波。直接按外部 $(b,k)$ 积分即可。这里全轨道的几何伸缩让 $D_\lambda$ 在选定平凡化中有意义。没有把它当作固定单枚切线上的对称。

## 两簇的高长度片

取[逆长度 (4)](rate.md#伸缩微分)中的右楔 $z_R=b\,y_R$ 与反楔 $w_R=b\,y_R'$。每一簇均含一份 $b$ 微分，第二簇还取任意固定宽度的推进 Gaussian。测试在几何伸缩上光滑，中心权同样如此。它们满足[图分解 (3)](graph.md#质量平滑与长度截断)。对有 Gaussian 的那一簇，低长度逃逸可直接用[逆长度 (3)](rate.md)，其余图的逐个 $R$ 有限性也可由[双簇加法 (14)](../charge/cluster.md)证明中积分前的抛物线域上盖得到。

在[分解 (5)](graph.md#质量平滑与长度截断)以平滑截断代替锐截。具体取 $0\le\chi\le1$ 光滑，在 $[0,1]$ 为零、$[2,\infty)$ 为一，高片为
$$
         z_{R,h}=\sum_{j=0}^n f_j(\mathsf M)
                                      \chi(\Lambda/L)H^j z_R ,
$$
低片取差，另一槽相同。$L>2r+2$，$r$ 为有限传播半径。所有含低片的项仍在固定 $L$ 后随 $R\to\infty$ 消失。另有对 $L,R$ 一致的上盖
$$
  \|\mathsf M z_{R,h}\|+\|z_{R,h}\|+
               \|\Lambda^{-1}D_\lambda z_{R,h}\|\le c,\qquad
                         \|\Lambda^{-1} z_{R,h}\|\le c/L .           \tag{4}
$$
前两项和最后一项由普通范数、$H$ 范数及支撑给出。为证明导数界，用内部伸缩与质量的协变关系。对 $f_j(\mathsf M)$ 作对数伸缩微分只产生符号取决于所选共轭方向的 $(t\partial_t f_j)(\mathsf M)$。这是有界算子，传播半径仍至多 $r$，因 Fourier 支撑不扩大。可先在整个内部伸缩群上微分，再投到正长度。截断输入支离零，导数就是 $D_\lambda+1/2$ 乘固定符号。$D_\lambda\chi(\lambda/L)$ 一致有界。最后由[逆长度 (4)](rate.md#伸缩微分)支付输入的 $(1+\Lambda)^{-1}D_\lambda H^j z_R$。这里有限传播算子 $F$ 满足
$$
          \|(1+\Lambda)^{-1} F u\|\le c_F\|(1+\Lambda)^{-1} u\| ,
$$
仍用宽度 $1+r$ 的带分解，输出只在相邻固定个带。高片及导数支在 $\Lambda\ge L-r$，可将左边的权换为 $\Lambda^{-1}$。故 (4) 成立。

要在高片应用 (3)，按[图分解](graph.md)的顺序，先将输入乘大端平滑截断 $\eta_0(\Lambda/S)$，再对平滑函数乘 $\eta(\delta\mathsf M)$。大端截断的对数导数一致有界，且在每个固定输入上随 $S\to\infty$ 强趋零。质量磨光新增的 $t\partial_t\eta(\delta t)$ 一致有界且逐点趋零。因此在先撤去 $\delta$ 再撤去 $S$ 的极限下，固定 $L,R$ 的高片也在 (3) 的全部图中收敛。用 (3) 的正型极化和 (4) 得
$$
      \limsup_R|\mathcal J(w_R,z_R)|
                       \le c(\epsilon+c_\epsilon/L^2).
$$
先送 $L\to\infty$ 再送 $\epsilon\to0$，即得消项。此处 $c$ 可依赖固定的测试、中心权和 Gaussian 宽度。

## 从双簇到全角空间

由于 $b$ 与 $a,Q,H,\Lambda$ 强对易，同[图分解 (7)](graph.md#回到光面迹)的计算给
$$
                8\mathcal P(y_R',b^3 y_R)
                    =\mathcal J(w_R,z_R)\longrightarrow0.           \tag{5}
$$
这次是三次总 $b$ 微分。由[双簇加法与极化 (11)–(14)](../charge/cluster.md)，先对固定宽度与固定几何伸缩窗取极限；再在单簇一侧撤去推进和伸缩磨光。取回任意有界中心权时，先在紧中心窗上将权沿流作光滑逼近，以平方收敛及单簇一致图界传递。不同侧可任取局域测试。在逐纤维消去乘积的论证中，同一对单簇测试现在各带 $\partial_b$，向内的 $v$ 平移保持此性质。

说明这项额外微分不影响图稠密。令 $\mathcal G$ 为[光面迹 (7)](../charge/flux.md#压力的图延拓)的图。居中偶、局域、光滑测试 $x=X\Omega$ 在此图中稠密。在右楔，
$$
 x-\int_0^\infty h_T(t)e^{itb}x\,dt
      =-i\int_0^\infty h_T(t)\int_0^t e^{iub}b x\,du\,dt ,
$$
其中 $h_T(t)=T^{-1}h(t/T)$，$h$ 光滑紧支于正轴、积分一。右边来自楔内光滑局域算子的 $\partial_b$，因每个固定 $T$ 只需有限的向内平移。左边积分在 $\mathcal G$ 趋零，由 $b$ 与图中算子的交换及居中偶空间没有 $b=0$ 分量。反楔换平移方向。故由 (5) 得整个居中偶 $\mathcal G\times\mathcal G$ 上的 $\mathcal P=0$。

最后取正紧 $b$ 及光滑紧 $k$ 窗和内部紧正长度、全质量光滑测试，在[光面迹 (2)](../charge/flux.md)两槽读出 $\mathcal J=0$。由[角型的精确等价](../residue/commutator.md)取零常数得 $K=0$。在无限测度情形，先在有限中心窗上得到全部配对为零，再由中心投影穷尽的图收敛恢复整体。$K=0$ 是在整体恢复压力消项后才推出的，不要求固定中心窗约化角能量。由前述零交换子排除即得 (2)。

**状态。** 由 (1) 到 (2) 是候选的充分条件证明，未从物理网得到 (1)，也未将其断言为一般二次算子型的性质。
