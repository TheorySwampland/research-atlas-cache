# 根法向与 FK 簇的分配

沿用 01 端[逐根谱 (2)–(8)](../../20261211-c4-01-dilation-order/walk/ray.md)及[逆二点法向 (1)–(4)](../../20261211-c4-01-dilation-order/walk/normal.md)的记号和候选结论。任意有限连通零场自由二体铁磁图，键有限。以下把目标收缩放在一个更强的有限分配问题之下。给出总成立的有号解、两站加场的非负解及一种不经过分配的单环推广。未对一般图建立收缩。

## 一个周期

$p_i$ 是非负整数，$p$ 非零，$V=\sigma(p)$。令
$$
 M(t)=E\cos(t V),\qquad
 \alpha_{n,i}=\frac{E[\sigma_i\sin(\theta_n V)]}
                   {E[V\sin(\theta_n V)]},\qquad
                     l_n=(\sin\theta_n)^{-2},
$$
其中 $\theta_n$ 取 $0<\theta_n<\pi$ 内全部根，不删去共轭一半。各根单纯，$\alpha_{n,i}>0$，$\alpha_n(p)=1$。记 $G$ 为零场二点矩阵。有
$$
        \sum_n l_n\alpha_n=Gp,\qquad
       \sum_n l_n=G(p,p),\qquad
       G_{ij}\alpha_{n,i}\le\alpha_{n,j}.                           \tag{1}
$$
这是[逆二点法向](../../20261211-c4-01-dilation-order/walk/normal.md)的全列式按 $\sum_{k\in\mathbb Z}(\theta_n+k\pi)^{-2}=l_n$ 合并，同一周期法向归一后相同。所问的加强收缩为
$$
       \boxed{\qquad \sum_n l_n\alpha_n(w)^2\le G(w,w)
                                     \quad(w\in\mathbb R^\Lambda).\qquad} \tag{2}
$$
每一非负实窗只须取有理逼近与整体换单位，左边先对有限个排名取极限，再穷尽。

## 一份有号解

用零场 Edwards–Sokal 耦合，$\pi_C$ 为非空站集 $C$ **恰好是一枚完整 FK 簇**的概率。$C$ 遍历全部非空子集，$\sum_C\pi_C$ 一般不为一。记 $p_C=\sum_{i\in C}p_i$，$w_C$ 同理。则
$$
         G=\sum_C\pi_C {\bf1}_C{\bf1}_C^\top .
$$
设 $M_{-C}$ 为删去 $C$ 后自由子图上的同一磁窗余弦。以下两组边际可以同时实现，
$$
      \boxed{\qquad
      \sum_{C\ni i} d_{n,C}=l_n\alpha_{n,i},\qquad
      \sum_n d_{n,C}=\pi_C p_C .
        \qquad}                                                      \tag{3}
$$
确实可取
$$
           d_{n,C}=l_n\pi_C
             \frac{\sin(\theta_n p_C) M_{-C}(\theta_n)}
                                  {E[V\sin(\theta_n V)]}.             \tag{4}
$$
给定穿过 $i$ 的簇恰为 $C$，该簇取独立公平符号，余图为删去 $C$ 的自由态。因而按簇分解 $E[\sigma_i\sin(\theta_n V)]$ 给第一式。第二式可直接用留数证明。对任意 $C$ 令
$$
       L_C(z)=\frac{\sinh(z p_C)\,E_{-C}e^{z\sigma(p)}}
                                  {E e^{z V}} .
$$
它是 $e^{2z}$ 的有理函数，零与无穷两端有界，只有 $\mathrm i\theta_n$ 模 $\mathrm i\pi$ 的可能单极点。留数是 (4) 中的分式，不含 $l_n\pi_C$。减去这些留数分别乘 $\coth(z-\mathrm i\theta_n)$ 后是常数。于零点求导，得 $p_C=L_C'(0)=\sum_n l_n\operatorname{Res}_{\mathrm i\theta_n}L_C$。若 $p_C=0$，整列可取零。这证明 (3)。

(4) 可带负号。例如取四枚单位权，图连通而所有键都趋于零，四枚根角都趋于 $\pi/2$，首根在其左侧。对全簇 $C$，首根处的 $\sin(4\theta_1)$ 严格为负，分母严格为正。故不能直接把 (4) 当作概率。

## 非负分配与标量条件

若 (3) 另有非负解，可给 $(n,C)$ 质量 $p_C d_{n,C}$，总质量 $G(p,p)$。两边际分别为 $l_n$ 和 $\pi_C p_C^2$。给定 $n$ 时，随机向量 ${\bf1}_C/p_C$ 的条件均值正是 $\alpha_n$，因为 $p_C=0$ 的列必为零。故对任意凸函数 $\Phi$ 有
$$
             \sum_n l_n\Phi(\alpha_n)
              \le \sum_{C:p_C>0}\pi_C p_C^2\Phi({\bf1}_C/p_C).
$$
取 $\Phi(x)=(x\cdot w)^2$ 就有 (2)。非负可行性等价于对每一组实站表 $w_n$ 都有
$$
       \sum_n l_n \alpha_n(w_n)
           \le \sum_C\pi_C p_C\,\max_n (w_n)_C .                     \tag{5}
$$
事实上先只固定第二边际，第一边际的可能表为紧凸多面体，逐列把质量移向使对应权和最大的编号，即得其支撑函数。有限维分离给等价性。

为证明 (2)，不要求 (5) 对任意多值的 $w_n$ 成立。只须每个 $w_n$ 取 $w,-w$ 两值中的一枚，即
$$
        \boxed{\qquad
                \sum_n l_n|\alpha_n(w)|
                           \le \sum_C\pi_C p_C |w_C| .
                      \qquad}                                       \tag{6}
$$
事实上对 $w-s p$ 使用 (6)，再在 $[-T,T]$ 上按 $ds$ 积分，取 $T$ 大于所有 $|\alpha_n(w)|$ 和 $p_C>0$ 时的 $|w_C/p_C|$。各项使用 $\int_{-T}^T |a-s|\,ds=T^2+a^2$，共同的二次项相消，得到 (2)。若只考虑 $w$ 非负，则 (6) 由 (1) 直接取等，因而真正需要的是有号方向。

### 两站加场

设 $p$ 只在 $i,j$ 上非零，$i\ne j$。记 $S=\{i,j\}$，$r=G_{ij}\in(0,1)$。翻号奇性给 $E(\sigma_a\mid \sigma_i,\sigma_j)$ 为两自旋的线性组合，故
$$
       \alpha_n=G_{\cdot S}G_{SS}^{-1}\alpha_{n,S}.
$$
由 (1)，$u_n=l_n G_{SS}^{-1}\alpha_{n,S}$ 坐标非负。又 $\sum_n u_n=p_S$。取
$$
              d_{n,C}=\pi_C\sum_{a\in C\cap S}u_{n,a}
$$
即得非负解，允许任意多未加场站也参与 $w$。单站同理。这里 (2) 本身已由 01 端三站星图法在小支撑上得到，新增的是对完整 FK 簇的全部凸函数不等式及未加场测试方向。

## 一个环与任意树枝

另有不依赖 (6) 的结论。若图是一条简单圈接任意有限棵树，则 (2) 对全部 $p,w$ 成立。先只看圈，按循环顺序编号，$r_i=\tanh J_{i,i+1}>0$，$\rho=\prod_i r_i$。则
$$
       x^\top G^{-1} y=
       \frac{1+\rho}{1-\rho}
       \sum_i\frac{(x_{i+1}-r_i x_i)(y_{i+1}-r_i y_i)}{1-r_i^2}.
                                                                     \tag{7}
$$
确实零场高温展开给 $G_{ij}=(r_{i\to j}+r_{j\to i})/(1+\rho)$，两乘积各沿正向弧段，$i=j$ 时一枚空弧一枚整圈。用 $(Bx)_i=x_{i+1}-r_i x_i$，代入可得 $BGB^\top$ 为对角阵，对角为 $(1-r_i^2)(1-\rho)/(1+\rho)$。添树枝时零场圈边际不变，从父 $a$ 向子 $b$ 逐站添边，$G^{-1}$ 的双线性型每次多出
$$
        \frac{(x_b-r_{ab}x_a)(y_b-r_{ab}y_a)}{1-r_{ab}^2}.
$$
这是给定已有自旋后新增自旋均值为 $r_{ab}\sigma_a$。在 $x=\alpha_n,y=\alpha_m$ 时，每个差都非负，因为 $G_{ab}\ge r_{ab}$。圈上的差均严格正。故 01 端[充分符号 (1)](../../20261211-c4-01-dilation-order/walk/normal.md)成立，推出 (2) 且非比例方向严格。允许另有观测不到的树上边缘站；有限个独立分量可在无重根时逐分量使用。

上述非负分配和标量不等式在一般图上均待证。即使解决 (2)，01 端[热迹压缩](../../20261211-c4-01-dilation-order/walk/gap.md)所需的反向约束仍有缺口。
