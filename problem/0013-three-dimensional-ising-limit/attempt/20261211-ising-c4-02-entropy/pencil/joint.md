# 单磁预解波的联合质量自旋范围

ising-02，Lacia。采用[环带迭代 (1)–(13)](feedback.md)及其三维临界自由态模型与候选输入。读静止自旋时另用[磁角尾 (1)–(5)](../front/angular.md)的角零点。$D=\sqrt{1+M^2}$，$S$ 为静止自旋，$\mathsf J=MS$，$U_z=J_X R_z$。

## 联合图

对 $w,s\ge0$，取
$$
          w+2s<5/3,\qquad w+4s<2 .
$$
在任一实际切线 $X$ 上，对 $z\in K\Subset(0,\infty)$ 和整数 $l\ge0$，
$$
   \boxed{\quad
        \|\mathbf1_{M>0}D^w|\mathsf J|^s\kappa\,\partial_z^l U_z\|
                       \le C_{w,s,K,l}.
          \quad}                                                     \tag{1}
$$
允许的整段范围来自 $A\ge R$ 的横环重新移频，避免把两个单独上盖直接插值。

沿用环带稿的 $A,R,T$ 和磁窗 $x$，以及 (9) 的误差参数。把 (13) 细化为
$$
 \|P_{A,T}H_{\widetilde g_R}x\|\le C_\epsilon(ART)^\epsilon
               \min(1,\sqrt{AR/T})
          \begin{cases}
              A^{-5/6}R^{-1/6}, & 1\le R\le A,\\
              (AR)^{-1/2}, & A<R .
          \end{cases}                                               \tag{2}
$$
第二行即原估计，第一行中 $T\le AR$ 由 (10) 取 $e$ 充分接近 $1/2$。现在取 $T>AR$，$R\le A$，写 $L=\sqrt{T/(AR)}$。若 $L\ge A^{1/12}R^{1/6}$，直接用[有界磁点 (2)](tally.md)的 $A^{-3/4}L^{-2}$ 一项。否则取
$$
          n=(2AR)^\eta,\qquad P=\max(n,(A/R)^{1/3}L).
$$
$\eta$ 充分小时，可假定 $A\ge n^8$，因为例外的 $AR$ 有界。并且 $P\le\sqrt A$，由 $A^{1/3+1/12}R^{-1/3+1/6}\le\sqrt A$。在环带稿 (9) 的第一项得到 $A^{-5/6} R^{-1/6} L^{-1} R^{1/2-e}$，第二项至多
$$
           \sqrt n\,A^{-5/6}R^{-1/6}L^{-3/2}.
$$
末两项至多 $2A^{-5/4}$，因 $R\le A$ 及所留 $L$ 的上界，这仍为 $O(A^{-5/6}R^{-1/6}L^{-1})$。故 (2) 成立。

先对 $T$ 乘 $T^s$ 求和。因 $s<1/2$，至多付 $(AR)^s$ 和任意小正幂。对 $R\le A$ 还要和
$A^{-5/6+s}R^{-1/6+s}$，对 $R>A$ 则和 $(AR)^{-1/2+s}$。总计有界于
$$
          C_\epsilon A^\epsilon\left(A^{-5/6+s}+A^{-1+2s}\right).
$$
$\epsilon$ 可任取小。乘 $A^{w/2}$ 对 $A$ 求和即得所列范围。外变量、有限中心窗与参数补偿的解除逐项同[环带稿末段](feedback.md#全谱自旋)。在同时略高的 $w,s$ 下先取有矩消失的轴窗，再与底空间任意阶误差插值，去掉矩条件的补偿项在 $B=2^j$ 的倍率至多 $C B^{-4+w+s-2l+\delta_+}$，仍可和。由此得 (1)。

## 小质量与纯自旋

由[环带迭代 (1)](feedback.md#结论)及[磁角尾的加强步骤](../front/angular.md#讨论后的两项加强)，对任意 $s<1/2$、$s\ge0$ 有
$$
         \big\|\mathbf1_{M>0} D(|S|/D^2)^s
                              \kappa\,\partial_z^l U_z\big\|\le C .
                                                                    \tag{3}
$$
具体在所引加强步骤中，06 位置尾的指数 $\sigma$ 可取任一 $2<\sigma<3$，故允许的误差幂可任意逼近 $1/2$。角零点和最大模步骤不变，仍先对高自旋带给上盖，再略降指数作平方和。小质量段的 $\mathsf J$ 图本身没有这项推论，须使用角零点。

因而在 $W\ge s\ge0$ 且
$$
                    W+s<5/3,\qquad W+3s<2
$$
时，
$$
       \boxed{\quad
          \|\mathbf1_{M>0}D^W |S|^s\kappa\,\partial_z^l U_z\|
                                      \le C_{W,s,K,l} .
         \quad}                                                      \tag{4}
$$
确实 $M\ge1$ 时 (1) 取 $w=W-s$，$0<M<1$ 直接用 (3)。特别 $W=1$ 时允许全部 $0\le s<1/3$。若 $0\le W<s<1/2$，以 $W=s$ 的结果下调即可。所有常数仍对实际切线一致，没有从这些图推出磁压力的符号。
