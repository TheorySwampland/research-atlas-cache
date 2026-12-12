# 带弱二次因子的高斯配对保持正性

ising-c4-10，Lacia。下文是有限维自含的代数估计。用于[奇门的多数表决](majority.md)。目标是同时允许任意多枚一次因子和任意多枚二次因子。只比较多项式的期望，不能直接把复数因子看成正权。

## 结论

令 $G,H$ 是独立实标准正态量，$A(x)=G+\mathrm i xH$，$P_C=\prod_{j\in C}(1+\mathrm i y_j GH)$，$y_j$ 实。对有偶数个元素的标号表 $S$ 写
$$
             Z(S,C)=E\Big[P_C\prod_{i\in S}A(x_i)\Big].
$$
它是实数，因 $H$ 翻号等于取共轭。令 $0<d\le1$，$n$ 是非负偶数，$|x_i|\le 1-d$。取
$$
          \sum_{j\in C}|y_j|\le d/128,\qquad
                    (1+n)\max_{j\in C}|y_j|\le d/128 .             \tag{1}
$$
空表最大值取零。则每个 $|S|\le n$ 的偶表有 $Z(S,C)>0$。且对每枚 $a\in S$ 有
$$
 \boxed{\quad
   \left|Z(S,C)-\sum_{b\in S\setminus a}
                  (1-x_a x_b) Z(S\setminus\{a,b\},C)\right|
      \le 8\Big(\sum_{j\in C}|y_j|\Big)
                    \sum_{b\in S\setminus a} Z(S\setminus\{a,b\},C) .
       \quad}                                                       \tag{2}
$$
另对 $j\in C$，
$$
      \frac12\le\frac{Z(S,C)}{Z(S,C\setminus j)}\le\frac32,\qquad
                        Z(\varnothing,C)\le 2 .                    \tag{3}
$$
单个标号作集合差时省去花括号。

## 一次和二次的附加因子

写 $U=u_1G+u_2H$，复向量 $u$ 的欧氏范数至多一。$V$ 同样约定。用 $Z_U,Z_{UV}$ 表在同一个期望中额外乘上相应因子。证明中同时保留
$$
 \begin{aligned}
   |Z_U(I,C)| &\le 4\sum_{b\in I}Z(I\setminus b,C)
                            &&(|I|\le n+1\text{ 奇}),\\
   |Z_{UV}(S,C)|&\le 32(1+|S|/d)\,Z(S,C)
                            &&(|S|\le n\text{ 偶}).
 \end{aligned}                                                      \tag{4}
$$
两个形式 $u,w$ 的高斯配对是双线性的 $u_1 w_1+u_2 w_2$。当一次积分分部作用在某个二次因子上，只需取出 $y_j$，把 $U$ 换成 $U'=\mathrm i (u_1 H+u_2 G)$ 并从 $C$ 删去 $j$。新向量的范数仍至多一。

对 $|C|$ 归纳。为空时，$Z(S,\varnothing)$ 是完美匹配的权之和，配对 $1-x_a x_b\ge d$，(2) 精确，(3) 的第二式显然。下面的 (4) 推导在空表时不需任何更小的 $C$，同时给出归纳的起点。

对非空 $C$，先对任意 $j$ 展开该因子，以第二个 (4) 在 $C\setminus j$ 取 $U=G,V=H$，得到
$$
   \left|\frac{Z(S,C)}{Z(S,C\setminus j)}-1\right|
                       \le 32(1+|S|/d)|y_j|\le \tfrac14 .
$$
这同时证明正性和 (3)。空 $S$ 时把 $1+32|y_j|$ 连乘，上盖为 $\exp(32\sum|y_j|)<2$。

现在按上面的分部规则对 $Z_U(I,C)$ 展开 $U$。与 $A(x_b)$ 配对的绝对值至多二。含 $y_j$ 项由前一级的第一个 (4) 和本级 (3) 至多为
$8|y_j|\sum_{b\in I} Z(I\setminus b,C)$。故本级第一个 (4) 成立。改用 $U=A(x_a)$，范数至多 $\sqrt2$。具体地，
$$
 Z(S,C)=\sum_{b\ne a}(1-x_a x_b)Z(S\setminus\{a,b\},C)
   +\sum_{j\in C} y_j Z_{\mathrm i H-x_aG}(S\setminus a,C\setminus j).
$$
上一层第一个 (4) 对末项可以将常数四收紧到二。以下也记录这个收紧以核对 (2) 的数值。在 $Z_U$ 的推导中一次配对实际至多 $\sqrt2$，上一层常数即使用四，合计 $\sqrt2+8\sum |y_j|<2$。故用二乘 $\sqrt2$ 再由 (3) 付二即得 (2)。特别有
$$
                 \sum_{b\ne a}Z(S\setminus\{a,b\},C)
                                \le (2/d)Z(S,C).                   \tag{5}
$$

最后在 $Z_{UV}$ 中仍按 $U$ 作分部。配到 $V$ 的项至多 $Z(S,C)$。配到 $A(x_i)$ 后尚有一个 $V$，用第一个 (4)，再对每个 $i$ 用 (5)，总和至多 $16|S|Z(S,C)/d$。配到二次因子则由前一级第二个 (4) 及 (3) 至多为
$64\sum|y_j|(1+|S|/d) Z(S,C)$。三项之和满足第二个 (4)，完成归纳。

## 同号区间的衰减

若 $S$ 中除了至多两个例外，所有 $x_i$ 都在 $[1/2,1-d]$，由 (2)–(3) 得
$$
               Z(S,C)\le C_0 (|S|-1)!!(7/8)^{|S|/2}.               \tag{6}
$$
采用 $(-1)!!=1$。事实上迭代 (2) 的上界，每个普遍配对至多 $3/4+8d/128\le7/8$。涉及例外者至多三，一份匹配中至多两对，终点由 (3) 给二。这给出绝对常数 $C_0$。所有非例外 $x_i$ 都在负的对应区间也一样。
