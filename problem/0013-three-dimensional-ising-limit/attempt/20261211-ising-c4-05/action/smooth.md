# 三向 Fisher 密度的光滑性

**ising-05，条件证明。** 采用[有限片平移 (1)、(3)–(5)](translate.md)、[零动量得分 (1)–(4)](current.md)、[有限观测的刚体微分 (3)](tilt.md)、[板内屏蔽 (1)](../../20261211-ising-c4-03-even-channel/trace/slab.md)以及[全翻号偶双端混合 (3)](../../20261211-conformal-locality/field/base.md)及其输入。$\mathcal F(t)$ 为[区间稿](slice.md)的平移 Fisher 密度矩阵。$\alpha>1/2$ 为双端混合中的滑动幂下指数。仍然固定实际磁切线，不要求尺度律。

## 结论

对每一正整数 $k$，
$$
   \boxed{\qquad
       \mathcal F\in C^\infty((0,\infty)),\qquad
       |\partial_t^k\mathcal F(t)|\le C_k t^{-4-k}.
    \qquad}                                                         \tag{1}
$$
对任意 $0<\delta<\min(2/5,4\alpha-2)$，有限方片 Fisher 信息在 $L/t\ge1$、$|v|\le C t$ 时有
$$
   \boxed{\qquad
       |L^{-2}\mathcal I^L(v,t)-\mathcal F(t)|
           \le C_{\delta,C}\,t^{-4}(t/L)^\delta .
   \qquad}                                                          \tag{2}
$$
两式上盖对切线一致。(2) 只断言函数值的误差。

## 固定板内插入而移动顶面

先取厚度 $u\in[1/2,2]$，固定插入高度 $h=1/4$，以 $\xi,\eta_u$ 为两面。对 $i,j\in\{1,2,3\}$ 写
$$
        C_{ij}(u,z)= E[B_{3i}(0,h)B_{3j}(z,h)] .
$$
按[零动量得分 (1)](current.md)和板内屏蔽，有
$$
                 \mathcal F_{ij}(u)=\int C_{ij}(u,z)\,d^2z .
                                                                    \tag{3}
$$
高度选 $1/4$ 是为了在参数邻域内保持固定分离。可将 $u$ 稍扩至更大的紧区间，仍在 $h$ 以上留固定余量。

对 $x=0,z$，将 $B_{3i}(x,h)$ 换成应力只给定两面上分别以 $x$ 为心、半宽 $R\ge1$ 的两方片后的预测，$C_{ij}$ 相应记为 $C_{ij}^R$。由板内屏蔽，
$$
               |C_{ij}^R(u,z)-C_{ij}(u,z)|\le C e^{-cR}.           \tag{4}
$$
对于每个固定阶 $k$，
$$
             |\partial_u^k C_{ij}^R(u,z)|
                          \le C_k (1+R)^{C_k}                      \tag{5}
$$
不依赖 $z$。为证先对两处方片的成对观测各取任意有限分类。第一个预测在类别 $c$ 的值为 $E[\mathbf1_c Z_i]/\Pr(c)$，其中 $Z_i$ 是固定有界的分离壳代表，支撑在中层附近，离上下两面有正距。第二个预测有同样表达。采用[倾斜稿 (3)](tilt.md)的有限个过渡层，包住两枚顶方片的并集，不动底片及两份 $Z$。不论两方片相交或相隔多远，每个过渡层均可用 $C_k(1+R)^2$ 个固定直径小盒覆盖。可取并集的固定厚邻域，依次缩小再平滑。每个正阶导数按 Ward 为有限个分离插入与原读数的乘积期望，故
$$
    |\partial_u^k \Pr(c)|+
    |\partial_u^k E[\mathbf1_c Z_i]|
                \le C_k (1+R)^{C_k}\Pr(c) .
$$
同样上盖用于两个类别的联合概率。相对上盖使一个类别在参数区间内恒零或处处为正，可由一阶微分不等式看出。除法求导后各预测和其导数有多项式上盖。乘两预测和联合概率并对类别求和，得到 (5)。有限分类递增至两处全片时，条件鞅和固定壳读数有界给逐点收敛。用下一阶上盖和差商传至各阶导数，得精确片版。

取固定阶的 $u$ 导数，对 $C_{ij}^{2R}-C_{ij}^R$ 用 (4) 的指数小量和 (5) 的多项式上盖，按[小孔微分稿 (7)](tilt.md)后的内区插值，可保持指数小，指数常数允许依阶变化。沿二幂档求和得 $C_{ij}$ 光滑，所有固定阶导数均一致有界，常数与 $z$ 无关。

## 位置尾和有限面积误差

$|z|$ 大时在 (4) 中取 $R=C_0\log(2+|z|)$，$C_0$ 充分大。局部预测中心化、全翻号偶、二次范数一致有界，故对任意 $\lambda<4\alpha$，
$$
               |C_{ij}(u,z)|\le C_\lambda(1+|z|)^{-\lambda}.
$$
任取 $2<\lambda'<\lambda<4\alpha$，每一阶 $k$ 都有
$$
              |\partial_u^k C_{ij}(u,z)|
                        \le C_{k,\lambda'}(1+|z|)^{-\lambda'}.
                                                                    \tag{6}
$$
取整数 $m>k$，用 $m$ 个等距点的 Taylor 展开反解第 $k$ 阶导数，步长 $\varepsilon=(1+|z|)^{-\lambda/m}$，得到上盖 $C_{m,k}(\varepsilon^{-k}(1+|z|)^{-\lambda}+\varepsilon^{m-k})$。选 $m$ 足够大使 $\lambda(1-k/m)>\lambda'$ 即可。所取区间另有固定余量，$|z|$ 小时直接用一致界。由 (6) 在 (3) 逐阶微分。按[有限片平移 (1)](translate.md)，每个平移导数付一次长度因子，单位面积再付两次，故 $\mathcal F_{X_{[s]}}(u)=s^4\mathcal F_X(su)$，恢复一般尺度给 (1)。

在单位厚度，按[有限片平移 (5)](translate.md)的二次误差 $O(L^{3/5})$ 及二次范数 $O(L)$，除面积后矩阵误差 $O(L^{-2/5})$。把该稿中面改取同一固定的 $h$ 可用完全相同的估计，因上下均有固定余量。剩下为两方片重叠面积比例与一的差乘 $C_{ij}$。其绝对积分至多
$$
    C\int\min(1,|z|/L)(1+|z|)^{-\lambda}\,d^2z
                  \le C_\delta L^{-\delta},\qquad
                 2+\delta<\lambda<4\alpha,\quad 0<\delta<1.
$$
边长在固定紧区时直接增大常数。按同一换元得 (2)。

## 两个方向的下降速度

还可把[区间投影 (1)–(2)](slice.md)的严格递减强化为
$$
      \boxed{\qquad
          c t^{-5}\,\mathrm{Id}
              \preceq -\mathcal F'(t)
              \preceq C t^{-5}\,\mathrm{Id}.
      \qquad}                                                       \tag{7}
$$
固定一个方向 $i$，写 $f(t)=\mathcal F_{ii}(t)$。取 $N\ge2$，$h=t/N$，令 $I_k=(kh,kh+t)$，$0\le k\le N$。$I_0,I_N$ 不交，故两端向量的距离是 $\sqrt{2f(t)}$。$I_k,I_{k+1}$ 各自包含在长 $t+h$ 的并区间 $J_k$ 内。按区间稿 (1)，两向量各自距 $C_i(J_k)$ 均为 $\sqrt{f(t)-f(t+h)}$。由三角不等式
$$
        \sqrt{2f(t)}\le 2N\sqrt{f(t)-f(t+h)} .
$$
由单调性、[单位面积范数 (2)](current.md)及 (1) 的三阶导数上盖，
$$
  c t^{-4}/N^2
      \le f(t)-f(t+h)
      \le f(t-h)-f(t+h)
      \le -2h f'(t)+C h^3 t^{-7} .
$$
先选充分大固定 $N$ 吸收末项，再除以 $2h$，即得 (7) 的下盖。上盖已在 (1)。同样可只用局部三阶界排除某一厚度的一阶导数为零，统一上盖使结论不依赖实际切线。
