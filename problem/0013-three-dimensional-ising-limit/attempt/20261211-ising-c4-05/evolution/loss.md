# 带标记二点的零时间损失与远距两站差

**条件证明，ising-c4-05。** 用[自伴层算子 (3)](time.md)、[局部密度 (3)–(4)](balance.md)、[相对两站差](cross.md)与[层热浴 (1)](../layer.md)。以下 $k(j,m)$ 为该自伴层算子的二点，$q_R=g_R^2$ 为普通磁二点。$B_R$ 为水平半宽 $R$ 的方片。令
$$
                    V_R(m)=\sum_{i,j\in B_R} k(i-j,m) .
$$
则
$$
 \boxed{\quad
        V_R(0)-V_R(m)\asymp R^5 q_R \min(1,m/R),
                     \qquad R,m\ge1 .
 \quad}                                                            \tag{1}
$$
这里 $R,m$ 取正整数。下文同时给出远距离两站差的空间和下盖。这条估计依赖 $S$ 的正压缩性质，未假设位置过程增量独立。

## 从二点到梯度

由[时差式 (3)](time.md)及滑动幂，$V_R(0)\asymp R^5 q_R$，而对足够大的固定 $K$ 有 $V_R(KR)\le V_R(0)/2$。因为 $V_R(m)=\langle w,S^m w\rangle$，$w=\sum_{i\in B_R}\mathcal U_i1$，它非增且凸。于是有 (1) 下盖。上盖只需证
$$
                     V_R(0)-V_R(2)\le C R^4 q_R .                   \tag{2}
$$
取 $f_N=T^N v_0$，$v_0$ 是原点面自旋，$b_{i,N}=D_i f_N$，$H_{ij,N}=D_iD_j f_N$，$s_N^2=E_\pi b_{0,N}^2\asymp q_N/N^3$。在固定有限组 $i$ 上，$b_{i,N}/h_N(i,\eta)\to1$ 一致，见[相邻层 (2)](ratio.md)。故由[层热浴 (1)](../layer.md)及[时差稿 (3)](time.md)，
$$
 \begin{split}
 V_R(0)-V_R(2)
 &=\lim_N s_N^{-2}\mathcal D\left(\sum_{i\in B_R}b_{i,N},
                                      \sum_{i\in B_R}b_{i,N}\right)\\
 &\le C\liminf_N s_N^{-2}
             \sum_j E_\pi\left|\sum_{i\in B_R}H_{ij,N}\right|^2 .
 \end{split}                                                        \tag{3}
$$
式中先固定 $R$，再送 $N\to\infty$。下文的上界允许在每个固定 $R$ 后丢掉随 $N$ 消失的尾。

## 同一中心附近的两枚不同根

写 $l_{ij}=1+|i-j|$，$\alpha_i(l)$ 为前稿的侧顶振幅。若 $i\in B_R$、$j\in B_{cN}$，$c$ 足够小且 $N\gg R$，有
$$
             |H_{ij,N}|\le C h_N(j,\eta)\,\alpha_i(c'l_{ij}).
                                                                    \tag{4}
$$
这是[两站差 (3)](hessian.md) 的同一证明，保留 $i$ 根的实际振幅。使 $j$ 成为靠共同半盒中心的一根，$j$ 的振幅与远传递合并为 $C h_N(j,\eta)$，因 $|j|\le cN$。有限改场不改固定倍，$i=j$ 时差为零。

给定一个二幂档 $l\le l_{ij},l_{kj}<2l$，取 $d=1+|i-k|$。则
$$
       E_\pi[\alpha_i(c'l)\alpha_k(c'l)]
                      \lesssim d q_d/l^3,\qquad d\le 5l.          \tag{5}
$$
$d\asymp l$ 时缩两片使其分离，用[一阶振幅](balance.md)相乘。$d\ll l$ 时把两项都切成半径 $c''d$ 的两枚局部振幅，乘同一外振幅 $V_i(Kd,l)/g_l$ 的平方。这里 $V_i$ 是[两段 (7)](../second.md)以 $i$ 为心的版本，$K$ 足够大固定。两外因子可比，因两条竖轴的水平差不超过 $d$，两端都可用固定次清洁 Harnack。局部两振幅的均值乘积为 $O(q_d/d^2)$，外振幅平方均值为 $O((d/l)^3)$。三份记录分离，用[全记录相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)即可。$i=k$ 直接由二阶矩。

(5) 在以 $h_N(j,\eta)^2$ 为归一权的期望下仍成立。确实由[局部密度 (3)](balance.md)的有限 $N$ 证明，只看 $j$ 的半径 $4l$ 记录时，密度至多为 $C\alpha_j(c'l)^2/E_\pi\alpha_j(c'l)^2$。这里取 $c$ 小使 $N/l$ 足够大，$c'$ 小使根 $j$ 与该档整圈局部记录分离。对这些记录用相对混合即可。由 (4)–(5) 得
$$
   E_\pi|H_{ij,N}H_{kj,N}|/s_N^2\le C d q_d/l^3 .                  \tag{6}
$$
两个距离各在 $[\epsilon R,K R]$ 时，(6) 也可把 $l$ 换成 $R$，代价依赖 $\epsilon,K$。只须将三个局部半径缩至足够小的固定倍 $R$。

## 求和

固定 $j\in B_{2R}$，对单个二幂档 $l\le 4R$，(6) 给
$$
    s_N^{-2} E_\pi\left|\sum_{i\in B_R:\,l\le l_{ij}<2l}
                                 H_{ij,N}\right|^2
                 \le C l^2 q_l .
$$
确实固定 $i$ 后按 $d$ 壳求和，$\sum_{d\le 5l\ \text{二幂}}d^3q_d\lesssim l^3q_l$。按 $l$ 用 Minkowski，$\sum_{l\le4R\ \text{二幂}} l g_l\lesssim R g_R$，故再对 $j$ 求和至多 $C R^4 q_R$。同样在所有 $j$ 上只保留 $l_{ij}\le\epsilon R$ 的部分，二次和至多 $C R^4 q_R\,\epsilon^{2-2b}$，$b<3/4$ 为滑动幂上指数。

若 $2R<|j|\le c N$，全部 $i\in B_R$ 对应 $l_{ij}\asymp |j|$。用 (6) 后和式至多 $C R^5 q_R |j|^{-3}$。因此对 $|j|>K R$ 的这部分总和至多 $C K^{-1} R^4 q_R$。

若 $|j|>cN$，各 $i$ 的[两站差](hessian.md)远处证明给 $|H_{ij,N}|\le C g_N\alpha_i(c''N)\alpha_j(c''|j|)$。两端分开，故 $E|H_{ij,N}|^2/s_N^2\le C |j|^{-3}$。其总和在固定 $R$ 时随 $N$ 送零。由此证明 (2)，即得 (1)。

## 中间一档的必要贡献

由 (3) 的已证左端下盖，取足够大固定 $K$、足够小固定 $\epsilon>0$，以上尾估计及三角不等式给
$$
 \liminf_N s_N^{-2}
   \sum_{|j|\le K R}
     E_\pi\left|\sum_{i\in B_R:\,l_{ij}\ge\epsilon R} H_{ij,N}\right|^2
                    \ge c R^4 q_R .                               \tag{7}
$$
展开平方，$d=1+|i-k|\le\delta R$ 的项按 (6) 的绝对上盖总计至多 $C_{\epsilon,K}\delta^{3-2b}R^4q_R$。故可再取小固定 $\delta>0$，只保留 $i,k,j$ 三枚互隔固定正比例 $R$ 的项，仍有同阶下盖。这里保留的是这些项的**总和**，不声称逐组三点有固定符号。由[两个端点的局部化](mixed.md)还可把它变成单对两站差平方的下盖。
