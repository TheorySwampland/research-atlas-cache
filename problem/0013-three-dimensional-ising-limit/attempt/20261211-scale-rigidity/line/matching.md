# 高阶连通核的配对可以避开孤立近对

题定三维临界最近邻 Ising，记 $G_{ij}=E\sigma_i\sigma_j$。以下的配对选择在任意有限零场自由铁磁图上成立。使用 c4-09 的[三阶比较 (3)][third]及 t13t 的[删图系数 (2)–(3)][delete]，上游仍按候选。后半传至三维模型时另用[严格滑动磁幂][power]与[分离点收敛][point]。

## 有限图

令 $n\ge4$ 为偶数，给顶点任意距离函数，允许不同标签落在同一站。令 $U_n=(-1)^{n/2-1}\kappa_n$。称一对标签 $i,j$ 可用，若有**第三个标签** $k$ 满足
$$
                 \min(d_{ik},d_{jk})\le d_{ij}.
$$
判断时用原来的全部标签，允许等号。则
$$
 0\le U_n(x_1,\ldots,x_n)
        \le C_n\sum_{\pi}\prod_{ij\in\pi} G_{x_i x_j},             \tag{1}
$$
$\pi$ 只取每对都可用的完美配对。没有在二阶使用这个限制。

证明时取任意最近的一对 $x,y$，再取离 $x$ 最远的另一标签 $z\ne x,y$。记余下标签集为 $S$。按[三阶比较 (3)][third]的逐系数形式，
$$
          0\preceq\partial_y C_{xz}\preceq 2 C_{xz}m_y ,
$$
$C$ 为 $-\log E e^{i\sum v_j\sigma_j}$ 的 Hessian，$m$ 为梯度。对 $S$ 中的每枚标签各微分一次再置零，有
$$
       U_n(x,y,z,S)\le
          2\sum_{A\subset S,\ |A|\ {\rm even}}
                      U_{2+|A|}(x,z,A)\ U_{1+|S\setminus A|}(y,S\setminus A).
                                                                    \tag{2}
$$
若前一因子只剩两站，$xz$ 可用，见证是 $y$。若后一因子只剩两站，$y$ 与剩余标签的配对可用，见证是 $x$。更大的因子按相同做法递归，子表内可用的配对在原表也可用。每层标签数严格下降。对同站重复标记可先把该站变量换成若干独立变量之和，故无需加上重合余项。这就得到 (1)。

## 一棵树上的可积上盖

取固定有界物理区，格距 $\epsilon=1/s$，场单位 $u_s\asymp1/g_s$。对格胞点间欧氏距离 $r$，令 $\bar r=\min(1,\max(r,\epsilon))$。按[滑动幂][power]，换到场单位的格二点至多 $C\bar r^{-2\beta}$，其中 $1/2<\alpha\le\beta<3/4$。轴距归一或固定探针规范下，常数在切线间统一。令 $\mathfrak T_n$ 为标签上的生成树。则
$$
 \boxed{\quad
       0\le u_s^n U_n(x_1,\ldots,x_n)
          \le C_n'\sum_{\tau\in\mathfrak T_n}
                        \prod_{ij\in\tau}\bar r_{ij}^{-\theta},
                \qquad\theta=\frac{4\beta}{3}<1 .\quad}           \tag{3}
$$
右边允许把每站还原为同格胞内任意物理点，只损失常数。切线分离点上同样成立，取 $\epsilon=0$。$x_i$ 在格上表示原站，$r_{ij}$ 读取 $x_i/s$ 的距离。

具体地，选用真实格胞中心距作 (1) 的距离，并取此距离的最小生成树 $\tau_0$。对于任一半径 $r\in[\epsilon,1]$，取所有边长不超过 $r$ 的图，$\tau_0$ 中不超过 $r$ 的边恰好张成其各个分量。若有分量未被张成，可用短边跨过树路径上某条更长边的切口，违反极小性。对 (1) 中任一 $\pi$，不超过 $r$ 的配对只能位于大小 $m\ge3$ 的分量内，每分量至多 $\lfloor m/2\rfloor$ 个。这一数不超过 $2(m-1)/3$，最紧的是 $m=4$。因此
$$
         \#\{ij\in\pi:r_{ij}\le r\}
            \le\tfrac23\#\{ij\in\tau_0:r_{ij}\le r\}.
$$
对 $dr/r$ 积分即给相应边权积的上盖，代入 (1) 得 (3)。此处不需把有相等距离的边排序。

## 容许细支撑的收敛

设固定个数的非负测度 $\mu_{j,s}$ 支在共同紧集，逐个弱收敛到 $\mu_j$，且有
$$
             \mu_{j,s}(B(x,r))\le C r^D
                       \quad(\epsilon\le r\le1),\qquad D>\theta .
                                                                    \tag{4}
$$
允许格胞化与 $\epsilon$ 同步取整。总质量一致有界。令 $X_s(\mu)=u_s\sum_i \sigma_i\mu(\text{胞}_i)$。则对任意固定偶数 $n\ge4$，
$$
  \lim_{s\to\infty} (-1)^{n/2-1}
          \kappa_n(X_s(\mu_{1,s}),\ldots,X_s(\mu_{n,s}))
    =\int U_{n,X}(z_1,\ldots,z_n)\prod_i\mu_i(dz_i).                \tag{5}
$$
格宽列取到 $X$。右边用原三维场的离对角带符号连通核。证明时对 (3) 取 $p>1$ 使 $p\theta<D$。从每棵树的叶子逐个积分，在二幂层及最内格胞由 (4) 得一致的 $L^p$ 控制。任两点落到距离 $\delta$ 内的积测度至多 $C_n(\delta+\epsilon)^D$，故按 Hölder 删去所有碰撞带损失一致趋零。其余部分用[分离点一致收敛][point]与弱收敛传递即可。允许实有号测度或复测度，只须对总变差满足 (4)，离对角传递直接用有界变差下的乘积弱收敛。证明也给出固定切线内的连续性，后者取 $\epsilon=0$。

特别地，固定有限条紧线段、圆弧、分片正则紧曲线上的有界弧长密度可直接使用 $D=1$，无需给线上的随机磁场本身定义方差。二阶没有 (1)，一般会发散。这个差异是[扣除二阶项的线源整函数](entire.md)的起点。

[third]: ../../20261211-ising-c4-09/radius.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
