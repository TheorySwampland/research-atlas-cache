# 真正小正场里的单磁伸缩荷

Lacia，`ising-trace`。用[球外正和](flux.md)、[均匀场逐站符号](radial.md)、[实源局部比较](source.md)及相应上游，另用[正场全表赔率][mass]。$a_R=(R^3g_R)^{-1}$，$h=t a_R$，$t$ 在正紧段内，$m=m(h)\asymp g_R$。仍以零场决定的同一固定 $B$ 检验。

## 三段估计

对 $r=|x|\ge1$，有
$$
 \begin{aligned}
     A_h(x)&=-n^{\mathsf T}\operatorname{Cov}_h(B(x),\sigma_0)n
                  \ge0,\qquad n=x/r,\\
     \frac{A_h(x)}m&=A(x)+O\big(r^{-3}(r/R)^\kappa\big)
                                                 &&(1\le r\le R),\\
     \frac{A_h(x)}m&\le C R^{-3} e^{-c r/R}       &&(r\ge R).
 \end{aligned}                                                       \tag{1}
$$
$A$ 是[零场 (1)](flux.md)的正量，$\kappa>0$。特别当 $r$ 充分大且 $r\le c_0 R$ 时 $A_h(x)\asymp m r^{-3}$，可取 $c_0>0$ 足够小。

证明。$E_h B=0$。两端均先在各自半径 $c\min(r,R)$ 的盒上作给定其余全部自旋的条件均值。由[实源 (1)–(4)](source.md)及全正臂，两端费用各为 $C\min(r,R)^{-3}$、$C g_{\min(r,R)}$，可对固定小 $r$ 改用原值。远段用真实正场赔率即得，$r$ 与 $R$ 可比时无需指数估计。这也解释了为何不能直接用两个上确界为一的裸自旋乘积去支付远段。

下设 $r\ll R$。在零场下令 $U$ 为 $B(x)$ 和 $\sigma_0$ 分别投到上述小盒边界后的乘积，内积、期望逐分量计算。它为奇，支在半径 $2r$ 内，$\|U\|_\infty\le C r^{-3}g_r$，$\mathscr L(U)=\mathscr L(B(x)\sigma_0)$。给定半径 $4R$ 外的任意图样，写 $E^\eta$ 为无内场的条件律。对 $u$ 从 $4R$ 向下取二幂至 $u_0\asymp C_0r$，$C_0$ 固定充分大，令
$$
       Z_u=\exp\left(h\sum_{u\le |z|_\infty<4R}\sigma_z\right).
$$
由[有号投影 (2)][rank]，若 $Y$ 只读 $u$ 外，
$$
 \left|E^\eta[(U-\mathscr L(U)\sigma_0)Y]\right|
                      \le C r^{-3}g_u (r/u)^\zeta E^\eta|Y| .
$$
实际对 $U$ 和原点磁点的壳代表用同一估计即可，$H(Y)$ 仍读真实单磁点。指定图样以边界事件除以概率实施。对 $Y=1$ 先用 $u=4R$。再逐次用 $Y=Z_u-Z_{2u}$，由条件指数矩，
$$
                  E^\eta |Y|\le C(u/R)^{3-\gamma} .
$$
因此除以 $r^{-3}g_R$ 后，全部误差至多
$$
       C(r/R)^\zeta+
           C\sum_{u\ge u_0}(r/u)^\zeta (u/R)^{3-2\gamma}
                     \le C(r/R)^\kappa
$$
对任何足够小的 $\kappa>0$。近段 $|z|_\infty<u_0$ 尚未加场。在仍未加场时将 $U$ 换回 $B(x)\sigma_0$，严格相等。随后在该段加场，变化至多
$$
             C r^{-3}g_r (r/R)^{3-\gamma}.
$$
具体给定两个小盒外，其余近段的指数增量用一次范数，两个端各用上面的条件估计。小盒内增量从[局部实源 (3)–(4)](source.md)的未除分母上盖得到，先在 $a_r$ 单位复圆盘中用 Cauchy，再乘 $h/a_r\le C(r/R)^{3-\gamma}$。$B$ 的逐倍展开中各一次接触系数为零，所以它的未除分母上盖为 $C r^{-3}$。磁点同样用 $C g_r$。对 $\mathscr L(U)\sigma_0$ 相同。除以实分母并平均边界图样即得 (1)。这一逐环恢复避免了一次挖去大球时磁单位比的损失。

## 可直接相加的后果

对任意固定 $j>0$，有
$$
 \boxed{\quad
        \sum_{x\ne0} A_h(x)\asymp m\log R,\qquad
        \sum_{x\ne0}|x|^j A_h(x)\asymp_j m R^j .
 \quad}                                                             \tag{2}
$$
第一个对数的精度还可提高到
$$
         m^{-1}\sum_{x\ne0}A_h(x)=\sum_{0<|x|\le R} A(x)+O(1).
                                                                    \tag{3}
$$
这是 (1) 的逐环几何和。若已知 C（含[速度 (3)](speed.md)要求的 07 等候选），则由[斜率 (2)](slope.md)
$$
       m^{-1}\sum_{x\ne0} A_h(x)
                    =-\log g_R+O(1)
                    =\Delta_\sigma\log R+o(\log R).
$$
下一节把这里的有界余量提升为有极限的余量。

## 有界余量的极限

若 $X_R\Rightarrow X$ 且 $t\to t_*>0$，则 (3) 两侧之差趋于仅依赖 $X,t_*$ 的有限实数。因 (1)，只须在 $\epsilon R\le |x|\le M R$ 验证，漏项除以 $m$ 的绝对值至多 $C(\epsilon^\kappa+e^{-cM})$。硬球分界可用光滑截断，带宽按 (1) 直接支付。零场部分用[球外稿 (3)](flux.md)。带场部分，把磁点移到 $-x$，则任一光滑分离权的归一和是
$$
        \frac{g_R}{m} R^3 E_h[B(0) X_R(f)]
$$
的分量组合。$m/g_R$ 的极限按[压强稿 (7) 的证明](equation.md)只需该列的零场极限，且有正下盖。其余因子可先把场截到半径 $D R$，$D>10(M+1)$。给定原点小盒外，先将 $B$ 用该盒的有场条件期望替换，上确界 $C R^{-3}$。与 $X_R(f)$ 的乘积乘 $R^3$ 后一次范数一致有界，$D R$ 以外的变化由[实场赔率](../20261211-tangent-uniqueness/box/posterior.md)付 $O_M(D^{-\alpha})$。固定 $D$ 用光滑紧支截断；[磁各阶](mixed.md)、[局部实源](source.md)的复圆盘上盖和 Wick 给指数插入的极限。可将应力点平移到固定小概率窗，场与测试随之同移。或者直接用 [无迹稿](mixed.md) 的单锚版本。为说明第一种做法，在相对零场下的未除分母配对中，平移 $B$ 一格就等于同时平移两磁窗一格，变化乘 $R^3$ 后为 $O_{D,f}(1/R)$，由实源的复参数上盖和 Cauchy。故应力点和小概率窗的交换在小窗极限中一致合法。

在 C 成立且 $t$ 固定时，特别有
$$
     \lim_{R\to\infty}
       \left(\frac1{m(t a_R)}\sum_{x\ne0} A_{t a_R}(x)
                                  +\log g_R\right)\in\mathbb R .    \tag{4}
$$
因而由 C 到纯幂的额外要求也等价于把 (4) 的 $+\log g_R$ 换成 $-\Delta_\sigma\log R$ 后极限有限。此处每段的正贡献本来就能逐倍累积；没有从其有限阶矩推出零场迹二点的小量。

[rank]: ../20261211-tangent-uniqueness/higher/signed.md
[mass]: ../20261211-tangent-uniqueness/entropy/mass.md
