# 形式梯度足以给出解析势和长度估计

本页是独立的有限维引理。其用途是允许逐阶计算的球面配分函数仅为形式幂级数。这里没有断言形式级数本身收敛。

## 命题

设 $f:(\mathbb R^m,0)\to(\mathbb R^m,0)$ 为实解析芽，$\widehat H,\widehat G$ 为形式幂级数，分别取实值和实矩阵值。若
$$
              \widehat H(0)=0,\qquad
              \nabla\widehat H=\widehat G f ,                      \tag{1}
$$
则存在一个实解析函数芽 $H$，$H(0)=0$，满足
$$
            |\nabla H(x)-\widehat G(0) f(x)|
                        \le C |x|\,|f(x)|.                         \tag{2}
$$
特别是若 $\widehat G(0)$ 的对称部分正定，存在 $c,C>0$、$1/2\le p<1$ 使近原点
$$
        \nabla H\cdot f\ge c|f|^2,\qquad
         |H|^p\le C |f|,\qquad |\nabla H|\le C|f|.                  \tag{3}
$$
允许 $f$ 的零点集奇异且非孤立。式 (2) 不能只用固定阶 Taylor 多项式替代，在零集附近平衡的是 $|f|$ 自身。

## 先作整闭包

令 $R=\mathbb R\{x\}$，$\widehat R=\mathbb R[[x]]$，$\mathfrak m=(x)$，$J=(f_1,\ldots,f_m)$，$I=\mathfrak m J$。$f$ 恒零时取 $H=0$ 即可。否则
$$
                      \widehat H\in\overline{I\widehat R}.          \tag{4}
$$
横线表理想整闭包。按 [Huneke–Swanson 命题 6.8.4][valuation]，只须检查支配 $\widehat R$ 的离散秩一赋值环。给定这样的赋值，完备化并取含 $\mathbb R$ 的系数域 $k$ 后，可视作到 $k[[t]]$ 的代入 $x_i\mapsto x_i(t)\in t k[[t]]$。这里用等特征零的初等结构。取剩余域对 $\mathbb R$ 的超越基，任取提升，非零多项式的剩余类非零。余下代数扩张可分，逐个根按 Hensel 引理提升，再用极大延拓得到系数域。以一致化参数逐次展开即得表示。代入在极大理想拓扑连续。

沿此代入用 (1) 和链式法则，有
$$
   \operatorname{ord}_t\frac{d}{dt}\widehat H(x(t))
        \ \ge\ \min_i\operatorname{ord}_t f_i(x(t))+
                \min_i\operatorname{ord}_t x_i(t)-1 .
$$
常数项为零且特征零，得 $\operatorname{ord}_t\widehat H\ge\operatorname{ord}_t I$，即 (4)。

由 (4) 有一枚首一整关系，次数为 $l$，第 $j$ 个系数是一组 $I^j$ 的固定有限生成元的形式线性组合。将这些组合的系数及 $\widehat H$ 都视为未知量，关系是无微分的解析方程。由 [Artin 逼近定理，Rond 综述定理 2.1][artin]，对任意 $N$，有解 $H_N\in R$ 与 $\widehat H$ 模 $\mathfrak m^N$ 相等，且满足同型整关系，故 $H_N\in\overline I$。需要未知量在原点为零的版本可先减去形式常数项。由 Noether 环 $\widehat R$ 中理想的极大理想进闭性（对商模用 Krull 交定理），
$$
                         \widehat H\in (\overline I)\widehat R .    \tag{5}
$$
这一步只用整关系，无须对形式微分方程应用 Artin 定理。

## 含导数的部分变为普通线性系统

取 $\overline I$ 的有限生成元 $a_1,\dots,a_l$，现在 $l$ 只计生成元数。由每个 $a_i$ 的整关系，在一个共同实邻域内
$$
                          |a_i(x)|\le C |x|\,|f(x)|.                 \tag{6}
$$
确实整关系第 $j$ 个系数的绝对值至多 $C_j (|x|\,|f(x)|)^j$，用标量首一多项式的根界即得。由 (5) 写 $\widehat H=\sum \widehat h_i a_i$。则 (1) 给
$$
           \sum_i \widehat h_i\nabla a_i
                 =\widehat G f+\sum_i a_i\,\widehat r_i ,
                         \qquad \widehat r_i=-\nabla\widehat h_i .
$$
把 $\widehat h_i,\widehat G,\widehat r_i$ **独立**视为未知量，得到有限个无微分解析线性方程。再次作 Artin 逼近，得解析解 $h_i,G,r_i$，$G(0)=\widehat G(0)$。置 $H=\sum h_i a_i$，则
$$
              \nabla H=G f+\sum_i a_i(r_i+\nabla h_i) .
$$
无需 $r_i=-\nabla h_i$。最后一项由 (6) 付清，证得 (2)。

若对称部分正定，(2) 给 (3) 两侧的梯度估计。对 $H$ 用 [Łojasiewicz 梯度不等式][gradient] 得 $|H|^p\le C|\nabla H|$，必要时提高 $p$ 到 $1/2$，即余下一式。$H$ 恒为零时由定号知 $f$ 也为零。

[valuation]: https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf#page=154
[artin]: https://arxiv.org/pdf/1506.04717#page=15
[gradient]: https://arxiv.org/abs/1708.09775
