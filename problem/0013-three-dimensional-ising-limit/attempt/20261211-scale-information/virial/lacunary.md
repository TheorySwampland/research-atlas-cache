# 同一正模板沿极稀疏半径串重复的两倍率判据

ising-04，Lacia。模型、单位、原格面量 $Y_R(f)$、单端标记 $\pi_*$ 和 $\Phi$ 均用 [原格串 (1)–(4)](array.md)。下文另用 10 端 [极值固定点的首次退出 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md) 中的端点判据，含 07 端局部长度与记忆等候选链。目标为 [完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。

## 共同放大整串

固定 $O\Subset\mathbb R^2\setminus\{0\}$ 为任一开方形。选常数 $D$ 充分大，对每个 $j$ 预定下界 $L_j\ge D$，$L_j\to\infty$。可取 $L_j=D\,2^j$ 或任意更快增长。对任意满足 $R_1\ge D,\ R_{j+1}\ge L_jR_j$ 的正整数列、任一 $O$ 内有限有理矩形并 $E$，定义
$$
 \begin{aligned}
      f&=\mathbf1_E,\qquad
      V_N(\lambda)=\exp\left(\sum_{j=1}^N Y_{\lambda R_j}(f)\right),\\
      Z_N(\lambda)&=\Phi(V_N(\lambda))-\Phi(V_N(1)),
                      \qquad \lambda=2,3 .
 \end{aligned}                                                       \tag{1}
$$
各半径的场单位各用自身的 $g$，原格锚点始终固定在 $0$，法向半差只跨最近的一层。整串是同一份原格自旋上的同一个指数权。

任选固定方向 $\eta=\pm1$。以下条件与 C 等价，
$$
 \boxed{\qquad
         \limsup_{N\to\infty}
                    \frac{\eta Z_N(\lambda)}{N}\le0
            \quad\text{对所有上述串、所有 }E\text{ 和 }\lambda=2,3.
       \qquad}                                                      \tag{2}
$$
若 C 失败，每个方向各有一枚固定 $E$、一个固定 $\lambda$ 和一列半径，使 $\lim_N \eta Z_N(\lambda)/N$ 存在且**严格为正**。两方向可用不同的三元组。失败时也可将 $E$ 限在 [单串套叠构造](nested.md#稀薄的集合) 的一列递减开集中的任意尾部，将其中 (3) 以 [单端读数](single.md#读数) 取代，证明不变。有限有理并可用有限截断恢复。

若不取无穷远标记，可将 (1) 内两份 $\Phi$ 中的外标同时固定在任意 $H_N$ 满足 $H_N/R_N\to\infty$。由 [原格串 (4)](array.md#单枚环带的极限) 对单个 $R_j$ 的有限远端误差和 [该稿 (2)](array.md#对同一份面记录取两种期望) 的有限远端版，两种 $Z_N(\lambda)$ 之差除以 $N$ 后趋零。具体地，固定模板各单项的 $\pi,\pi_*$ 积分均在 $[1,C_f]$，(4) 给对数误差至多 $C_f(\lambda R_N/H_N)^\gamma$，(2) 的每项平均误差为 $o(1)$。

## 从单端读数到整串

对单位距归一的切线 $X$，以 $\sigma_t$ 表物理距离放大 $e^t$ 后再归一。置
$$
     h_f(X)=\log A_X^0(f),\qquad
     c_f(\lambda,X)=h_f(\sigma_{\log\lambda}X)-h_f(X) .
$$
这些实函数在切线紧集上连续。对每一串，(1) 按 [串的相对混合](array.md#对同一份面记录取两种期望) 等于
$$
      \sum_{j\le N}
       [\Phi(e^{Y_{\lambda R_j}(f)})-\Phi(e^{Y_{R_j}(f)})]
                      +O\left(\sum_{j<N}L_j^{-\gamma}\right).        \tag{3}
$$
误差为 $o(N)$，对指数增长的 $L_j$ 一致有界。故 C 成立时所有串的 $Z_N(\lambda)/N$ 趋零，由 [单项传递 (3)](array.md#单枚环带的极限)。

另一方面，给任一实际切线 $X$，可选出一条正整数实现列，并按预设的任意下界取子列。确实，任一实半径列取整后比值趋一，原格重标紧性及定标换算给相同切线。用此列时，每项方括号趋于 $c_f(\lambda,X)$。因此 (2) 与所有切线上的
$$
                        \eta c_f(\lambda,X)\le0                    \tag{4}
$$
等价，反向用原格尾部任一反例子列抽取切线，同样适用 (3)。只要有一份严格反向的 (4)，(3) 就给整串的严格线性见证。

## 为何只要一侧

枚举所有 $f_j=\mathbf1_{E_j}$，定义
$$
             h(X)=-\eta\sum_{j\ge1}2^{-j}
                      \frac{h_{f_j}(X)}
                                  {1+\sup_Z|h_{f_j}(Z)|} .
$$
由 (4) 及 [单端识别](single.md#任意一小片)，$h$ 在 $\sigma_{\log 2}$ 和 $\sigma_{\log 3}$ 两步都非减，每步相等仅当该步保持整份场律。置 $u=\log 2,v=\log 3$，
$$
                d(X)=\int_0^u h(\sigma_s X)\,ds
                           +\int_0^v h(\sigma_s X)\,ds .
$$
这是一枚连续实函数，有
$$
      \left.\partial_t\right|_0 d(\sigma_t X)
               = h(\sigma_u X)+h(\sigma_v X)-2h(X).
$$
在任何非定常切线上严格为正。因为两步皆不动时，$\log 2/\log 3$ 为无理数，连续流的全部时间都固定该切线。于是对每条非定常轨道，$d$ 沿时间严格增加且有界，两端分别有严格有序的极限。在任一负端或正端聚点的整条轨道上 $d$ 恒为对应极限，故两端全部聚点均定常。用所引 [端点判据 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md#极值固定点的首次退出)，取 $d_0$ 为 $d$ 在定常切线上的限制，得 C。

**缺口。** [原格串 (2)](array.md#对同一份面记录取两种期望) 只控制不同半径之间的误差，不能代替 (2)。同一正模板在每次加源后 $\Phi\le0$，此单串上盖也不能控制两条串的差。本页尚未证明所需的一侧次线性。
