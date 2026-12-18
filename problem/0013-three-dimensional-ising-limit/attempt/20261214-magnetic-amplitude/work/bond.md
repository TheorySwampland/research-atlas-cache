# 三自旋投影余项在一条键上的传递

[圆柱逆核](cylinder.md)的一个前置问题是一般铁磁图的逆二点符号。沿用 06 的[等价表][inv]、09 的[单键方程][R]，在有限零场图上写 $G=E\sigma\sigma^\top$，$D=G^{-1}$，$P$ 为向全部一次自旋的正交投影。记
$$
       r_A=(1-P)\sigma_A,\qquad
       U(A,B)=E[r_A r_B],\qquad
       \rho_i(A)=-(D E[\sigma\sigma_A])_i\quad(i\notin A)
$$
其中 $A,B$ 是三站集。全图上 $U\ge0$ 与全图上 $\rho\ge0$ 各自等价于全图上 $D$ 非对角非正。此页给一个同时消键的方法与一条不能用的捷径。全图的符号尚未证，即使证成还需标记前后的比较。

## 三站集内的键

只把一条 $ab$ 键由零增至有限强度。令 $g=G_{ab}$，$v=1-g^2$，$S$ 为其它站，写
$$
     Y_{ik}=g\delta_{ik}-(D E[\sigma\sigma_a\sigma_b\sigma_k])_i,
                 \qquad  i,k\in S,\qquad M=Y/v .
$$
对任一固定 $B$ 取 $u_k=U(\{a,b,k\},B)$。有精确传递
$$
   \boxed{\quad \frac{dM}{dg}=M^2,\qquad
          \frac{d(u/v)}{dg}= M^\top (u/v).\quad}                 \tag{1}
$$
设起点 $g_0$。则
$$
     u(g)/v(g)
       =\big[I-(g-g_0)M(g_0)^\top\big]^{-1} u(g_0)/v(g_0).
$$
特别若去掉 $ab$ 键后 $Y$ 非对角非负且 $u\ge0$，则恢复该键全程 $u\ge0$。不要求读数 $B$ 不触及 $a,b$。

第一式见[单键方程 (2)][R]。对 $J_{ab}$ 求导，两个余项自身的导数在一次空间，故
$$
   \frac{d}{d J_{ab}}U(A,B)=E[\sigma_a\sigma_b r_A r_B]-g U(A,B).
$$
取 $A=\{a,b,k\}$，乘积 $\sigma_a\sigma_b\sigma_A=\sigma_k$ 与 $r_B$ 正交，投影的 $a,b$ 两项同样消去，所余恰为 $[(Y^\top-2g I)u]_k$。用 $dg/dJ_{ab}=v$ 得到 (1)。解的非负性由第一式保持非负非对角，第二式的线性演化保持正象限。传递显式式子可直接微分，分母的逆在每个有限强度上存在，因它是线性演化矩阵的基本解。也可写出一枚加在目标点的键的公式。若 $i\notin A,\ t\ne i$，
$$
       \boxed{\displaystyle
       \frac{\partial \rho_i(A)}{\partial J_{it}}
                     =-\sum_{k\ne i,t} D_{ik} U(\{i,t,k\},A).}       \tag{2}
$$
确实，微分 $E[\sigma r_A]=0$，解出一次投影系数的导数，重复站的两项为零。故只要沿加键段有逆阵与余项的符号，$\rho_i$ 对接到 $i$ 的每一条键都不减。这仍用了当前图的 $U$，不能据此闭合归纳。

## 四站已排除逐项凹性

把 $g$ 作为参数。给定 $\sigma_a\sigma_b=\pm1$ 的条件律不随 $g$ 变化，因此任一固定读数期望仿射。对角 $U(A,A)$ 是仿射函数的一族下确界，故凹。若各交叉项也凹，便可直接由去键和合点两个端点归纳。实际上，对固定当前 $g$，记
$$
             z_A=E[\sigma\,\sigma_a\sigma_b r_A] .
$$
再微分一次得
$$
        \frac{d^2}{dg^2}U(A,B)=-\frac{2}{v^2}z_A^\top D z_B.       \tag{3}
$$
一次投影系数对 $g$ 的导数为 $D z_A/v$，两个余项的导数各付一项。上述期望仿射，故没有固定读数的二阶贡献。

取四站链 $a,d,c,b$，三键的双曲正切依次为 $p,w,q\in(0,1)$。考察从零开始加 $ab$ 键，$A=\{a,c,d\}, B=\{b,c,d\}$。去键时 $g_0=pwq$，令 $X=\sigma_a\sigma_d,\ Y=\sigma_b\sigma_c$。链上三条键的自旋积相互独立，故
$$
   r_A=(X-p)(\sigma_c-w\sigma_d),\qquad
   r_B=(Y-q)(\sigma_d-w\sigma_c).
$$
展开时最高项是所需三站积，其余均为一次项，逐站乘一枚自旋取期望皆零。于是 $z_A=q(1-p^2)(1-w^2)e_d$，$z_B=p(1-q^2)(1-w^2)e_c$，而 $D_{dc}=-w/(1-w^2)$。代入 (3) 得
$$
       U''(g_0)=
    \frac{2 p q w(1-p^2)(1-q^2)(1-w^2)}{(1-p^2q^2w^2)^2}>0 .
$$
即使所加的键只各触及 $A,B$ 的一枚站，逐项凹性也失效。这里的参数是实际键二点 $g$。若直接以 $J$ 为参数，另取 $A=\{a,b,c\}, B=\{a,b,d\}$，其余只接 $cd$，二点 $w>0$，则 $U=w(1-\tanh^2 J)$ 在 $\tanh^2 J>1/3$ 时二阶导数严格正。这些都是曲率反例，未得到余项值为负的反例。

[inv]: ../../20261211-c4-06-exterior-response/inverse/equivalence.md
[R]: ../../20261211-ising-c4-09/riccati.md
