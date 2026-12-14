# 加白噪声后非高斯部分只花有限的双向相对熵

## 1　同一协方差的高斯参照

沿用[实场张量界](noisetensor.md)和[临界稀疏面报告](tracepin.md)中的题定格与候选前提。在有界面方片 $D$ 中，取任一实际磁切线的真面迹 $\xi$，以 $G$ 表其真空协方差在 $L^2(D)$ 上的算子。取独立标准实白噪声 $W$。在可数稠密面窗生成的资料上写
$$
     P_t=\mathcal L(W+\sqrt t\,\xi),\qquad
     Q_t=\mathcal N(0,I+tG).
$$
这是广义函数的律，不要求白噪声是 $L^2(D)$ 值。任意有限 $T$ 上，存在对全部实际切线一致的常数使
$$
 \boxed{\quad
    P_t\sim Q_t,\qquad
    {\rm KL}(P_t\Vert Q_t)+{\rm KL}(Q_t\Vert P_t)
                           \le C_{D,T}t^4\quad (0\le t\le T).
    \quad}                                                         \tag{1}
$$
两方向分别有相同首项。以 $U_4$ 记零场面迹的连通四点核，
$$
 \boxed{\quad
    {\rm KL}(P_t\Vert Q_t),\ {\rm KL}(Q_t\Vert P_t)
           =\frac{t^4}{48}\|U_4\|_{L^2(D^4)}^2+o(t^4).
       \quad}                                                      \tag{2}
$$
(2) 的小量按单条切线。原格上用[张量稿](noisetensor.md)的 $S,G_R=E SS^\top$ 定义 $P_{t,R},Q_{t,R}$ 时，(1) 一致成立，(2) 两份余项均可取一致 $O_{D,T}(t^{9/2})$。这里参照的选择不可省，$t>0$ 时两份连续律都与原白噪声奇异，见[分类稿](noiseclass.md)。

## 2　两个滤波器只有差需要取范数

先在有限维真实格上工作，省略 $R$。取连续报告
$$
         Y_s=s S+B_s,\qquad 0\le s\le t,
$$
$B$ 为独立标准 Brownian 运动。以 $P$ 表真实报告路径律，$Q$ 表把信号换成同协方差高斯向量的路径律。给定终点的余路径在两律下都是相同的 Brownian 桥，终点除以 $\sqrt t$ 恰是原实验。记实信号的后验均值、协方差和高阶累积量为 $m,C,K_l$，高斯版本为 $\bar m,\bar C$。它们都在同一份坐标 $Y_s$ 上计算。由于 $|S|^2$ 是常数，真实后验恰为任意实场 $Y_s\cdot S$ 下的原格 Gibbs 律。特别
$$
      \|C\|_{\rm op}+\|\bar C\|_{\rm op}\le C_D,\qquad
      \|K_l\|_2\le C_{D,l}\quad(l\ge4),\qquad
      \bar C=G_R(I+sG_R)^{-1}.
$$
记 $u=m-\bar m,\ J=C-\bar C$。不用 $C$ 或 $\bar C$ 的 Hilbert–Schmidt 一致界。相对于纯 Brownian 路径的密度为
$E\exp(Y_s\cdot S-s|S|^2/2)$，高斯信号同理。对数微分给
$$
   {\rm KL}(P_t\Vert Q_t)=\tfrac12\int_0^t E_P |u|^2 ds,\qquad
   {\rm KL}(Q_t\Vert P_t)=\tfrac12\int_0^t E_Q |u|^2 ds.             \tag{3}
$$
事实上 $dI=dY-m\,ds$ 在 $P$ 下是 Brownian 增量，$d\bar I=dY-\bar m\,ds$ 在 $Q$ 下同样，由条件期望及二次变差即可。两密度的对数差微分为 $u\cdot dY-(|m|^2-|\bar m|^2)ds/2$。各有限维积分均可积。

用 $:$ 表最后一个槽的收缩，有
$$
 \begin{split}
   du&=J:dI-\bar C u\,ds \quad(P),\qquad
   du=J:d\bar I-C u\,ds \quad(Q),\\
   dJ&=K_3:dI-(C J+J\bar C)\,ds,\\
   dK_l&=K_{l+1}:dI
      -\tfrac12\sum_{\varnothing\ne A\subsetneq[l]}
               K_{|A|+1}\mathbin{\cdot}K_{l-|A|+1}\,ds,\quad l\ge3.
                                                                    \tag{4}
 \end{split}
$$
末式将 $A,A^c$ 分配自由标签，各留一槽内积。后两式在 $Q$ 下代 $dI=d\bar I-u\,ds$。直接证明是对
$\log E(e^{(Y+z)\cdot S-s|S|^2/2})$ 用 Itô 公式，非随机二阶迹与时间偏导相消，再在 $z=0$ 取系数，空组两项并入 $dI$。$l=3$ 的漂移只有 $C$ 对三个槽分别作用，$l=4$ 另有 $K_3$ 与自身的收缩。

## 3　为什么反向相对熵也受控

以下记 $(E\|F\|_2^p)^{1/p}$ 为 $\|F\|_{p,2}$，向量同样记。对任意固定 $p\ge2$，两律下均有
$$
                 \|K_3\|_{p,2}\le C_{p,T}\sqrt s.                 \tag{5}
$$
在 $P$ 下由 (4) 的 $K_3(0)=0$、四阶上盖和 Hilbert 空间鞅矩不等式即得。所用不等式是
$\|\int F\,dB\|_{p,2}\le C_p(\int\|F\|_{p,2}^2 ds)^{1/2}$，也可对范数 $p$ 次方用 Itô 和 Hölder 直接得到。在 $Q$ 下不用尚未控制的 $K_4:u$。$Y_s$ 是协方差 $s(I+sG_R)$ 的高斯向量，$K_3(Y_s)$ 奇，梯度为 $K_4$。高斯 Poincaré 给二次均值至多 $C_T s$，其范数是 Lipschitz 函数，用高斯矩界即得 (5)。也可令两份独立标准高斯作正交旋转，从本值减去独立副本，积分旋转导数，切向速度独立于当前位置，直接得同一 $p$ 次界。

在 $Q$ 下，$J$ 的中心化部分以同样旋转法用梯度 $K_3$ 得
$$
                  \|J-E_Q J\|_{p,2}\le C_{p,T} s .
$$
于是 (4) 取期望得
$$
  \|E_Q J(s)\|_2\le C_T\int_0^s
       (\|E_Q J(v)\|_2+v+\sqrt v\,\|u(v)\|_{2,2})\,dv .
$$
两律下 $u$ 式由 $C,\bar C$ 非负和 Itô 给
$\|u(s)\|_{2,2}^2\le\int_0^s\|J(v)\|_{2,2}^2dv$。代入，先把 $\|E_Q J\|_2$ 和 $\|u\|_{2,2}$ 的平方相加用 Gronwall，得到两者均 $O_T(s^{3/2})$。再代回得 $\|E_Q J\|_2=O_T(s^2)$。故在 $Q$ 下 $\|J\|_{p,2}\le C_{p,T}s$。在 $P$ 下对 (4) 第二式直接用 (5) 及 Gronwall 即可。两边再用首式得
$$
        \boxed{\quad \|J\|_{p,2}\le C_{p,T}s,\qquad
                      \|u\|_{p,2}\le C_{p,T}s^{3/2}.\quad}         \tag{6}
$$
这就给 (1) 的原格界。它比较的是后验与线性最优预测的差，二者在无限维未必各有有限期望平方范数。

## 4　可见的第一项

写 $K=K_4(0)$。由 (4) 的四阶式及五阶界、(5)–(6) 得
$\|K_4(s)-K\|_{2,2}\le C_T\sqrt s$，$Q$ 下额外的 $K_5:u$ 也在此精度内。记 $N$ 为所用律下的创新 Brownian 运动，依次代入三阶、二阶、一阶式，得
$$
 u_i(s)=\sum_{a,b,c} K_{iabc}
      \int_{0<v_1<v_2<v_3<s}dN_a(v_1)dN_b(v_2)dN_c(v_3)
           +O_{L^2(\ell^2)}(s^2).
$$
具体三阶误差 $O(s)$，二阶误差 $O(s^{3/2})$。反向二阶中的额外项 $K_3:u$ 用 (5)–(6) 的四次界。每次鞅积分添半次幂，漂移至少添一次幂。三重积分的平方范数期望为 $s^3\|K\|_2^2/6$，代入 (3) 即得原格的首项和余项。

## 5　通过极限，避免交换无限维似然

每个有限投影上可用相对熵下半连续和格片收敛。再用增加的可数投影，相对熵取各投影上确界，由有界柱测试的变分式即可。于是两方向都有限且有刚才的首项上盖，因[实场张量第 3 节](noisetensor.md)给 $K$ 的二次收敛。这给 (1) 及 (2) 的上侧。

为证首项下侧，在任一固定有限维正交投影上取紧支光滑函数 $\psi$。对独立标准高斯 $N$ 的卷积按 $\sqrt t$ 展开，两个信号的常数、二次项相同，奇项为零，故
$$
       E_{P_t}\psi-E_{Q_t}\psi
          =t^2 E[\psi(N) H_K(N)]+o(t^2),
 \qquad H_K(N)=\tfrac1{4!}\langle K,:N^{\otimes4}:\rangle .
$$
$K$ 此处取投影后的 $U_4$，冒号为标准高斯 Wick 多项式。对正向熵用测试 $t^2\psi$，反向用负号，除以 $t^4$ 后下极限均至少是
$E\psi H_K-\operatorname{Var}(\psi)/2$。稠密逼近 $H_K$ 给 $\|K\|_2^2/48$，再增加投影即得 (2)。

所以临界报告虽含无穷多格点数据，偏离同协方差高斯报告的代价却是有限的。下面两页分别研究[不同真空的分类](noiseclass.md)与[似然的连续极限](noiseflow.md)。
