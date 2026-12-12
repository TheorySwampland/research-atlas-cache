# 一阶磁荷响应在原窗质量下的一致尾界

ising-max-04（t180），Lacia。候选。接[有界荷的一层放大 (1)](inside.md)、05 端[逐壳 (1)](../../20261211-ising-c4-05/zero/shell.md)与[传递 (2)](../../20261211-ising-c4-05/zero/trace.md)（e366ac3b），09 [三点能量 (1)](../../20261211-ising-c4-09/limit.md)（5cbf6f75）。以下不要求首根余量、荷的大小、宿主尺度、密度上界或几何统一。

## 结论

遍历题定实际磁切线 $X$ 任意正单位、任意非负非零有界紧支体窗 $u$，$F_X(u)<1$。记 $q=J_X(u)$、$s(x)=D_xJ_X(u)$、
$$
         A=D_uJ_X(u)=\int s\,du,\qquad P=\int\sqrt{s}\,du .
$$
积分 $du$ 表 $u(x)\,dx$。有
$$
    \boxed{\qquad
       \lim_{H\to\infty}\ \sup_{X,u}
                \frac1q\int_{\{s>H\}}du=0 .
     \qquad}                                                       \tag{1}
$$
因而
$$
    \boxed{\qquad
        \frac A q\longrightarrow\infty\quad\Longrightarrow\quad
                    \frac{P^2}{q A}\longrightarrow0
                \quad\text{一致}.
     \qquad}                                                       \tag{2}
$$
不能把 (1) 的 $du$ 换成 $s\,du$。也没有声称按 $|u|$ 归一时有 (1)。

## 两张极大估计

对所有中心 $x$ 及 $r>0$ 记 $q_x(r)=J_X(u\mathbf1_{Q_r(x)})$。取固定有限个相邻二进网，如[三点势 (3)](potential.md)。对每个方体 $D$ 记 $u_D=u\mathbf1_D$，$q_D=J_X(u_D)$。由磁荷非负系数，任意不交集合上的 $q_D$ 之和至多 $q$。故除去 $du$ 质量至多 $Cq/K$ 的位置，有
$$
           q_D\le K|u_D|\qquad(D\ni x,\ \text{全部网}).             \tag{3}
$$
只须每网先取有限层，选出违例的极大方体。网格边界按体窗约定删去。这里 $K\ge1$ 是阈值。

对每个 $r=2^j$ 用含 $Q_r(x)$ 且边长至多 $24r$ 的网格方体，得在 (3) 上
$$
    V(x):=\sum_{j\in\mathbb Z}g(2^j)^2q_x(2^j)^2
           \lesssim K^2\sum_j g(2^j)^2 |u_{Q_{24\cdot 2^j}(x)}|^2 .
$$
末和对 $du$ 积分至多为三点能量的常数倍，因对每个三元组半径按几何级数加总。由 $F_X(u)<1$，至多 $C|u|\le Cq$。所以
$$
                  \int_{\{V>K^3\}}du\le C q/K .                    \tag{4}
$$
这里既没有对位于不同层的 $q_D$ 求和，也未要求它们作为质量在嵌套方体间相容。

## 从平方和到导数

若 $V(x)\le K^3$，则在每个 $r=2^j$ 上 $b_j=g(r)q_x(2r)\le C K^{3/2}$，且 $\sum b_j^2\le C K^3$。当 $b_j$ 小于模型固定门槛，在整段 $r<l\le2r$ 上 $g(l)q_x(l)$ 充分小，05 逐壳 (1) 直接给
$$
        \log\frac{s(x;u_{Q_{2r}(x)})}{s(x;u_{Q_r(x)})}
                \lesssim\int_r^{2r}g(l)^2q_x(l)\,dq_x(l)
                \lesssim b_j^2 .
$$
余段至多 $C K^3$ 个，各用[一层 (1)](inside.md)，上盖仅依赖 $K$。把 $r$ 从无穷小送到覆盖支撑，固定窗在零半径的 $s$ 趋于一，可用点传递稿的级数支配。因此 $s(x)\le H(K)<\infty$，与窗口和切线无关。(4) 给 (1)。最后
$$
        \frac{P}{\sqrt{q A}}
             \le\sqrt{\frac{Hq}{A}}+
                   \left(\frac1q\int_{\{s>H\}}du\right)^{1/2}.
$$
先送 $A/q$ 再送 $H$ 得 (2)。
