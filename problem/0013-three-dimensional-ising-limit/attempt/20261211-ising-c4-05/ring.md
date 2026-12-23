# 换层响应的三角不等式在立方格子图上失效

**有限图结论，ising-c4-05。** 固定任何 $0<\beta<\infty$，可取三维原格的 $\beta_c$。对带单位键、自由边界、零场的有限立方格子图，设 $m_S(x)$ 为二重覆盖中底点 $x$ 的两原像二点，$S$ 为交换边集合。存在图列和互不相交的 $A,B$，$B$ 只有一条边，使
$$
        \frac{m_{A\cup B}(x)-m_A(x)}{m_B(x)}\longrightarrow\infty,
        \qquad m_{A\cup B}(x)\longrightarrow0 .                    \tag{1}
$$
特别，$m$ 或 $\operatorname{arctanh}m$ 对换层边集合的对称差均无通用三角不等式。一般的带常数增量上盖 $|m_{A\triangle B}-m_A|\le C m_B$ 也不成立。这里没有给出固定三维临界无限格的反例。

## 构形

取水平正方形的周界环，周长 $m$ 是八的倍数。取相对的两点 $x,y$，令 $n=\lfloor m^{1/4}\rfloor$。选 $n$ 个格点 $S$，与 $x,y$ 及彼此的环距均至少 $m^{1/4}$，$x,y$ 的两条连接弧各有选点。可取近似等距并适当平移，避开四个角及其邻域。在 $S\cup\{y\}$ 的每个点附加一个与原环只共此点的小正方形。可沿所在边的水平外法线和竖直方向做单位方形，只保留环和所说各方形的键。可将 $x,y$ 取在边中点。每个小方形取远离原环的竖边。$A$ 是对应 $S$ 的这些边，$B$ 是对应 $y$ 的边。

令 $t=\tanh\beta$，$p=2t^4/(1+t^8)>0$。不交换的小方形只贡献常数。交换后在附着点的两原像之间形成两条长四的并联路径。消去路径内部，自旋乘积 $Q_z$ 的权重正比于 $1+p Q_z$。因此原双环若以 $\nu$ 记重叠律，$m_A(x)$ 恰为
$$
       \nu_A(Q_x),\qquad
       d\nu_A=Z_A^{-1}\prod_{z\in S}(1+p Q_z)\,d\nu .
$$
追加一片的精确式是
$$
 \frac{m_{A\cup B}(x)-m_A(x)}{m_B(x)}
    =\frac{\operatorname{Cov}_{\nu_A}(Q_x,Q_y)}
            {(1+p\nu_A(Q_y))\nu(Q_x Q_y)} .                         \tag{2}
$$

## 软权重下的旧环混合

使用 `a25e2032` 的[稀疏钉点环例 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/sparse-cycle-pinning.md)。
$$
 \nu=(1-\delta)\rho+\frac{\delta}{2}(\delta_{\bf+}+\delta_{\bf-}),
 \quad \delta=\frac{2t^m}{(1+t^m)^2},\qquad
                \tanh J_\rho=u=t^2 .
$$
$\rho$ 是同一个环的普通零场 Ising。旧例在观察到硬钉后计算平方。这里被动的重叠倾斜由实际原键的换层给出，不取无穷强度。

$\rho$ 下 $S\cup\{x,y\}$ 上的联合表与独立公平表之比为
$(1+u^m)^{-1}\prod_i(1+u^{d_i}Q_iQ_{i+1})$，$d_i$ 是循环相邻间距。故此比一致为 $1+O(n u^{m^{1/4}})$。$\rho$ 分量的倾斜归一化趋一，倾斜后两点均值 $a_x,a_y$ 都趋零。全正、全负两分量的后验概率为
$$
     p_\pm=(1+o(1))t^m(1\pm p)^n .
$$
二者都趋零且 $p_-=o(p_+)$，故 $m_A(x),m_A(y),m_{A\cup B}(x)$ 都趋零，最后一项可直接对 $S\cup\{y\}$ 用同一估计。

$\rho$ 倾斜后仍是带实场铁磁 Ising，内部协方差非负。三个分量间的均值协方差，是每一对分量的两后验权重之积乘两点均值差之积的和。每项非负，保留普通分量与全正分量得
$$
  \operatorname{Cov}_{\nu_A}(Q_x,Q_y)
   \ge(1-p_+-p_-)p_+(1-a_x)(1-a_y)
   \ge (1-o(1))t^m(1+p)^n .
$$
而 $\nu(Q_xQ_y)=4t^m/(1+t^m)^2$。代入 (2) 即得 (1)，且爆炸下界为 $(1-o(1))(1+p)^n/4$。$\operatorname{arctanh}$ 版本用零附近的导数趋一。
