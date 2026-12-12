# 任意多团的相对三次项、异团删源与均分磁荷

ising-05 · Lacia。条件证明。接[最近邻比较 (7)–(9)](nearest.md)、[双标记绝对和 (1)](two.md)与[固定阶树式 (1)](tree.md)。本页常数不依赖团数、各团直径比与首根余量。

## 结论

用[双标记稿](two.md)的原格非负包络 $v_i$、角表 $a_i$、盒心 $x_i$、支撑半宽 $\rho_i$、最近邻距 $l_i$ 和 $q_i=J_i(v_i)$，$J_i=J(a_i)$。各团分别在首根前。要求
$$
 \xi=\max_i\rho_i/l_i+\sqrt\Pi\le c_0,\qquad
 \Pi=\max_i\sum_{m\ge0}
        [g_{2^m l_i}\mu(Q_{2^m l_i}(x_i))]^2,\qquad
                         \mu=\sum_i q_i\delta_{x_i}.
$$
把各盒磁荷当作标量，将它们送入真实中心表三次核。只留跨团项，得
$$
 \begin{aligned}
   \mathcal L&=\sum_{i\ne j}G(x_i,x_j)J_i^2 J_j
                 +\sum_{i<j<k} C_{ijk}J_iJ_jJ_k,\\
   C_{ijk}&=[z_i z_j z_k]J_*(z)
        \asymp g_{d_{ijk}}^2,\qquad
          d_{ijk}=\operatorname{diam}_\infty(x_i,x_j,x_k),\\
   \mathcal R&=J\Big(\sum_i a_i\Big)-\sum_i J_i-\mathcal L .
 \end{aligned}
$$
则合窗在首根前，且对恒等、任一盒内非负一阶方向 $D_i$ 或不同两盒内的 $D_i D_j$ 有
$$
 \boxed{\qquad
    \|\mathcal D\mathcal R\|_v
          \le C(\xi^\gamma+\Pi)(\mathcal D\mathcal L)(v).
 \qquad}                                                           \tag{1}
$$
这里 $\|F\|_v=\sum_\nu |[a^\nu]F|v^\nu$。对于方向导数，还可先对每个原系数取模，再按非负方向求导后取值。各项可例行限制到任何子表，所有右端均改用对应子表的三次项。

没有内部分布假设。若某些 $q_i$ 任意小，相应的标记、删源比较仍保留这些小量。无标记主项双侧可比于
$$
            \sum_{i,j,k\ {\rm 不全同}} g_{d_{ijk}}^2 q_i q_j q_k .
$$
没有加入单个团的自能 $g_{l_i}^2 q_i^3$。

## 证明

用[双标记稿](two.md)的 $\mathcal J(t)$。其一次项是 $t\sum J_i$，其余都为奇数次。先看 $[t^3]$。给各叶独立的 $t_i$ 后，可出现的取用次数只有一个二和一个一，或三个一。单盒独用时磁荷恰为 $t_i J_i$。任一固定次数表只与其正支撑上的各盒有关，把其余 $t_i$ 置零即可。对这两盒或三盒的系数，用[最近邻稿 (7)–(9)](nearest.md#在根上求和)证明中 $m=p$ 的部分，得到
$$
     \|\mathcal D([t^3]\mathcal J-\mathcal L)\|_v
                  \le C\xi^\gamma(\mathcal D\mathcal L)(v).          \tag{2}
$$
这里最近邻参数至多为 $C\xi$，每次只用 $k\le3$。最近邻稿在叶壁给定后的计数变量恰是给定[双标记稿](two.md)的 $B_i(t_i)$，更换分隔壁不会改变根处的形式读数。显式地，取用次数 $(2,1)$ 给 $[z_i^2 z_j]J_*=G(x_i,x_j)$，三个一给上式的 $C_{ijk}$。后者的几何下盖由[树式 (1)](tree.md)在三标签时得到。

取不同两盒 $i,j$ 的单站导数，记 $d_i=(D_iJ_i)(v_i)$，$d_j$ 同理，则
$$
           (D_iD_j\mathcal L)(v)\asymp d_i d_j L_{ij},
       \qquad L_{ij}=\sum_k g_{d_{ijk}}^2 q_k .
$$
由[双标记 (1)](two.md)取 $T=c_1/\sqrt\Pi\ge1$，次数至少五的全部项在 $t=1$ 的加权绝对和至多
$$
        C T^{-5} T^3 d_i d_j L_{ij}
                      \le C'\Pi (D_iD_j\mathcal L)(v).
$$
$\Pi=0$ 时用任意大 $T$。这与 (2) 给出双导数版本。单站微分不会把不同非零导数系数并到同一新指标，故可将误差原系数的模写成级数 $\mathcal R^\#=\sum_\nu |[a^\nu]\mathcal R|a^\nu$，再用非负线性组合得到
$$
           (D_iD_j\mathcal R^\#)(u)
             \le C(\xi^\gamma+\Pi)(D_iD_j\mathcal L)(u)
                                      \quad(0\le u\le v).
$$
因为各子剂量的 $\Pi$ 不增，所用门槛一致。固定 $u_i$，其余各盒从零同步增到 $u_j$，对 $j\ne i$ 的导数求和后积分。两边在只留第 $i$ 盒时均为零，得到单导数版。再对全部角从零同步增到终点得到无标记版。以非负项使用 Tonelli 即可，不需要为不同的标记共用一棵树。

## 删源与标记

记 $\Delta_i$ 为第 $i$ 盒从 $v_i$ 减至任意 $0\le u_i\le v_i$ 前的读数减去之后的读数。对于 $\mathcal B$ 取 $\Delta_i$、$\Delta_i\Delta_j$ 或 $D_i\Delta_j$，$i\ne j$，有
$$
              (\mathcal B\mathcal R^\#)(v)
                      \le C(\xi^\gamma+\Pi)(\mathcal B\mathcal L)(v).
                                                                    \tag{3}
$$
沿相应角表线段独立积分即可。两次操作还可分别作用于两组互不相交的盒，其余剂量任取子表。对任意指定格站 $z$ 的均分权，合窗扣掉所在单盒的权，等于
$$
        (1+O(\xi^\gamma+\Pi))
                     \int_0^1 v_z\,\partial_z\mathcal L(sv)\,ds .    \tag{4}
$$
这份权在其它盒作任意同步削减后的差也满足 (4)，将积分中的 $\mathcal L$ 替换为该削减前后之差。两枚不同盒的均分标记版同[标记稿 (3)](mark.md#多枚不同盒标记)。故对这些标记的任意非负位置权均可求和。

## 切线

实际磁切线上的任意有限盒表，按[多盒稿末节](mixed.md#实际磁切线)传有限颜色、方向和系数。$\Pi$ 在格上按原格距离读。格心取整后，固定有限表的各 $l_i$ 和格距离比相对误差趋零，球恰好遇到临界距离时可把二幂层号上移一格。给定有限个层逐项比较，尾由磁滑动下幂及总质量上盖一致消去。故最终原格 $\Pi$ 至多为切线值的固定倍数加任意小误差。门槛相应缩小。各子窗及合窗在切线首根前这一点还需核对，因各次局部合并没有对任意盒数给出总配分下盖。固定一张有 $k$ 枚中心的试验，每次有两个非空儿子的合并，其相对配分至少 $1/2$，这样的合并恰有 $k-1$ 次。故整段配分至少为单盒配分积乘 $2^{1-k}$，足以对这张表取限。最终 (1)–(4) 常数仍与 $k$ 无关。
