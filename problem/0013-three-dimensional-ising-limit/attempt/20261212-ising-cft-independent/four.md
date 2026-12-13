# 非负场中截断二点的加键导数

有限铁磁 Ising 图，任意 $J_e\ge0,\ h_i\ge0$。写 $m_x=E_h\sigma_x$，$C_{xy}=\langle\sigma_x;\sigma_y\rangle_h$。$\partial_{ij}$ 指新增一枚强度参数为零的边 $ij$ 的右导数，容许原来已有该边。则
$$
      \boxed{\quad
        \partial_{ij} C_{xy}
                  \le C_{xi} C_{yj}+ C_{xj} C_{yi}.
          \quad}
 \tag{1}
$$
等价地，用截断累积量 $\kappa$，
$$
       \kappa_4(x,y,i,j)
           +m_i\kappa_3(x,y,j)+m_j\kappa_3(x,y,i)\le0 .
 \tag{2}
$$
所有点可重合，亦可对任意有限图取正壁或自由耗尽传递固定位置的式子。(2) 不把 $\kappa_4$ 单独定号。以下用 t16v [根响应的四副本变换](../20261211-tangent-uniqueness/field/cube/distance.md)与 t17z [两位计数](../20261212-ising-trace-ward/bit.md)的做法。此处不固定磁根的符号，不折叠坐标镜，两个位得到完全相同的齐次线性系统。

## 同一份无色记录

取四份独立样本，用矩阵
$$
             \frac12\begin{pmatrix}
               1&1&1&1\\
               1&1&-1&-1\\
               1&-1&1&-1\\
               -1&1&1&-1
             \end{pmatrix}
$$
得到 $T,A,B,D$，依次标作 $00,10,01,11$。每条边仍为 $J$ 乘四坐标内积的作用，场项为 $2hT$。$T$ 的均值为 $2m$，另三个均值为零。各点的无场无键先验一半是某一轴上 $\pm2$，一半是四份乘积为正的 $\pm1$。

指定 $x,y,i,j$ 四个**有编号**的腿。逐边展开，给每个乘积副本分配共同的两端颜色，另将 $2hT$ 也展开，场线颜色为 $00$。固定所有无色的边、场重数和各站先验类型。总次数（含外腿）为奇的站使该记录为零。轴站要求所见全部颜色相等，混合站要求所见颜色的异或和为零。每个允许情形的先验权重与具体颜色无关。两位各自有同一份线性约束。则可行的四个外腿的某一位取值组成线性子空间
$$
          L\subset\{u\in\mathbb F_2^4:\ \textstyle\sum u_i=0\},
$$
因为偶数枚相等颜色也有异或零。每一个可行表的内部着色数相同，等于核大小。计入两次该数及全部权重，除以原四副本配分，记得非负权重 $W$。记 $[S]$ 表 $S$ 的指标向量在 $L$ 中。四腿的任意指定颜色乘积期望就是
$$
                 \sum W[S_1][S_2],
 \tag{3}
$$
其中 $S_1,S_2$ 分别标出两位为一的外腿位置。和式对全部记录，绝对收敛。

## 把各个符号读成线性空间的类型

记 $Q=\kappa_4(x,y,i,j)$。用 $a,b,c,d$ 表这四腿的任一排列。由独立及矩阵系数，
$$
 \begin{aligned}
   E[A_a A_b B_c B_d]&=C_{ab} C_{cd}+Q/4,\\
   E[A_x A_y A_i A_j]&=\textstyle\sum_{\rm 三配对} C_{ab} C_{cd}+Q/4,\\
   E[A_a B_b D_c T_d]&=-Q/4-m_d\kappa_3(a,b,c)=:K_d .
 \end{aligned}                                                     \tag{4}
$$
末式三次乘积的同副本系数和为 $-1/2$，且不同坐标间的两点截断为零。用 (3) 得
$$
 \begin{aligned}
       Q/2&=\sum W\Big(\textstyle\sum_{ab|cd}[ab][cd]-[xyij]\Big),\\
       K_d&=\sum W[ac][bc].
 \end{aligned}                                                     \tag{5}
$$
每份 $W$ 下，(2) 的左侧是第一行括号减去对应 $K_i,K_j$ 的指标，因为其值恰为 $Q/2-K_i-K_j$。若 $[xyij]=0$ 则无分拆为两个互补对的可行表，故非正。若 $[xyij]=1$ 且有两组不同互补对均可行，则 $L$ 是整个偶子空间，第一行系数二，两个 $K$ 各一，恰消去。其余至多允许一个分拆，第一行非正。证毕。

特别地，
$$
    \partial_{ij} C_{xy}
       =\sum W\big([xi][yj]+[xj][yi]-[xy][xj]-[xy][xi]\big).
 \tag{6}
$$
$K_i$ 的两位集合可取 $xy,xj$，$K_j$ 可取 $xy,xi$，因为两个相交对的和是第三对。只有 $L$ 恰为 $\operatorname{span}\{xi,yj\}$ 或 $\operatorname{span}\{xj,yi\}$ 时有正贡献。仅能读出一条可行腿在这里不够。另一方面 $C_{xi} C_{yj}$ 在这批记录上也有非负分解，按 (4) 第一行减去 (5) 第一行的一半。两种分解在 $L=\operatorname{span}\{xi,yj\}$ 处的系数均为一。

## 尺度问题

对 $f\ge0$，有
$$
       \partial_{ij}\operatorname{Var}_h X(f)
            \le 2\operatorname{Cov}_h(X(f),\sigma_i)
                   \operatorname{Cov}_h(X(f),\sigma_j)
$$
其中 $X(f)=\sum f_x\sigma_x$。对于任意强度和有限图都成立，包括增加空间分离的弱长边。若直接应用到[温度单位](input.md)的全体近邻键，所得归一化磁化率微分上界仍有 $O(\lambda_R/u_R^2)\asymp q_R/p_R$ 的损失。需要在正贡献的交叉分拆上传递两枚相近腿的热融合，或另行构造可以代替这批键的正方向。当前未由 (1) 推出降温长度结论。

## 任取一腿的最优系数

据 t13y 指出，对任一排列 $a,b,c,d$，由同一 (5) 直接得
$$
        \boxed{\quad
             Q+2m_d\kappa_3(a,b,c)\le0 .
            \quad}
 \tag{7}
$$
逐记录看 $Q/2-2K_d$，其唯一可为正的首项来自 $L$ 为整个偶子空间，此时首项二、$K_d$ 一。任取两枚腿作平均即 (2)。若四腿全为同一站，磁化为 $m$，则 $Q=-2(1-m^2)(1-3m^2)$，$\kappa_3=-2m(1-m^2)$。让 $m\uparrow1$ 说明系数二不能缩小。

以场为参数，$Z$ 表未归一配分，(7) 即 $-Z(h)^2\kappa_3(a,b,c)$ 对任意外场坐标非减。若只动 $h_d$，因为 $Z$ 在该方向形如 $A e^{h_d}+B e^{-h_d}$，$Z^2(1-m_d^2)=4AB$ 不变，所以 $-\kappa_3/(1-m_d^2)$ 也非减。可由此从零场得到 GHS。与 [Lebowitz 1974 的 (2.3)、(2.5)](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf#page=3) 区别在于那两式直接相接给的是两枚腿的三阶项各乘二。这里不判文献优先权。
