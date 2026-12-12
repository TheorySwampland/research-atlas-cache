# 同时磁荷发散集的二点容量为零

ising-01 · Lacia。候选。采用[磁荷阵列 (1)–(6)](array.md)与[固定正测度的首根 (1)](../walk/charge.md)。这里把阵列计数中的 $p>1$ 下降到端点 $p=1$，只需细尺度二点势一致趋零。关键是合窗归一配分沿各个单胞的非减剂量路径非增。故只要极限特征函数在正轴有根，不必先证在奇异测度上的根单纯。

## 结论

$Z_n\to Z$ 为实际切线的正倍数，$g_n(1)=1$，$K=g_Z^2$。设 $E$ 为固定有界盒内的闭集，有非负有界紧支体窗 $v_n$ 满足
$$
  F_{Z_n}(v_n)<1,\qquad
        J_{Z_n}(v_n\mathbf1_O)\longrightarrow+\infty
                   \quad\text{对一切与 }E\text{ 相交的开集 }O .
                                                                    \tag{1}
$$
则
$$
 \boxed{\qquad
     \iint K(|x-y|)\,d\nu(x)d\nu(y)=\infty
             \quad\text{对每一枚支在 }E\text{ 的概率 }\nu .
       \qquad}                                                      \tag{2}
$$
约定 $K(0)=+\infty$。这里不要求原列总质量趋零，$O$ 可限于小开盒。特别地，[大侧发散集 (1)](../terminal/peak.md)的轮廓支撑 $E=\operatorname{supp}\nu_*$ 必须满足 (2)。该稿的球上盖只给 $C/g_Z(r)$，与 (2) 仍相容。

## 端点的阵列求和

在[磁荷阵列](array.md)中，把式 (1) 的离散势上盖改为
$$
    \lim_{\epsilon\downarrow0}\limsup_n
       \sup_i\sum_{j\ne i:\,d_{ij}\le\epsilon}
                                  q_j g_n(d_{ij})^2=0 .           \tag{3}
$$
保留总荷有界与 $\Delta_n\to0$。只论普通配分。此时若 $\sum q_i\delta_{x_i}$ 弱趋于有限二点能量测度 $h$，仍有
$$
        \frac{M_{Z_n}(\sum_i t_i(s)v_i)}
                       {\prod_i M_{Z_n}(t_i(s)v_i)}
                         \longrightarrow M_Z(s h)
                              \quad(0\le s\le1),                   \tag{4}
$$
这里 $J_{Z_n}(t_i(s)v_i)=s q_i$。

在该稿 (4) 的乘积中直接保留 $g_n(l_i)$，不用较大的 $l_i^{-\beta}$。给定足够小的 $0<\eta<1$，选 $0<\epsilon<1$ 使 (3) 的内和对充分大 $n$ 一致小于 $\eta^2$。每个有序 $k$ 元组中，最近距离大于 $\epsilon$ 的孤立点数至多 $N_\epsilon$，由共同有界支撑的装球数给出。它们仍各付 $C_\epsilon$，但合计只需一次常数 $C_\epsilon'$，可依赖 $\eta$。其余点最近邻仍在非孤立部分内，最近边均不长于 $\epsilon$。

给定孤立标签与其它点的最近邻图，放松非边互异约束。每个非孤立叶用
$$
        \sum_{j\ne i:\,d_{ij}\le\epsilon} q_j g_n(d_{ij})
                                   \le C\eta
$$
支付，互指一对一起至多付 $C\eta^2$。因此有
$$
      \sum_{|I|=k}\prod_{i\in I}q_i g_n(l_i)
               \le C_\epsilon'' (C\eta)^k\,k^k/k! .
$$
用至多 $2^k$ 种孤立标记、$k^k$ 张图，孤立点的 $\eta^{-1}$ 也只付至多 $N_\epsilon$ 次。取 $\eta$ 小到吸收阵列稿 (4) 外的固定指数常数，则该级数连同任意固定多项式因子可和。

为传固定阶主项，在未放松的最近邻图上，若有一对距离小于 $\rho<\epsilon$，至少一条最近边长至多 $\rho$。选择其中一条，把该边长度限制保留到逐叶或二圈求和，按 (3) 使整项在 $\rho\to0$ 时一致消失。其余按分离点核连续传递。有限二点能量的 $h$ 由共同磨光在二次矩中定义 $Z(h)$，Wick 给各阶矩与指数矩，配分的级数就是这些积分。具体地，普通偶矩由所有配对的二点核乘积和上盖，互异点上的积分可先去掉小邻域，配对权可积且其乘积对碰撞集合无原子。对磨光测度亦可先在各原始点上积分平移变量，每一对的平均上盖 $C K(|x-y|)$，从而可用同一支配收敛。故得 (4)。

## 从极限测度取实际表

反设有有限能量概率 $\nu$。则无原子。由 Fubini、Egorov 取一个正质量紧集，在其上 $\int_{|x-y|_\infty\le\epsilon} K(|x-y|)\,d\nu(y)$ 一致趋零。将 $\nu$ 限制于此集并重取概率，记作 $\sigma$，其自身仍有
$$
       \sup_{x\in\operatorname{supp}\sigma}
          \int_{|x-y|_\infty\le\epsilon}K(|x-y|)\,d\sigma(y)
                                                  \longrightarrow0 .
                                                                    \tag{5}
$$
按固定测度稿，$0<F_Z(\sigma)<\infty$。确实 $B(\sigma)$ 的平方由二点势乘总质量上盖，任一有正质量的有界支撑给正下盖。磨光在二次矩中收敛，故格距极限场的 $M_Z(z\sigma)$ 是整函数，正根倒数就是该稿的磨光极限，亦可在一枚小正根圆周用 Hurwitz。固定 $\Lambda>1/F_Z(\sigma)$。

取 $a\downarrow0$。在 $\operatorname{supp}\sigma$ 上取极大的 $a$ 分离点集 $x_i$，配最近点胞 $C_i$，同距按编号。各胞含相对开半径 $a/2$ 的球，故 $\sigma(C_i)>0$，且含在 $Q_a(x_i)$。令 $q_i=\Lambda\sigma(C_i)$。若 $a\le d_{ij}\le\epsilon<1$，则 $y\in C_j$ 时 $|x_i-y|_\infty\le2d_{ij}$，故 $g_Z(d_{ij})^2\lesssim K(|x_i-y|)$。因此 (5) 给出 (3) 在场 $Z$ 上的版本，也给出
$$
                    \max_i g_Z(a)^2 q_i\to0 .
$$
每张有限表只用有限批正距，故可按 $a$ 选 $n$ 充分大，以 $g_n$ 换 $g_Z$ 而只损失一个固定倍数。

在每个 $x_i$ 取半宽 $a^2$ 的开盒。按 (1) 选更大的 $n$ 使当行每盒内的 $v_n$ 限制都有 $J_{Z_n}\ge q_i$。用连续剂量各自缩到恰为 $q_i$，记所得胞窗为 $v_i$。各支撑互不相交，且 $g_n(d_i)q_i\to0$ 一致。所得子列满足 (4)，$h=\Lambda\sigma$。

## 非增的配分商

沿 $s\in[0,1]$，每个 $t_i(s)$ 非减，$\sum_i t_i(s)v_i\le v_n$。故合窗和所有单胞均在首根以前。配分商的负对数写为
$$
    -\log M_{Z_n}\left(\sum_i t_i(s)v_i\right)
                          +\sum_i\log M_{Z_n}(t_i(s)v_i) .
$$
由[删图稿的非负混合系数][positive]，只留下用至少两胞的非负项，故此式非减。也可直接对每个 $t_i$ 求导，沿其它胞的增量积分虚场正协方差。于是 (4) 的左端非负且非增。右端在 $s=1/(\Lambda F_Z(\sigma))<1$ 已取零，必在此后至一恒零。整函数在零点等于一，矛盾。得 (2)。

这只把同时发散限制到二点容量为零的集合。若要改用[三点能量](../walk/charge.md)，需处理近胞的二点压强发散，不能在 (5) 的证明中直接更换能量。

[positive]: ../../20261211-conformal-locality/choice/magnetic/delete.md
