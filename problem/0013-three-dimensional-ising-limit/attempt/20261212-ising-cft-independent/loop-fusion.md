# 同心圆接近时的首项与圈态谱权

假设同列满足 E，取[两直线 (1)–(5)](parallel-line.md)和[圈态 (4)](loop-state.md)的候选前提。$C_a$ 表半径 $a$ 的圆。存在 $\eta>0$ 使
$$
 \boxed{\qquad
       \mathcal W_X(C_1,C_{\exp t})
                =\frac{2\pi\mathcal J_X}{t}+O(t^{-1+\eta})
                                         \qquad(t\downarrow0).
      \qquad}                                                               \tag{1}
$$
因此两圆作用从大 $t$ 的能量点交换过渡到小 $t$ 的正的平行线系数。对[同心圆展开 (4)](loop-state.md)的非负谱权，
$$
       \boxed{\quad
             \log\left(1+\sum_{0<\lambda\le E}a_\lambda\right)
                        \sim 2\sqrt{2\pi\mathcal J_X E} .
         \quad}                                                             \tag{2}
$$
这里数的是圆与球面本征向量的平方重叠权，包含后裔，未把它改成初级态重数。

## 两条正多边形

先按伸缩令间隙为一，内半径 $L=(e^t-1)^{-1}$。取同角度的内接正 $N$ 边形，$N\asymp L^{2/3}$，内边长 $l=2L\sin(\pi/N)\asymp L^{1/3}$，外边略长。两圆与折线可在宽 $w=C l^2/L$ 的管内分别对齐。原线长 $O(L)$，与另一条的距离始终有固定正下界。按[圈间改键 (2)](line-limit.md)，对数作用相差至多
$$
                            C L w^{2\alpha-1}.                               \tag{3}
$$
先固定 $L$ 取格距极限才使 $L$ 增大。故不要求跨几何的格收敛速率。

对应两边相平行，线距为 $a=\cos(\pi/N)$，外段在各端多出 $l/(2L)$。取共同长度 $l$，在每一对段布置[两方圈 (4)](parallel-line.md)中的中间管，管宽为距端层距 $h$ 的小固定倍，$h\ge C_0$。这些管互离，因为各相邻段角趋于平角，距不相邻段也有相应的距离下界。对每一段取一对辅助正方形，其正对边恰为所取两段，边长 $l$，间隙 $a$，两方形朝相反方向。未对齐的端部只在距端点有界处。管内各点周围半径 $ch$ 的几何完全相同。格化取同一组微移与实际路径约定，所以按[局域积分 (3)](line-cost.md)，多边形与辅助方圈在此管内的积分和相差 $O(1+\log l)$。具体在格坐标层距 $hR$ 处每层费用至多 $C/(hR)$，起始层距为 $C_0 R$。辅助方圈管外的总作用按[任意方向版本](parallel-line.md#两个方圈)也是 $O(1+\log l)$。这里没有把格上的逐键积分作连续旋转。

多边形的管外估计如下。若最近点在某段内部，单位格厚投影层按[两线的绝对估计 (3)](parallel-line.md)付 $C/(R+hR)$。这是因为到另一条边的间隔至少固定倍 $R$，管外在大 $h$ 时横距又至少固定倍 $hR$。每段总计 $O(1+\log l)$。在某个顶点最近时，球壳从格距一至 $R$ 有 $(r/R)^{2\alpha}$ 的和，其后到半径 $O(LR)$ 只付 $O(1+\log L)$。更远用[全格尾 (1)](line-tension.md)只花常数。外段的少量多余长度各只花常数。故总误差 $O(N(1+\log L))$。所有常数对充分大的 $L$ 一致。

每份辅助方圈传至连续后，按 (5) 的欧氏及伸缩版本为 $(l/a)\mathcal J_X+O(1+\log l)$。求和及 (3) 得
$$
       \mathcal W_X(C_L,C_{L+1})
         =2\pi L\mathcal J_X+
              O\left(N(1+\log L)+L/N^2+L w^{2\alpha-1}\right).
$$
$2\alpha>1$ 使误差有正幂余量。$L=t^{-1}+O(1)$ 给 (1)。上述几何比较实际上只用同列相似变换律和带线极限，转入谱解释才需要径向构造。

## 正测度的指数估计

记 $A=2\pi\mathcal J_X>0$，给零点加权一，$Z(t)=1+\sum a_\lambda e^{-t\lambda}$。由 (1) 有 $\log Z(t)\sim A/t$。以 $e^{-t\lambda}$ 倾斜并归一，$\lambda t^2/A$ 在概率下趋一。确实对固定 $\epsilon>0$，将 $t$ 改成 $(1\pm\delta)t$ 作指数 Markov 比较，取 $\delta$ 为 $\epsilon$ 的小固定倍，两个尾均至多 $e^{-c_\epsilon/t}$。故在 $[(1-\epsilon)A/t^2,(1+\epsilon)A/t^2]$ 内撤去权至少得
$$
                  (1-o(1))Z(t)\exp((1-\epsilon)A/t).
$$
以右端点为 $E$ 得下盖，令 $\epsilon\downarrow0$。反向任取 $t$ 用 $e^{tE} Z(t)$，取 $t=\sqrt{A/E}$。于是 (2) 成立。另由凸性差商，$-\partial_t\mathcal W_X(C_1,C_{\exp t})\sim A/t^2$。
