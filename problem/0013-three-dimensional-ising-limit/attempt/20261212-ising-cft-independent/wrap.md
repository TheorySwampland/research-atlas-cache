# 双覆盖与绕圈误差的相对上盖

用[屏蔽柱 (1)–(6)](screen.md)及其物理单位。固定普通周期 $L$，另外两周期均为 $W\asymp L^3$。先在真实格环面上工作，$x$ 传播，$y,z$ 横向。记 $F_L^W(X)$ 为归一磁横向和，$W$ 上标表示 $x,y$ 均周期。将 $z$ 周期加倍时 $X$ 与其它规格不变。以下指数上盖按[屏蔽稿](screen.md)的格距上极限读。

## 每一次加倍的精确式

取两份底图自旋 $\sigma,\tau$。无号记录、分歧域 $D$ 和一致域 $E$ 及两种实键如[四入口](four-ends.md)。记 $U_i=(\sigma_i+\tau_i)/\sqrt2$。以
$$
        S=\frac{u_R}{R^2\sqrt{A_R}}\sum_{(y,z)} U_{0,y,z},
               \qquad S_X=\tau_{(X,0,0)} S
$$
为实层读数，则 $E[S S_X]=F_L^W(X)$。写 $\mathcal W$ 为 $D$ 的实键中存在沿 $z$ 奇绕数闭路，$d_L=\Pr(\mathcal W)$。用[覆盖的分歧表示 (2)](../20261211-tangent-uniqueness/entropy/cover.md)及[同号域 (2)](../20261211-tangent-uniqueness/entropy/film.md)的有限图恒等式，有
$$
 \boxed{\begin{aligned}
   1-d_L&=\frac{Z_{W,W,2L}}{Z_{W,W,L}^2}
         =\frac{\operatorname{Tr}P_z^{2LR}}
                {(\operatorname{Tr}P_z^{LR})^2},\\
   (1-d_L)F_{2L}^W(X)
          &=F_L^W(X)-E[S S_X\mathbf1_{\mathcal W}].
 \end{aligned}}                                                     \tag{1}
$$
$P_z$ 是沿 $z$ 的平稳一步转移。两层图样在缝处交换只改 $D$ 内的键号，其实键展开恰好禁掉奇绕闭路，$E$ 的条件符号律不变。提升图上 $S$ 恰为双倍周期的归一层和，层站数加倍正好补偿 $\sqrt2$。第一式中最大特征值的幂完全消去。

给出无号记录时 $E[S S_X\mid\text{记录}]$ 非负，因为每一项是 $E$ 簇连通指示的正倍。它随 $D$ 增及 $E$ 减的联合序递减。因此按[双域的正关联](../20261211-tangent-uniqueness/box/sector.md#两种分区的单调性)，对只读 $D$ 资料的递增事件 $B$ 有
$$
            0\le E[S S_X\mathbf1_B]
                          \le F_L^W(X)\Pr(B).
 \tag{2}
$$
特别地，
$$
           0\le F_{2L}^W(X)-F_L^W(X)
                      \le\frac{d_L}{1-d_L}F_L^W(X).
 \tag{3}
$$
若无号记录上的有界函数 $Z_0$ 满足 $|Z_0|\le C\mathbf1_B$，即使它本身不单调，仍有 $|E[S S_X Z_0]|\le C F_L^W(X)\Pr(B)$。不对单份有符号自旋作递增事件比较。

## 取得指数 $m$

由[垂直迹 (6)](screen.md)，$d_L\le C W^2 e^{-m L}$，同理在每个固定加倍次数上有 $d_{2^j L}\le C_j W^2 e^{-m2^j L}$。从而对固定 $N$ 及 $0\le X\le N L$，
$$
 \begin{split}
       0\le F_\infty(X)-F_L(X)
                        &\le C_N L^C e^{-mL} F_\infty(X),\\
         F_\infty(X)-F_{2L}^W(X)
                        &=O_N(L^C e^{-2mL} F_\infty(X)).
 \end{split}                                                       \tag{4}
$$
第一式取连续极限，第二式按格上上极限。为证，先由[共同图表](period.md#大周期上的共同混合)在 $X\le NL$ 将 $F_L^W$ 换为 $F_L$，误差为 $O(e^{-cW})$。加倍固定 $j_0$ 次，使 (3) 中余下的 $2^{j_0}L$ 周期与全空间的[几何比较](period.md)绝对误差至多 $C e^{-(3+N)mL}$。这是可行的，因为 $j_0$ 可以依赖 $N$ 而 $W\asymp L^3$。从 (3) 逐步望远，$F_\infty(X)\ge c e^{-mX}$。非负性也可先让长横向与 $x$ 周期耗尽，再按 (3) 无限加倍，由全格比较收尾。由此得 (4)。

特别地，
$$
           |m_L-m|+|a_L-a|\le C L^C e^{-mL},
                       \qquad m_L\ge m .
 \tag{5}
$$
实际 $F_L(X)\le F_\infty(X)$ 对每个 $X$ 成立，故由[磁主项 (2)](screen.md)得指数方向。取 $X=N L,2N L$，使柱和全格的首项余量按相对值均至多 $C e^{-2mL}$，用 (4) 在 $2N$ 处的版本，作对数差得到 (5)。对 $x$ 无穷、横向周期为 $W,L$ 的矩形柱，(5) 也适用，再用[比较 (3)](screen.md)。没有直接把 $O(e^{-cL})$ 的几何比较换成未知更大的 $c$。

## 还需辨别的一项

为取到实际屏蔽质量首项，(1) 与 (4) 给出
$$
        F_\infty(X)-F_L(X)
           = d_L F_L^W(X) - E[S S_X\mathbf1_\mathcal W]
                       +O_N(L^C e^{-2mL} e^{-mX})
 \tag{6}
$$
在所述整个 $X$ 段。右侧两项的误差是**相对**全格长腿 $e^{-mX}$ 的。下一步将奇绕圈记录定位在短 $x$ 区间中，利用这种精度在 $X$ 的短、长两个范围之间传递。
